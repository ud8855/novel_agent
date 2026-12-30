import re
import json
import zipfile
from datetime import datetime
from pathlib import Path
from typing import List, Optional

from .store import ProjectStore
from .llm import LLM
from .models import (
    WorldSetting, Faction, Character, Relationship,
    VolumePlan, ChapterPlan, Foreshadow, StyleProfile, ChapterSummary,
    MemoryItem, ChangeLog, Revision,
    WorldMap, MapNode, MapEdge, Scene, Prop,
    TimelineEvent, KnowledgeFact, Term, NumberEntry, EntityMention,
    to_dict, from_dict, next_id,
)
from .memory import MemoryRetriever
from .revisions import RevisionStore
from . import agents


class NovelAgent:
    def __init__(self, title: str, root: str = "projects", llm: Optional[LLM] = None):
        self.title = title
        self.store = ProjectStore(root, title)
        self.llm = llm or LLM()
        self.revision_store = RevisionStore(self.store.dir)

    # ---------------- 读取 ----------------
    def meta(self): return self.store.load("meta", {}) or {}

    def world(self) -> WorldSetting:
        return from_dict(WorldSetting, self.store.load("world", {})) or WorldSetting()

    def factions(self) -> List[Faction]:
        return [from_dict(Faction, d) for d in (self.store.load("factions", []) or [])]

    def characters(self) -> List[Character]:
        return [from_dict(Character, d) for d in (self.store.load("characters", []) or [])]

    def relationships(self) -> List[Relationship]:
        return [from_dict(Relationship, d) for d in (self.store.load("relationships", []) or [])]

    def outline(self) -> List[VolumePlan]:
        return [from_dict(VolumePlan, d) for d in (self.store.load("outline", []) or [])]

    def style(self) -> StyleProfile:
        return from_dict(StyleProfile, self.store.load("style", {})) or StyleProfile()

    def foreshadows(self) -> List[Foreshadow]:
        return [from_dict(Foreshadow, d) for d in (self.store.load("foreshadows", []) or [])]

    def summaries(self) -> List[ChapterSummary]:
        return [from_dict(ChapterSummary, d) for d in (self.store.load("summaries", []) or [])]

    def memories(self) -> List[MemoryItem]:
        return [from_dict(MemoryItem, d) for d in (self.store.load("memory", []) or [])]

    def worldmap(self) -> WorldMap:
        return from_dict(WorldMap, self.store.load("worldmap", {})) or WorldMap()

    def scenes(self) -> List[Scene]:
        return [from_dict(Scene, d) for d in (self.store.load("scenes", []) or [])]

    def props(self) -> List[Prop]:
        return [from_dict(Prop, d) for d in (self.store.load("props", []) or [])]

    def timeline(self) -> List[TimelineEvent]:
        return [from_dict(TimelineEvent, d) for d in (self.store.load("timeline", []) or [])]

    def knowledge(self) -> List[KnowledgeFact]:
        return [from_dict(KnowledgeFact, d) for d in (self.store.load("knowledge", []) or [])]

    def glossary(self) -> List[Term]:
        return [from_dict(Term, d) for d in (self.store.load("glossary", []) or [])]

    def numbers(self) -> List[NumberEntry]:
        return [from_dict(NumberEntry, d) for d in (self.store.load("numbers", []) or [])]

    def mentions(self) -> List[EntityMention]:
        return [from_dict(EntityMention, d) for d in (self.store.load("mentions", []) or [])]

    def revisions(self) -> List[Revision]:
        return self.revision_store.load()

    # ---------------- 初始化 ----------------
    def bootstrap(self, brief: str, chapters: int = 30, volumes: int = 3) -> None:
        print("① 生成世界观…")
        world = agents.design_world(self.llm, self.title, brief)
        self.store.save("world", to_dict(world))

        print("② 生成组织势力…")
        factions = agents.design_factions(self.llm, world, brief)
        self.store.save("factions", [to_dict(f) for f in factions])

        print("③ 生成人物卡片…")
        characters = agents.design_characters(self.llm, world, factions, brief)
        self.store.save("characters", [to_dict(c) for c in characters])

        print("④ 生成关系图谱…")
        rels = agents.build_relationships(self.llm, characters, factions)
        self.store.save("relationships", [to_dict(r) for r in rels])

        print("⑤ 编排大纲…")
        outline = agents.build_outline(self.llm, world, characters, factions,
                                       chapters, volumes)
        self.store.save("outline", [to_dict(v) for v in outline])

        print("⑥ 建立风格实验室…")
        style = agents.design_style(self.llm, brief, world)
        self.store.save("style", to_dict(style))

        print("⑦ 生成地图图谱…")
        worldmap = agents.design_map(self.llm, world, factions, characters, outline)
        self.store.save("worldmap", to_dict(worldmap))
        self.store.save("characters", [to_dict(c) for c in characters])

        print("⑧ 生成场景资产…")
        scenes = agents.design_scenes(self.llm, world, worldmap, characters, outline)
        self.store.save("scenes", [to_dict(s) for s in scenes])

        print("⑨ 生成道具资产…")
        props = agents.design_props(self.llm, world, characters, scenes)
        self.store.save("props", [to_dict(p) for p in props])

        print("⑩ 初始化辅助档案…")
        kfs: List[KnowledgeFact] = []
        for c in characters:
            if c.secrets:
                kfs.append(KnowledgeFact(
                    id=next_id([k.id for k in kfs], "KN"),
                    fact=c.secrets,
                    related_secret_of=c.id,
                    known_by=[c.id],
                    known_since={c.id: 0},
                    revealed_to_reader=False,
                ))
        self.store.save("knowledge", [to_dict(k) for k in kfs])

        terms: List[Term] = []
        for c in characters:
            terms.append(Term(
                id=next_id([t.id for t in terms], "TM"),
                term=c.name, type="person",
                definition=f"{c.identity}（{c.role}）",
                canonical=c.name, aliases=[],
            ))
        self.store.save("glossary", [to_dict(t) for t in terms])

        self.store.save("timeline", [])
        self.store.save("numbers", [])
        self.store.save("mentions", [])
        self.store.save("foreshadows", [])
        self.store.save("summaries", [])
        self.store.save("memory", [])
        self.store.save("meta", {
            "title": self.title, "brief": brief,
            "chapters": chapters, "volumes": volumes,
            "story_start": "",
            "created_at": datetime.now().isoformat(timespec="seconds"),
        })

        self.revision_store.save([])
        init_rev = Revision(
            id=self.revision_store.next_id([]),
            timestamp=datetime.now().isoformat(timespec="seconds"),
            chapter=0, title="[初始状态]",
            changes=[ChangeLog(kind="init", detail="项目初始化完成")],
            snapshot_file="rev-0001.json", parent="", status="active",
        )
        snap = self._take_snapshot(0)
        snap["revision_id"] = init_rev.id
        self.revision_store.save_snapshot(init_rev.id, snap)
        self.revision_store.save([init_rev])
        print(f"✅ 初始化完成，项目目录：{self.store.dir}")

    # ---------------- 快照 ----------------
    def _take_snapshot(self, chapter_index: int) -> dict:
        names = ["world", "factions", "characters", "relationships", "outline",
                 "style", "foreshadows", "summaries", "memory", "worldmap",
                 "scenes", "props", "timeline", "knowledge", "glossary",
                 "numbers", "mentions", "meta"]
        snap = {"chapter": chapter_index, "chapters": {}}
        for n in names:
            snap[n] = self.store.load(n, {})
        for idx in self.store.list_chapters():
            snap["chapters"][str(idx)] = self.store.load_chapter_text(idx)
        return snap

    def _restore_snapshot(self, snap: dict) -> None:
        for n in ("world", "factions", "characters", "relationships", "outline",
                  "style", "foreshadows", "summaries", "memory", "worldmap",
                  "scenes", "props", "timeline", "knowledge", "glossary",
                  "numbers", "mentions", "meta"):
            if n in snap:
                self.store.save(n, snap[n])
        cd = self.store.dir / "chapters"
        if cd.exists():
            for p in cd.glob("*.md"):
                p.unlink()
        for idx_s, text in snap.get("chapters", {}).items():
            self.store.save_chapter_text(int(idx_s), text)

    # ---------------- 版本 ----------------
    def _record_revision(self, chapter: int, title: str,
                         changes: List[dict]) -> Revision:
        revs = self.revisions()
        rid = self.revision_store.next_id(revs)
        snap = self._take_snapshot(chapter)
        snap["revision_id"] = rid
        self.revision_store.save_snapshot(rid, snap)
        active = [r for r in revs if r.status == "active"]
        parent = active[-1].id if active else ""
        rev = Revision(
            id=rid, timestamp=datetime.now().isoformat(timespec="seconds"),
            chapter=chapter, title=title,
            changes=[ChangeLog(**c) if isinstance(c, dict) else c for c in changes],
            snapshot_file=f"{rid}.json", parent=parent, status="active",
        )
        revs.append(rev)
        self.revision_store.save(revs)
        return rev

    def _create_safety_snapshot(self) -> str:
        revs = self.revisions()
        rid = self.revision_store.next_id(revs)
        written = self.store.list_chapters()
        max_ch = max(written) if written else 0
        snap = self._take_snapshot(max_ch)
        snap["revision_id"] = rid
        snap["is_safety"] = True
        self.revision_store.save_snapshot(rid, snap)
        active = [r for r in revs if r.status == "active"]
        rev = Revision(
            id=rid, timestamp=datetime.now().isoformat(timespec="seconds"),
            chapter=max_ch, title="[安全网快照]",
            changes=[ChangeLog(kind="safety_snapshot", detail="回滚前的自动备份")],
            snapshot_file=f"{rid}.json",
            parent=active[-1].id if active else "", status="safety",
        )
        revs.append(rev)
        self.revision_store.save(revs)
        return rid

    # ---------------- 记忆 ----------------
    def _extract_memories(self, index, plan, text, summary):
        if self.llm.mock:
            return [MemoryItem(id=f"m{index}-sc{i}", chapter=index,
                               type="state_change", text=s, importance=0.7)
                    for i, s in enumerate(summary.state_changes or [])]
        return agents.extract_memories(self.llm, index, plan.title, text, summary)

    def _add_memories(self, items: List[MemoryItem], chapter: int) -> List[MemoryItem]:
        existing = [it for it in self.memories() if it.chapter != chapter]
        seen = {it.text for it in existing}
        added = []
        for it in items:
            if not it.text or it.text in seen:
                continue
            seen.add(it.text)
            existing.append(it)
            added.append(it)
        self.store.save("memory", [to_dict(it) for it in existing])
        return added

    # ---------------- 地图 ----------------
    def _extract_map_updates(self, index, plan, text):
        return agents.extract_map_updates(self.llm, text, plan,
                                          self.worldmap(), self.characters())

    def _add_map_updates(self, chapter, updates):
        m = self.worldmap()
        chars = self.characters()
        diffs = []
        for n in updates.get("new_nodes", []) or []:
            name = (n.get("name") or "").strip()
            if not name or any(x.name == name for x in m.nodes):
                continue
            new_id = next_id([x.id for x in m.nodes], "MP")
            m.nodes.append(MapNode(
                id=new_id, name=name, type=n.get("type", "city"),
                terrain=n.get("terrain", ""), description=n.get("description", ""),
                region=n.get("region", ""), tags=n.get("tags", []) or [],
                status="active",
            ))
            diffs.append(f"新增地点 {new_id}：{name}")

        id_to_c = {c.id: c for c in chars}
        name_to_c = {c.name: c for c in chars}
        for item in updates.get("character_locations", []) or []:
            c = id_to_c.get(item.get("character")) or name_to_c.get(item.get("character"))
            loc = (item.get("location") or "").strip()
            if not c or not loc:
                continue
            target = next((x for x in m.nodes
                           if x.name == loc or x.id == loc), None)
            if not target:
                continue
            for node in m.nodes:
                if c.id in node.characters:
                    node.characters.remove(c.id)
            if c.id not in target.characters:
                target.characters.append(c.id)
            old = c.location or "未知"
            c.location = target.name
            if old != target.name:
                diffs.append(f"{c.name}：{old} → {target.name}")

        for ev in updates.get("events", []) or []:
            desc = (ev.get("description") or "").strip()
            node = next((x for x in m.nodes
                         if x.name == ev.get("location") or x.id == ev.get("location")),
                        None)
            if node and desc:
                node.events.append(desc)
                diffs.append(f"事件：{desc}（{node.name}）")

        self.store.save("worldmap", to_dict(m))
        self.store.save("characters", [to_dict(c) for c in chars])
        return diffs

    # ---------------- 场景/道具 ----------------
    def _apply_scene_prop_updates(self, chapter, updates) -> List[str]:
        scenes = self.scenes()
        props = self.props()
        diffs = []
        for ns in updates.get("new_scenes", []) or []:
            name = (ns.get("name") or "").strip()
            if not name or any(s.name == name for s in scenes):
                continue
            sid = next_id([s.id for s in scenes], "SC")
            scenes.append(Scene(id=sid, name=name, location=ns.get("location", ""),
                                description=ns.get("description", ""),
                                chapters_used=[chapter]))
            diffs.append(f"新增场景 {sid}：{name}")

        for np in updates.get("new_props", []) or []:
            name = (np.get("name") or "").strip()
            if not name or any(p.name == name for p in props):
                continue
            pid = next_id([p.id for p in props], "PR")
            props.append(Prop(id=pid, name=name,
                              description=np.get("description", ""),
                              owner=np.get("owner", ""),
                              current_scene=np.get("current_scene", ""),
                              chapters_used=[chapter]))
            diffs.append(f"新增道具 {pid}：{name}")

        for u in updates.get("scene_usage", []) or []:
            sid = (u.get("scene") or "").strip()
            sc = next((s for s in scenes if s.id == sid), None)
            if sc and chapter not in sc.chapters_used:
                sc.chapters_used.append(chapter)

        for m in updates.get("prop_moves", []) or []:
            pid = (m.get("prop") or "").strip()
            p = next((x for x in props if x.id == pid), None)
            if not p:
                continue
            changed = []
            if m.get("current_scene") and m["current_scene"] != p.current_scene:
                changed.append(f"场景 {p.current_scene or '?'} → {m['current_scene']}")
                p.current_scene = m["current_scene"]
            if m.get("owner") and m["owner"] != p.owner:
                changed.append(f"持有者 {p.owner or '?'} → {m['owner']}")
                p.owner = m["owner"]
            if m.get("status") and m["status"] != p.status:
                changed.append(f"状态 {p.status} → {m['status']}")
                p.status = m["status"]
            if changed:
                diffs.append(f"道具 {pid}：{'；'.join(changed)}")
                if chapter not in p.chapters_used:
                    p.chapters_used.append(chapter)

        self.store.save("scenes", [to_dict(s) for s in scenes])
        self.store.save("props", [to_dict(p) for p in props])
        return diffs

    # ---------------- 时间线 ----------------
    def _update_timeline(self, chapter, plan, text) -> List[str]:
        timeline = self.timeline()
        prev = [t for t in timeline if t.chapter < chapter]
        prev_tp = prev[-1].time_point if prev else self.meta().get("story_start", "")
        data = agents.extract_timeline(self.llm, text, chapter, plan, prev_tp)
        diffs = []
        events = data.get("events", []) or []
        seq = 0
        for ev in events:
            seq += 1
            tid = next_id([t.id for t in timeline], "TL")
            timeline.append(TimelineEvent(
                id=tid, chapter=chapter, seq=seq,
                time_point=ev.get("time_point", ""),
                duration=ev.get("duration", ""),
                description=ev.get("description", ""),
                characters=ev.get("characters", []) or [],
                location=ev.get("location", ""),
                is_estimated=True,
            ))
        if not events and data.get("time_point"):
            tid = next_id([t.id for t in timeline], "TL")
            timeline.append(TimelineEvent(
                id=tid, chapter=chapter, seq=1,
                time_point=data["time_point"],
                duration=data.get("duration", ""),
                description=f"第{chapter}章开始于{data['time_point']}",
                is_estimated=True,
            ))
        self.store.save("timeline", [to_dict(t) for t in timeline])
        if events:
            diffs.append(f"新增时间节点 {len(events)} 个")
        if chapter == 1 and data.get("time_point"):
            self.store.save("meta", {**self.meta(), "story_start": data["time_point"]})
        return diffs

    # ---------------- 知识 ----------------
    def _update_knowledge(self, chapter, text) -> List[str]:
        facts = self.knowledge()
        chars = self.characters()
        data = agents.extract_knowledge(self.llm, text, chapter, chars, facts)
        diffs = []
        for nf in data.get("new_facts", []) or []:
            kid = next_id([k.id for k in facts], "KN")
            fact = KnowledgeFact(
                id=kid, fact=nf.get("fact", ""),
                known_by=nf.get("known_by", []) or [],
                suspected_by=nf.get("suspected_by", []) or [],
                known_since={c: chapter for c in (nf.get("known_by", []) or [])},
                revealed_to_reader=bool(nf.get("revealed_to_reader", False)),
            )
            if fact.fact:
                facts.append(fact)
                diffs.append(f"知识 {kid}：{fact.fact[:40]}…")
        for lu in data.get("learned", []) or []:
            fid = lu.get("fact_id", "")
            f = next((x for x in facts if x.id == fid), None)
            if not f:
                continue
            cid = lu.get("character", "")
            status = lu.get("status", "")
            if status == "known" and cid and cid not in f.known_by:
                f.known_by.append(cid)
                f.known_since[cid] = chapter
                diffs.append(f"{cid} 得知 [{fid}]")
            elif status == "suspected" and cid and cid not in f.suspected_by:
                f.suspected_by.append(cid)
                diffs.append(f"{cid} 怀疑 [{fid}]")
        self.store.save("knowledge", [to_dict(f) for f in facts])
        return diffs

    # ---------------- 存活状态 ----------------
    def _update_fate(self, chapter, text) -> List[str]:
        chars = self.characters()
        data = agents.extract_fate_changes(self.llm, text, chapter, chars)
        diffs = []
        by_id = {c.id: c for c in chars}
        by_name = {c.name: c for c in chars}
        for ch in data.get("changes", []) or []:
            c = by_id.get(ch.get("character")) or by_name.get(ch.get("character"))
            fate = ch.get("fate", "")
            if not c or not fate or fate == c.fate:
                continue
            old = c.fate
            c.fate = fate
            c.fate_chapter = chapter
            c.fate_reason = ch.get("reason", "")
            diffs.append(f"{c.name}：{old} → {fate}")
        self.store.save("characters", [to_dict(c) for c in chars])
        return diffs

    # ---------------- 术语 ----------------
    def _update_glossary(self, chapter, text) -> List[str]:
        terms = self.glossary()
        data = agents.extract_glossary(self.llm, text, chapter, terms)
        diffs = []
        for nt in data.get("new_terms", []) or []:
            term = (nt.get("term") or "").strip()
            if not term or any(t.term == term for t in terms):
                continue
            tid = next_id([t.id for t in terms], "TM")
            terms.append(Term(
                id=tid, term=term, type=nt.get("type", "term"),
                definition=nt.get("definition", ""),
                aliases=nt.get("aliases", []) or [],
                canonical=term, first_chapter=chapter, usage_count=1,
            ))
            diffs.append(f"新术语 {tid}：{term}")
        by_id = {t.id: t for t in terms}
        for v in data.get("variants", []) or []:
            t = by_id.get(v.get("term_id", ""))
            variant = (v.get("variant") or "").strip()
            if t and variant and variant != t.canonical \
                    and variant not in t.forbidden_variants:
                t.forbidden_variants.append(variant)
                diffs.append(f"术语 {t.id} 记录变体「{variant}」")
        self.store.save("glossary", [to_dict(t) for t in terms])
        return diffs

    # ---------------- 数字 ----------------
    def _update_numbers(self, chapter, text) -> List[str]:
        nums = self.numbers()
        data = agents.extract_numbers(self.llm, text, chapter, self.characters())
        diffs = []
        for ne in data.get("entries", []) or []:
            nid = next_id([n.id for n in nums], "NM")
            entry = NumberEntry(
                id=nid, entity=ne.get("entity", ""),
                metric=ne.get("metric", ""),
                value=str(ne.get("value", "")),
                unit=ne.get("unit", ""),
                chapter=chapter, delta=ne.get("delta", ""),
            )
            if entry.entity and entry.metric:
                nums.append(entry)
                diffs.append(f"{entry.entity} {entry.metric}: "
                             f"{entry.value}{entry.unit} ({entry.delta})")
        self.store.save("numbers", [to_dict(n) for n in nums])
        return diffs

    # ---------------- 实体指代 ----------------
    def _update_mentions(self, chapter, text) -> int:
        ms = [m for m in self.mentions() if m.chapter != chapter]
        data = agents.extract_mentions(self.llm, text, chapter, self.characters())
        added = 0
        for m in data.get("mentions", []) or []:
            if not m.get("surface") or not m.get("entity_id"):
                continue
            ms.append(EntityMention(
                surface=m["surface"], entity_id=m["entity_id"],
                chapter=chapter, position=int(m.get("position", 0) or 0),
            ))
            added += 1
        self.store.save("mentions", [to_dict(m) for m in ms])
        return added

    # ---------------- 上下文 ----------------
    def _memory_block(self, plan: ChapterPlan) -> str:
        items = self.memories()
        if not items:
            return "（记忆库为空）"
        pinned = sorted([it for it in items if it.pinned],
                        key=lambda x: -x.importance)[:12]
        query = " ".join(filter(None, [
            plan.title, plan.summary, plan.goal, plan.conflict,
            " ".join(plan.key_events or []),
        ]))
        retrieved = MemoryRetriever(items).search(
            query, characters=plan.characters,
            foreshadows=list(plan.plants or []) + list(plan.pays or []),
            current_chapter=plan.index, k=10,
        )
        lines = []
        if pinned:
            lines.append("【关键记忆 · 常驻】")
            for it in pinned:
                lines.append(f"- [第{it.chapter}章·{it.type}] {it.text}")
        if retrieved:
            lines.append("【相关记忆 · 自动检索】")
            for it in retrieved:
                lines.append(f"- [第{it.chapter}章·{it.type}] {it.text}")
        return "\n".join(lines) or "（暂无可用记忆）"

    def _map_block(self, plan: ChapterPlan) -> str:
        m = self.worldmap()
        if not m.nodes:
            return "（地图为空）"
        loc = plan.location or ""
        lines = []
        by_id = {n.id: n for n in m.nodes}
        by_name = {n.name: n for n in m.nodes}
        node = by_name.get(loc) or by_id.get(loc)
        if node:
            lines.append(
                f"【本章地点】{node.name}（{node.id}｜{node.type}｜"
                f"{node.terrain or '地形未描述'}）"
            )
            if node.description:
                lines.append(f"  {node.description}")
            if node.factions:
                lines.append(f"  势力：{', '.join(node.factions)}")
            adj = [e for e in m.edges if e.source == node.id or e.target == node.id]
            for e in adj[:8]:
                oid = e.target if e.source == node.id else e.source
                o = by_id.get(oid)
                if o:
                    lines.append(f"  相邻：{o.name}（{e.type}）")
        chars = self.characters()
        id_to_c = {c.id: c for c in chars}
        name_to_c = {c.name: c for c in chars}
        cl = []
        for k in plan.characters or []:
            c = id_to_c.get(k) or name_to_c.get(k)
            if c and c.location:
                cl.append(f"{c.name}→{c.location}")
        if cl:
            lines.append("【人物位置】" + "；".join(cl))
        return "\n".join(lines) or "（地图暂无相关信息）"

    def _scene_prop_block(self, plan: ChapterPlan) -> str:
        scenes = self.scenes()
        props = self.props()
        if not scenes and not props:
            return "（场景/道具档案为空）"
        loc = plan.location or ""
        loc_set = {loc} if loc else set()
        for node in self.worldmap().nodes:
            if node.name == loc:
                loc_set.add(node.id)
            if node.id == loc:
                loc_set.add(node.name)
        chapter_scenes = [s for s in scenes if s.location in loc_set] or scenes[:3]
        lines = []
        for s in chapter_scenes:
            lines.append(f"【场景 {s.id}】{s.name}（{s.location or '未指定'}）")
            for lbl, v in (("空间", s.spatial_structure),
                           ("建筑", s.architecture_style),
                           ("环境", s.environment_features),
                           ("光线", s.lighting)):
                if v:
                    lines.append(f"  {lbl}：{v}")
            if s.key_props:
                lines.append(f"  关键道具：{', '.join(s.key_props)}")
            if s.spatial_relations:
                lines.append(f"  空间关系：{'；'.join(s.spatial_relations)}")
        scene_ids = {s.id for s in chapter_scenes}
        plan_char_set = set(plan.characters or [])
        for c in self.characters():
            if c.name in plan_char_set:
                plan_char_set.add(c.id)
        related_props = [p for p in props
                         if p.current_scene in scene_ids
                         or p.owner in plan_char_set]
        if related_props:
            lines.append("【本章道具】")
            for p in related_props:
                lines.append(
                    f"  {p.id}《{p.name}》 持有者：{p.owner or '无'} "
                    f"场景：{p.current_scene or '未指定'} 功能：{p.significance}"
                )
        return "\n".join(lines)

    def _timeline_block(self, plan: ChapterPlan) -> str:
        ts = [t for t in self.timeline() if t.chapter < plan.index]
        if not ts:
            start = self.meta().get("story_start") or "（未指定，请自行锚定开局时间点）"
            return f"【时间线】本书开局：{start}；这是第 1 章"
        last = ts[-1]
        return (f"【时间线近况】第{last.chapter}章结束于："
                f"{last.time_point or '未标注'}（{last.description or '无描述'}）\n"
                f"本章时间应从此处延续，不要跳到其它时间。")

    def _knowledge_block(self, plan: ChapterPlan) -> str:
        facts = self.knowledge()
        if not facts:
            return "（知识库为空）"
        chars = self.characters()
        id_to_c = {c.id: c for c in chars}
        name_to_c = {c.name: c for c in chars}
        picked = []
        for k in plan.characters or []:
            c = id_to_c.get(k) or name_to_c.get(k)
            if c:
                picked.append(c)
        if not picked:
            return "（本章没有指定人物）"
        lines = ["【本章人物知识边界】（只能让角色说出他已知的信息）"]
        for c in picked:
            known = [f.fact for f in facts if c.id in f.known_by]
            suspected = [f.fact for f in facts if c.id in f.suspected_by]
            unknown = [f.fact for f in facts
                       if c.id not in f.known_by and c.id not in f.suspected_by]
            lines.append(f"▶ {c.name}（{c.id}）")
            if known:
                lines.append(f"  已知：{'；'.join(known[:5])}")
            if suspected:
                lines.append(f"  怀疑：{'；'.join(suspected[:5])}")
            if unknown:
                lines.append(f"  不知道：{'；'.join(unknown[:5])}")
        return "\n".join(lines)

    def _fate_block(self, plan: ChapterPlan) -> str:
        forbidden = []
        for c in self.characters():
            if c.fate in ("dead", "resurrected"):
                forbidden.append(
                    f"- {c.name}（{c.id}）已在第{c.fate_chapter}章 {c.fate}"
                    f"（{c.fate_reason or '无原因说明'}），不得再出现"
                )
        if not forbidden:
            return ""
        return "【禁止出现】\n" + "\n".join(forbidden)

    def _glossary_block(self, plan: ChapterPlan) -> str:
        terms = self.glossary()
        if not terms:
            return ""
        lines = ["【术语表 · 必须使用规范写法】"]
        for t in terms:
            line = f"- {t.canonical}"
            if t.aliases:
                line += f"（别称：{'/'.join(t.aliases)}）"
            if t.forbidden_variants:
                line += f"  ⚠️ 禁用：{'/'.join(t.forbidden_variants)}"
            lines.append(line)
        return "\n".join(lines)

    def _numbers_block(self, plan: ChapterPlan) -> str:
        nums = self.numbers()
        if not nums:
            return ""
        latest = {}
        for n in nums:
            key = (n.entity, n.metric)
            if key not in latest or n.chapter >= latest[key].chapter:
                latest[key] = n
        lines = ["【关键数值现状】"]
        for (ent, met), n in latest.items():
            lines.append(f"- {ent} {met}：{n.value}{n.unit}（第{n.chapter}章）")
        return "\n".join(lines)

    def _context(self, plan: ChapterPlan, max_prev: int = 4) -> str:
        world = self.world()
        style = self.style()
        chars = {c.id: c for c in self.characters()}
        factions = {f.name: f for f in self.factions()}
        picked = []
        for k in plan.characters:
            c = chars.get(k) or next((x for x in chars.values() if x.name == k), None)
            if c:
                picked.append(c)
        if not picked:
            picked = list(chars.values())[:6]
        char_lines = [
            f"- {c.id} {c.name}（{c.role}｜{c.identity}）"
            f"｜欲望：{c.core_desire}｜目标：{c.action_goal}"
            f"｜缺陷：{c.flaw}｜弱点：{c.weakness}"
            f"｜说话：{c.speech_style}｜行为：{c.behavior_habits}"
            f"｜特征：{c.signature_trait}"
            f"｜位置：{c.location or '未知'}｜状态：{c.fate}"
            for c in picked
        ]
        fac_lines = []
        for name in {c.faction for c in picked if c.faction}:
            f = factions.get(name)
            if f:
                fac_lines.append(
                    f"- {f.id} {f.name}（{f.type}）｜目标：{f.goal}"
                    f"｜资源：{f.resources}｜秘密：{f.secrets}"
                )
        prev = [s for s in self.summaries() if s.index < plan.index][-max_prev:]
        prev_lines = [f"- 第{s.index}章《{s.title}》：{s.summary}" for s in prev] \
                     or ["- （本书开篇）"]
        fs = [f for f in self.foreshadows()
              if f.status in ("planned", "planted", "hinted")]
        fs_lines = [f"- [{f.id}] {f.name}（{f.status}）：{f.description}"
                    for f in fs] or ["- （暂无）"]

        parts = [
            f"""【世界观】
世界：{world.name}｜时代：{world.era}｜基调：{world.tone}
社会背景：{world.social_background}
力量体系：{world.power_system}｜等级体系：{world.level_system}
规则体系：{world.rule_system}
世界铁律：{world.rules}
核心限制：{world.core_limitations}
核心矛盾：{world.core_conflict}
地理：{world.geography}""",
            f"【本章相关人物】\n" + ("\n".join(char_lines) or "- （暂无）"),
            f"【本章相关势力】\n" + ("\n".join(fac_lines) or "- （暂无）"),
            f"【地图与位置】\n{self._map_block(plan)}",
            f"【场景与道具】\n{self._scene_prop_block(plan)}",
            self._timeline_block(plan),
            self._knowledge_block(plan),
            self._fate_block(plan),
            self._glossary_block(plan),
            self._numbers_block(plan),
            f"【前情提要（最近 {len(prev)} 章）】\n" + "\n".join(prev_lines),
            f"【未回收伏笔】\n" + "\n".join(fs_lines),
            f"【记忆检索结果】\n{self._memory_block(plan)}",
            f"【风格铁律】\n{style.rules}\n禁用词：{style.banned}",
        ]
        return "\n\n".join(p for p in parts if p.strip())

    def _find_plan(self, volumes: List[VolumePlan], index: int):
        for v in volumes:
            for c in v.chapters:
                if c.index == index:
                    return v, c
        return None, None

    # ---------------- 写章节 ----------------
    def write_chapter(self, index: int, word_target: int = 2500,
                      overwrite: bool = False, instruction: str = "") -> str:
        volumes = self.outline()
        _, plan = self._find_plan(volumes, index)
        if plan is None:
            raise ValueError(f"大纲中不存在第 {index} 章")
        if index in self.store.list_chapters() and not overwrite:
            raise ValueError(f"第 {index} 章已存在。先 rollback 或加 --overwrite")

        changes: List[dict] = []

        if not plan.scenes_breakdown and not self.llm.mock:
            print("  ↳ 拆解本章场景（PBR）…")
            plan.scenes_breakdown = agents.breakdown_chapter_scenes(
                self.llm, plan, self.scenes(), self.characters(),
            )
            if plan.scenes_breakdown:
                self.store.save("outline", [to_dict(v) for v in volumes])

        print(f"✍️ 正在写第 {index} 章《{plan.title}》…")
        ctx = self._context(plan)
        if instruction:
            ctx += f"\n\n【本次额外指令】\n{instruction}"
        text = agents.write_chapter(self.llm, plan, self.style(), ctx, word_target)
        self.store.save_chapter_text(index, text)
        changes.append({"kind": "chapter_written",
                        "detail": f"第{index}章《{plan.title}》，{len(text)}字符"})

        print("  ↳ 生成摘要与张力…")
        summary = agents.summarize_chapter(self.llm, index, plan.title, text)
        tension = agents.estimate_tension(self.llm, text)
        summary.tension = tension
        plan.tension = tension
        summaries = [s for s in self.summaries() if s.index != index] + [summary]
        summaries.sort(key=lambda s: s.index)
        self.store.save("summaries", [to_dict(s) for s in summaries])
        changes.append({"kind": "summary_added",
                        "detail": f"张力={tension}｜{(summary.summary or '')[:60]}…"})

        print("  ↳ 更新伏笔…")
        fs = self.foreshadows()
        updates = agents.update_foreshadow(self.llm, text, index, fs)
        fs_diffs = []
        for up in updates:
            for f in fs:
                if f.id == up.get("id"):
                    old = f.status
                    f.status = up.get("status", f.status)
                    if up.get("actual_reveal_chapter"):
                        f.actual_reveal_chapter = up["actual_reveal_chapter"]
                    if old != f.status:
                        fs_diffs.append(f"[{f.id}] {f.name}：{old}→{f.status}")
        for pid in plan.plants:
            if not any(f.id == pid for f in fs):
                fs.append(Foreshadow(id=pid, name=pid,
                                     description="由大纲自动登记",
                                     planted_chapter=index, status="planted"))
        self.store.save("foreshadows", [to_dict(f) for f in fs])
        if fs_diffs:
            changes.append({"kind": "foreshadow_updated",
                            "detail": "；".join(fs_diffs)})

        print("  ↳ 抽取记忆…")
        added_mems = self._add_memories(
            self._extract_memories(index, plan, text, summary), index)
        if added_mems:
            changes.append({"kind": "memory_added",
                            "detail": f"新增{len(added_mems)}条"})

        print("  ↳ 更新地图…")
        map_diffs = self._add_map_updates(
            index, self._extract_map_updates(index, plan, text))
        if map_diffs:
            changes.append({"kind": "map_updated", "detail": "；".join(map_diffs)})

        print("  ↳ 更新场景与道具…")
        sp_updates = agents.extract_scene_prop_updates(
            self.llm, text, plan, self.scenes(), self.props())
        sp_diffs = self._apply_scene_prop_updates(index, sp_updates)
        if sp_diffs:
            changes.append({"kind": "scene_prop_updated",
                            "detail": "；".join(sp_diffs)})

        print("  ↳ 更新时间线…")
        tl_diffs = self._update_timeline(index, plan, text)
        if tl_diffs:
            changes.append({"kind": "timeline_updated",
                            "detail": "；".join(tl_diffs)})

        print("  ↳ 更新知识边界…")
        kn_diffs = self._update_knowledge(index, text)
        if kn_diffs:
            changes.append({"kind": "knowledge_updated",
                            "detail": "；".join(kn_diffs)})

        print("  ↳ 更新存活状态…")
        fate_diffs = self._update_fate(index, text)
        if fate_diffs:
            changes.append({"kind": "fate_updated",
                            "detail": "；".join(fate_diffs)})

        print("  ↳ 更新术语表…")
        gl_diffs = self._update_glossary(index, text)
        if gl_diffs:
            changes.append({"kind": "glossary_updated",
                            "detail": "；".join(gl_diffs)})

        print("  ↳ 更新数字账本…")
        num_diffs = self._update_numbers(index, text)
        if num_diffs:
            changes.append({"kind": "numbers_updated",
                            "detail": "；".join(num_diffs)})

        print("  ↳ 抽取实体指代…")
        added_mentions = self._update_mentions(index, text)
        if added_mentions:
            changes.append({"kind": "mentions_updated",
                            "detail": f"新增{added_mentions}条指代"})

        sa_issues = agents.style_audit(text, self.style())
        if sa_issues:
            changes.append({"kind": "style_audit",
                            "detail": f"发现{len(sa_issues)}项"})
            print(f"  💬 文风检查：{len(sa_issues)} 项")
            for it in sa_issues:
                print(f"     · {it}")

        if not self.llm.mock:
            print("  ↳ 生成候选标题…")
            plan.candidate_titles = agents.generate_candidate_titles(
                self.llm, text, index, plan.title)

        plan.status = "written"
        self.store.save("outline", [to_dict(v) for v in volumes])

        self._log_progress(index, len(text))
        rev = self._record_revision(index, plan.title, changes)
        print(f"✅ 第 {index} 章完成（{len(text)} 字符，张力={tension}）")
        print(f"📌 版本节点：{rev.id}")
        if plan.candidate_titles:
            print(f"💡 候选标题：{' / '.join(plan.candidate_titles)}")
        return text

    def write_range(self, start: int, end: int,
                    word_target: int = 2500, overwrite: bool = False) -> None:
        for i in range(start, end + 1):
            self.write_chapter(i, word_target, overwrite=overwrite)

    def _log_progress(self, chapter: int, word_count: int) -> None:
        log = self.store.load("progress", []) or []
        log.append({
            "timestamp": datetime.now().isoformat(timespec="seconds"),
            "chapter": chapter, "word_count": word_count,
        })
        self.store.save("progress", log)

    # ---------------- 回退 ----------------
    def rollback(self, target: str) -> None:
        revs = self.revisions()
        if not revs:
            print("没有可回退的版本")
            return
        if target.startswith("rev-"):
            target_rev = next((r for r in revs if r.id == target), None)
        else:
            try:
                ch = int(target)
            except ValueError:
                print(f"无效的目标：{target}")
                return
            cands = [r for r in revs if r.chapter == ch]
            target_rev = cands[-1] if cands else None
            if target_rev is None:
                cands = [r for r in revs if r.chapter <= ch]
                target_rev = cands[-1] if cands else None
        if target_rev is None:
            print(f"找不到版本：{target}")
            return
        snap = self.revision_store.load_snapshot(target_rev.id)
        if snap is None:
            print(f"快照丢失：{target_rev.id}")
            return
        safety_id = self._create_safety_snapshot()
        self._restore_snapshot(snap)
        idx = revs.index(target_rev)
        target_rev.status = "active"
        rolled = []
        for r in revs[idx + 1:]:
            if r.status == "safety":
                continue
            if r.status == "active":
                rolled.append(r.id)
            r.status = "rolled_back"
        self.revision_store.save(revs)
        print(f"✅ 已回退到 {target_rev.id}（第{target_rev.chapter}章）")
        if rolled:
            print(f"   被撤销：{', '.join(rolled)}")
        print(f"   🛡️ 安全网：{safety_id}")

    # ---------------- 审计 ----------------
    def audit(self) -> dict:
        issues = {"hard": [], "soft": [], "info": []}
        written = self.store.list_chapters()
        max_ch = max(written) if written else 0
        chars = self.characters()

        dead = {c.id: c for c in chars if c.fate == "dead"}
        for idx in written:
            text = self.store.load_chapter_text(idx)
            for cid, c in dead.items():
                if c.fate_chapter and idx > c.fate_chapter and c.name in text:
                    issues["hard"].append(
                        f"⚠️ {c.id} {c.name} 第{c.fate_chapter}章已死亡，第{idx}章出现")

        for f in self.foreshadows():
            if f.status in ("planned", "planted", "hinted"):
                if f.planned_reveal_chapter and f.planned_reveal_chapter < max_ch:
                    issues["info"].append(
                        f"伏笔 [{f.id}] {f.name} 预定第{f.planned_reveal_chapter}章回收，"
                        f"当前已到第{max_ch}章")

        summaries = self.summaries()
        low = 0
        for s in summaries[-10:]:
            if s.tension and s.tension <= 4:
                low += 1
                if low >= 3:
                    issues["soft"].append(
                        f"第{s.index}章起连续{low}章张力 ≤ 4")
                    low = 0
            else:
                low = 0

        glossary = self.glossary()
        for idx in written:
            text = self.store.load_chapter_text(idx)
            for t in glossary:
                for variant in t.forbidden_variants:
                    if variant and variant in text:
                        issues["hard"].append(
                            f"术语 [{t.id}] {t.term} 出现禁用变体「{variant}」（第{idx}章）")

        seen_map = {}
        for idx in written:
            text = self.store.load_chapter_text(idx)
            for c in chars:
                if c.name in text:
                    seen_map[c.id] = idx
        for c in chars:
            if c.role in ("主角", "配角", "反派"):
                last = seen_map.get(c.id, 0)
                if max_ch > 0 and last > 0 and max_ch - last >= 8:
                    issues["soft"].append(
                        f"{c.name}（{c.id}）自第{last}章后已{max_ch - last}章未出现")

        timeline = self.timeline()
        by_chapter = {}
        for t in timeline:
            by_chapter.setdefault(t.chapter, []).append(t)
        for ch, ts in by_chapter.items():
            tps = {t.time_point for t in ts if t.time_point}
            if len(tps) > 3:
                issues["soft"].append(
                    f"第{ch}章出现 {len(tps)} 个不同时间点")

        nums = self.numbers()
        by_key = {}
        for n in nums:
            key = (n.entity, n.metric)
            by_key.setdefault(key, []).append(n)
        for key, entries in by_key.items():
            entries.sort(key=lambda x: x.chapter)
            for i in range(1, len(entries)):
                prev, curr = entries[i - 1], entries[i]
                try:
                    pv = float(str(prev.value).replace(",", ""))
                    cv = float(str(curr.value).replace(",", ""))
                    dv = float(str(curr.delta).replace(",", "").replace("+", ""))
                    if abs(pv + dv - cv) > 0.01:
                        issues["hard"].append(
                            f"{key[0]} {key[1]}：第{prev.chapter}章 {pv} {prev.delta}"
                            f" → 第{curr.chapter}章 {cv}，账不平")
                except Exception:
                    pass

        print(f"\n🔍 《{self.title}》全书审计\n")
        if issues["hard"]:
            print(f"⚠️ 硬伤（{len(issues['hard'])}）：")
            for i, s in enumerate(issues["hard"], 1):
                print(f"  {i}. {s}")
        if issues["soft"]:
            print(f"\n💡 建议（{len(issues['soft'])}）：")
            for i, s in enumerate(issues["soft"], 1):
                print(f"  {i}. {s}")
        if issues["info"]:
            print(f"\nℹ️ 提示（{len(issues['info'])}）：")
            for i, s in enumerate(issues["info"], 1):
                print(f"  {i}. {s}")
        if not any(issues.values()):
            print("✅ 未发现明显问题")
        return issues

    def pace(self, limit: int = 20) -> None:
        summaries = self.summaries()[-limit:]
        if not summaries:
            print("还没有已写章节")
            return
        print(f"\n📈 张力曲线（最近 {len(summaries)} 章）\n")
        for s in summaries:
            t = s.tension or 0
            bar = "▓" * t + "░" * (10 - t)
            flag = ""
            if t <= 3:
                flag = "  ⚠️ 低"
            elif t >= 9:
                flag = "  🎯 爆点"
            print(f"ch{s.index:03d} {bar} {t}{flag}")

    # ---------------- 历史/差异 ----------------
    def history(self, limit: int = 50) -> None:
        revs = self.revisions()
        if not revs:
            print("没有版本记录")
            return
        print(f"\n📚 版本历史（共 {len(revs)} 条）：\n")
        for r in revs[-limit:]:
            mark = {"active": "🟢", "safety": "🛡️",
                    "rolled_back": "⚪"}.get(r.status, "?")
            print(f"{mark} {r.id}  第{r.chapter}章《{r.title}》  "
                  f"{r.timestamp}  [{r.status}]")
            for c in r.changes:
                d = c.detail if len(c.detail) <= 100 else c.detail[:100] + "…"
                print(f"     · [{c.kind}] {d}")
            print()

    def diff(self, target: str) -> None:
        revs = self.revisions()
        if target.startswith("rev-"):
            rev = next((r for r in revs if r.id == target), None)
        else:
            try:
                ch = int(target)
            except ValueError:
                print(f"无效的目标：{target}")
                return
            cands = [r for r in revs if r.chapter == ch]
            rev = cands[-1] if cands else None
        if rev is None:
            print(f"找不到版本：{target}")
            return
        snap = self.revision_store.load_snapshot(rev.id)
        if snap is None:
            print(f"快照丢失：{rev.id}")
            return
        print(f"\n🔍 对比 {rev.id} 与当前状态：\n")
        cur_ch = set(self.store.list_chapters())
        snap_ch = set(int(k) for k in snap.get("chapters", {}).keys())
        if cur_ch - snap_ch:
            print(f"  ▸ 当前多出章节：{sorted(cur_ch - snap_ch)}")
        if snap_ch - cur_ch:
            print(f"  ▸ 快照多出章节：{sorted(snap_ch - cur_ch)}")
        snap_fs = {f.get("id"): f.get("status")
                   for f in snap.get("foreshadows", [])}
        cur_fs = {f.id: f.status for f in self.foreshadows()}
        for fid in set(snap_fs) | set(cur_fs):
            if snap_fs.get(fid) != cur_fs.get(fid):
                print(f"  ▸ 伏笔 {fid}: {snap_fs.get(fid)} → {cur_fs.get(fid)}")
        print()

    # ---------------- 状态 ----------------
    def status(self) -> None:
        written = set(self.store.list_chapters())
        volumes = self.outline()
        total = sum(len(v.chapters) for v in volumes)
        print(f"\n📖 《{self.title}》")
        print(f"项目目录：{self.store.dir}")
        print(f"进度：{len(written)} / {total} 章")
        print(f"人物：{len(self.characters())}"
              f"（存活 {sum(1 for c in self.characters() if c.fate == 'active')}）")
        print(f"势力：{len(self.factions())} ｜关系：{len(self.relationships())}")
        m = self.worldmap()
        print(f"地图：{len(m.nodes)} 地点｜{len(m.edges)} 通路")
        print(f"场景：{len(self.scenes())} ｜道具：{len(self.props())}")
        print(f"伏笔：{len(self.foreshadows())}"
              f"（已回收 {sum(1 for f in self.foreshadows() if f.status == 'revealed')}）")
        print(f"记忆：{len(self.memories())} ｜知识事实：{len(self.knowledge())}")
        print(f"术语：{len(self.glossary())} ｜数字条目：{len(self.numbers())}")
        print(f"时间节点：{len(self.timeline())}")
        print(f"版本：{len(self.revisions())} 条记录")

    # ---------------- 查看 ----------------
    def timeline_view(self) -> None:
        ts = self.timeline()
        if not ts:
            print("时间线为空")
            return
        print(f"\n🕐 时间线（{len(ts)} 条）：\n")
        for t in ts:
            print(f"  {t.id} 第{t.chapter}章 {t.time_point}（{t.duration or '—'}）")
            if t.description:
                print(f"     {t.description}")
            if t.characters:
                print(f"     人物：{', '.join(t.characters)}")
            if t.location:
                print(f"     地点：{t.location}")

    def knowledge_view(self, character: Optional[str] = None) -> None:
        facts = self.knowledge()
        if not facts:
            print("知识库为空")
            return
        if character:
            c = next((x for x in self.characters()
                      if x.id == character or x.name == character), None)
            if not c:
                print(f"找不到人物：{character}")
                return
            print(f"\n🧠 {c.name}（{c.id}）的知识状态：\n")
            print("已知：")
            for f in facts:
                if c.id in f.known_by:
                    print(f"  - [{f.id}] {f.fact}")
            print("怀疑：")
            for f in facts:
                if c.id in f.suspected_by:
                    print(f"  - [{f.id}] {f.fact}")
            print("不知道：")
            for f in facts:
                if c.id not in f.known_by and c.id not in f.suspected_by:
                    print(f"  - [{f.id}] {f.fact}")
            return
        print(f"\n🧠 知识事实（{len(facts)} 条）：\n")
        for f in facts:
            print(f"  {f.id} {f.fact}")
            print(f"     已知：{', '.join(f.known_by) or '—'}")
            print(f"     怀疑：{', '.join(f.suspected_by) or '—'}")

    def glossary_view(self) -> None:
        terms = self.glossary()
        if not terms:
            print("术语表为空")
            return
        print(f"\n📖 术语表（{len(terms)} 条）：\n")
        for t in terms:
            print(f"  {t.id}  {t.canonical}  [{t.type}]")
            if t.definition:
                print(f"     {t.definition}")
            if t.aliases:
                print(f"     别称：{'/'.join(t.aliases)}")
            if t.forbidden_variants:
                print(f"     ⚠️ 禁用：{'/'.join(t.forbidden_variants)}")

    def numbers_view(self) -> None:
        nums = self.numbers()
        if not nums:
            print("数字账本为空")
            return
        latest = {}
        for n in nums:
            key = (n.entity, n.metric)
            if key not in latest or n.chapter >= latest[key].chapter:
                latest[key] = n
        print(f"\n💰 数字账本（最新值）：\n")
        for (ent, met), n in latest.items():
            print(f"  {ent} {met}: {n.value}{n.unit}（第{n.chapter}章 {n.delta}）")

    def mentions_view(self, chapter: Optional[int] = None) -> None:
        ms = self.mentions()
        if chapter:
            ms = [m for m in ms if m.chapter == chapter]
        if not ms:
            print("无实体指代记录")
            return
        print(f"\n🔗 实体指代（{len(ms)} 条）：\n")
        for m in ms:
            print(f"  第{m.chapter}章 「{m.surface}」→ {m.entity_id}")

    def character_view(self, name_or_id: str) -> None:
        c = next((x for x in self.characters()
                  if x.id == name_or_id or x.name == name_or_id), None)
        if not c:
            print(f"找不到人物：{name_or_id}")
            return
        print(f"\n👤 {c.id}  {c.name}（{c.role}）")
        for lbl, v in (
            ("身份", c.identity), ("年龄", c.age), ("性别", c.gender),
            ("外貌", c.appearance), ("性格", c.personality), ("背景", c.background),
            ("核心欲望", c.core_desire), ("行动目标", c.action_goal),
            ("内在缺陷", c.flaw), ("秘密", c.secrets), ("弱点", c.weakness),
            ("能力", c.abilities), ("成长轨迹", c.arc),
            ("初始状态", c.initial_state), ("最终状态", c.final_state),
            ("语言习惯", c.speech_style), ("行为习惯", c.behavior_habits),
            ("标志性特征", c.signature_trait), ("势力", c.faction),
            ("位置", c.location), ("存活状态", c.fate),
        ):
            if v:
                print(f"  {lbl}：{v}")
        if c.fate_chapter:
            print(f"  状态变化：第{c.fate_chapter}章（{c.fate_reason}）")

    def scene_view(self, sid: Optional[str] = None) -> None:
        scenes = self.scenes()
        if not scenes:
            print("场景档案为空")
            return
        if sid:
            s = next((x for x in scenes if x.id == sid or x.name == sid), None)
            if not s:
                print(f"找不到场景：{sid}")
                return
            print(f"\n🎬 {s.id}《{s.name}》")
            print(f"  位置：{s.location}")
            for lbl, v in (("空间结构", s.spatial_structure),
                           ("建筑风格", s.architecture_style),
                           ("环境特征", s.environment_features),
                           ("光线", s.lighting)):
                if v:
                    print(f"  {lbl}：{v}")
            if s.entrances_exits:
                print(f"  出入口：{'、'.join(s.entrances_exits)}")
            if s.key_props:
                print(f"  关键道具：{'、'.join(s.key_props)}")
            if s.spatial_relations:
                print(f"  空间关系：{'；'.join(s.spatial_relations)}")
            print(f"  使用章节：{s.chapters_used or '无'}")
            return
        print(f"\n🎬 场景资产（{len(scenes)} 个）：")
        for s in scenes:
            print(f"  {s.id}《{s.name}》 位置：{s.location or '?'}  "
                  f"使用：{s.chapters_used or '—'}")

    def prop_view(self, pid: Optional[str] = None) -> None:
        props = self.props()
        if not props:
            print("道具档案为空")
            return
        if pid:
            p = next((x for x in props if x.id == pid or x.name == pid), None)
            if not p:
                print(f"找不到道具：{pid}")
                return
            print(f"\n🔖 {p.id}《{p.name}》")
            print(f"  描述：{p.description}")
            print(f"  持有者：{p.owner or '无'}")
            print(f"  初始场景：{p.origin_scene or '?'}")
            print(f"  当前场景：{p.current_scene or '?'}")
            print(f"  剧情功能：{p.significance}")
            print(f"  状态：{p.status}  使用章节：{p.chapters_used or '—'}")
            return
        print(f"\n🔖 道具资产（{len(props)} 个）：")
        for p in props:
            print(f"  {p.id}《{p.name}》 持有：{p.owner or '—'} 状态：{p.status}")

    def map_view(self, node: Optional[str] = None, full: bool = False) -> None:
        m = self.worldmap()
        if not m.nodes:
            print("地图为空")
            return
        if node:
            t = next((n for n in m.nodes if n.name == node or n.id == node), None)
            if not t:
                print(f"找不到地点：{node}")
                return
            print(f"\n📍 {t.name}（id={t.id}，{t.type}）")
            print(f"   地形：{t.terrain or '未描述'}")
            print(f"   区域：{t.region or '未描述'}")
            print(f"   描述：{t.description or '未描述'}")
            print(f"   状态：{t.status}")
            if t.factions:
                print(f"   势力：{', '.join(t.factions)}")
            if t.characters:
                print(f"   当前人物：{', '.join(t.characters)}")
            if t.events:
                print(f"   事件（{len(t.events)} 条）：")
                for e in t.events[-10:]:
                    print(f"     · {e}")
            adj = [e for e in m.edges
                   if e.source == t.id or e.target == t.id]
            if adj:
                print("   相邻：")
                for e in adj:
                    oid = e.target if e.source == t.id else e.source
                    o = next((n for n in m.nodes if n.id == oid), None)
                    if o:
                        print(f"     - {o.name}（{e.type}）")
            return
        print(f"\n🗺️  地图图谱：{len(m.nodes)} 个地点，{len(m.edges)} 条通路\n")
        if m.regions:
            print(f"大区域：{'、'.join(m.regions)}\n")
        for n in m.nodes:
            extra = []
            if n.terrain:
                extra.append(f"地形:{n.terrain}")
            if n.characters:
                extra.append(f"人物:{len(n.characters)}")
            if n.events:
                extra.append(f"事件:{len(n.events)}")
            print(f"  {n.id:>7}  {n.name}  [{n.type}]  {' '.join(extra)}")
            if full:
                if n.description:
                    print(f"           {n.description}")
                if n.factions:
                    print(f"           势力：{', '.join(n.factions)}")
                if n.characters:
                    print(f"           人物：{', '.join(n.characters)}")
        if m.edges:
            print("\n通路：")
            by_id = {n.id: n for n in m.nodes}
            for e in m.edges:
                a = by_id.get(e.source, MapNode(id=e.source))
                b = by_id.get(e.target, MapNode(id=e.target))
                dist = f"（{e.distance}）" if e.distance else ""
                print(f"  {a.name} —{e.type}— {b.name} {dist}")
        print()

    # ---------------- 统计 ----------------
    def stats(self) -> None:
        log = self.store.load("progress", []) or []
        if not log:
            print("还没有写作记录")
            return
        total_words = sum(x.get("word_count", 0) for x in log)
        by_date = {}
        for x in log:
            day = x["timestamp"][:10]
            by_date[day] = by_date.get(day, 0) + x.get("word_count", 0)
        today = datetime.now().strftime("%Y-%m-%d")
        print(f"\n📊 《{self.title}》写作统计\n")
        print(f"总字数：{total_words:,}")
        print(f"总章节：{len(log)}")
        if by_date:
            avg = total_words / len(by_date)
            print(f"日均：{avg:,.0f} 字 / 天")
        print(f"今日：{by_date.get(today, 0):,} 字")
        print(f"\n最近 7 天：")
        for d in sorted(by_date)[-7:]:
            print(f"  {d}: {by_date[d]:,} 字")

    # ---------------- 记忆查看 ----------------
    def memory_view(self, query="", k=10, list_all=False,
                    pinned_only=False, chapter=None) -> None:
        items = self.memories()
        if not items:
            print("记忆库为空")
            return
        if list_all:
            for it in sorted(items, key=lambda x: (x.chapter, x.id)):
                print(f"{'📌' if it.pinned else '  '} "
                      f"[第{it.chapter}章·{it.type}] {it.text}")
            return
        if pinned_only:
            for it in sorted([x for x in items if x.pinned],
                             key=lambda x: -x.importance):
                print(f"📌 [第{it.chapter}章] {it.text}")
            return
        if chapter and not query:
            volumes = self.outline()
            _, plan = self._find_plan(volumes, chapter)
            if plan:
                query = " ".join(filter(None, [
                    plan.title, plan.summary, plan.goal, plan.conflict,
                    " ".join(plan.key_events or [])]))
        if not query:
            print("请提供 --query 或用 --list / --pinned")
            return
        results = MemoryRetriever(items).search(
            query, current_chapter=chapter or 0, k=k)
        print(f"🔍 检索「{query[:60]}…」→ {len(results)} 条：")
        for it in results:
            print(f"  [第{it.chapter}章·{it.type}·imp={it.importance:.1f}] {it.text}")

    # ---------------- 一致性检查 ----------------
    def review(self, chapter: Optional[int] = None) -> List[str]:
        if chapter is None:
            written = self.store.list_chapters()
            if not written:
                print("还没有已写章节")
                return []
            chapter = written[-1]
        text = self.store.load_chapter_text(chapter)
        if not text:
            print(f"第 {chapter} 章正文不存在")
            return []
        recent = [s for s in self.summaries() if s.index < chapter][-5:]
        issues = agents.consistency_check(
            self.llm, text, self.world(), self.characters(),
            self.foreshadows(), recent,
        )
        if issues:
            print(f"⚠️ 第 {chapter} 章发现 {len(issues)} 个问题：")
            for i, s in enumerate(issues, 1):
                print(f"  {i}. {s}")
        else:
            print(f"✅ 第 {chapter} 章未发现硬伤。")
        return issues

    # ---------------- 导出 ----------------
    def export(self, fmt: str = "md", by_volume: bool = False) -> str:
        out_dir = self.store.dir / "exports"
        out_dir.mkdir(exist_ok=True)
        chapters = self.store.list_chapters()
        if fmt == "md":
            parts = [f"# {self.title}\n"]
            for idx in chapters:
                parts.append(self.store.load_chapter_text(idx))
            path = out_dir / f"{self.title}.md"
            path.write_text("\n\n---\n\n".join(parts), encoding="utf-8")
        elif fmt == "txt":
            if by_volume:
                volumes = self.outline()
                for v in volumes:
                    vol_ch = [c.index for c in v.chapters if c.index in chapters]
                    if not vol_ch:
                        continue
                    path = out_dir / f"{self.title}-第{v.index}卷-{v.title}.txt"
                    parts = [self.store.load_chapter_text(i) for i in vol_ch]
                    path.write_text("\n\n".join(parts), encoding="utf-8")
                    print(f"  📄 {path}")
                return str(out_dir)
            parts = [self.store.load_chapter_text(i) for i in chapters]
            path = out_dir / f"{self.title}.txt"
            path.write_text("\n\n".join(parts), encoding="utf-8")
        elif fmt == "epub":
            try:
                from ebooklib import epub
                book = epub.EpubBook()
                book.set_title(self.title)
                book.set_language("zh")
                items = []
                for idx in chapters:
                    text = self.store.load_chapter_text(idx)
                    c = epub.EpubHtml(title=f"第{idx}章",
                                      file_name=f"ch{idx}.xhtml")
                    c.content = f"<h1>第{idx}章</h1><pre>{text}</pre>"
                    book.add_item(c)
                    items.append(c)
                book.toc = items
                book.add_item(epub.EpubNcx())
                book.add_item(epub.EpubNav())
                book.spine = ["nav"] + items
                path = out_dir / f"{self.title}.epub"
                epub.write_epub(str(path), book)
            except ImportError:
                print("❌ 需要 ebooklib：pip install ebooklib")
                return ""
        elif fmt == "docx":
            try:
                from docx import Document
                doc = Document()
                doc.add_heading(self.title, 0)
                for idx in chapters:
                    doc.add_heading(f"第{idx}章", level=1)
                    doc.add_paragraph(self.store.load_chapter_text(idx))
                path = out_dir / f"{self.title}.docx"
                doc.save(str(path))
            except ImportError:
                print("❌ 需要 python-docx：pip install python-docx")
                return ""
        elif fmt == "json":
            data = {
                "title": self.title,
                "chapters": {str(i): self.store.load_chapter_text(i)
                             for i in chapters},
                "world": self.store.load("world", {}),
                "characters": self.store.load("characters", []),
                "factions": self.store.load("factions", []),
                "outline": self.store.load("outline", []),
            }
            path = out_dir / f"{self.title}.json"
            path.write_text(json.dumps(data, ensure_ascii=False, indent=2),
                            encoding="utf-8")
        else:
            print(f"❌ 不支持的格式：{fmt}")
            return ""
        print(f"✅ 已导出：{path}")
        return str(path)

    # ---------------- 备份 ----------------
    def export_bundle(self) -> str:
        out_dir = self.store.dir / "exports"
        out_dir.mkdir(exist_ok=True)
        path = out_dir / f"{self.title}-bundle.zip"
        with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in self.store.dir.glob("*.json"):
                zf.write(f, f.name)
            cd = self.store.dir / "chapters"
            if cd.exists():
                for f in cd.glob("*.md"):
                    zf.write(f, f"chapters/{f.name}")
            sd = self.store.dir / "snapshots"
            if sd.exists():
                for f in sd.glob("*.json"):
                    zf.write(f, f"snapshots/{f.name}")
        print(f"✅ 打包完成：{path}")
        return str(path)

    def import_bundle(self, zip_path: str) -> None:
        if not Path(zip_path).exists():
            print(f"❌ 找不到文件：{zip_path}")
            return
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(self.store.dir)
        print(f"✅ 已导入到：{self.store.dir}")

    def import_chapters(self, md_path: str) -> None:
        p = Path(md_path)
        if not p.exists():
            print(f"❌ 找不到文件：{md_path}")
            return
        text = p.read_text(encoding="utf-8")
        pattern = re.compile(r"^#{1,2}\s*第\s*(\d+)\s*章.*$", re.MULTILINE)
        matches = list(pattern.finditer(text))
        if not matches:
            print("❌ 未找到章节标记（# 第N章）")
            return
        for i, m in enumerate(matches):
            idx = int(m.group(1))
            start = m.end()
            end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
            body = text[start:end].strip()
            self.store.save_chapter_text(idx, body)
            print(f"  📥 第{idx}章 已导入（{len(body)} 字符）")
        print("✅ 导入完成")

    def revise(self, start: int, end: int, instruction: str = "") -> None:
        for i in range(start, end + 1):
            if i not in self.store.list_chapters():
                print(f"⚠️ 第{i}章尚未写，跳过")
                continue
            print(f"🔄 重写第 {i} 章…")
            self.write_chapter(i, overwrite=True, instruction=instruction)