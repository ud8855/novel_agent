import math
import re
from collections import Counter
from typing import List, Optional, Set

from .models import MemoryItem


def tokenize(text: str) -> List[str]:
    if not text:
        return []
    text = text.lower()
    tokens = re.findall(r"[a-z0-9]+", text)
    for seg in re.findall(r"[\u4e00-\u9fff]+", text):
        if len(seg) == 1:
            tokens.append(seg)
        else:
            tokens.extend(seg[i:i + 2] for i in range(len(seg) - 1))
    return tokens


class BM25:
    def __init__(self, docs: List[str], k1: float = 1.5, b: float = 0.75):
        self.k1 = k1
        self.b = b
        self.docs = [tokenize(d) for d in docs]
        self.N = len(self.docs)
        self.avgdl = (sum(len(d) for d in self.docs) / self.N) if self.N else 0.0
        df = Counter()
        for d in self.docs:
            for t in set(d):
                df[t] += 1
        self.idf = {
            t: math.log(1 + (self.N - c + 0.5) / (c + 0.5))
            for t, c in df.items()
        }

    def score(self, query_tokens: List[str], doc_idx: int) -> float:
        doc = self.docs[doc_idx]
        if not doc:
            return 0.0
        tf = Counter(doc)
        dl = len(doc)
        s = 0.0
        for t in set(query_tokens):
            if t not in tf:
                continue
            f = tf[t]
            idf = self.idf.get(t, 0.0)
            denom = f + self.k1 * (1 - self.b + self.b * dl / max(1e-9, self.avgdl))
            s += idf * f * (self.k1 + 1) / denom
        return s


class MemoryRetriever:
    def __init__(self, items: List[MemoryItem]):
        self.items = items
        self._docs = [
            " ".join(filter(None, [
                it.text,
                " ".join(it.keywords or []),
                " ".join(it.characters or []),
                " ".join(it.factions or []),
                " ".join(it.foreshadows or []),
            ]))
            for it in items
        ]
        self._bm25 = BM25(self._docs)

    def search(self,
               query_text: str,
               characters: Optional[List[str]] = None,
               foreshadows: Optional[List[str]] = None,
               current_chapter: int = 0,
               k: int = 8,
               exclude_chapters: Optional[List[int]] = None,
               min_score: float = 0.0) -> List[MemoryItem]:
        query_tokens = tokenize(query_text)
        chars_set: Set[str] = set(characters or [])
        fs_set: Set[str] = set(foreshadows or [])
        exclude = set(exclude_chapters or [])

        scored = []
        for i, it in enumerate(self.items):
            if it.chapter in exclude:
                continue
            if it.pinned:
                continue

            bm = self._bm25.score(query_tokens, i)
            c_overlap = len(chars_set & set(it.characters or []))
            f_overlap = len(fs_set & set(it.foreshadows or []))

            recency = 0.0
            if current_chapter and it.chapter:
                gap = max(0, current_chapter - it.chapter)
                recency = 0.4 / (1.0 + 0.15 * gap)

            score = (bm
                     + c_overlap * 2.0
                     + f_overlap * 2.5
                     + it.importance * 1.5
                     + recency)

            if score > min_score:
                scored.append((score, it))

        scored.sort(key=lambda x: -x[0])
        return [it for _, it in scored[:k]]