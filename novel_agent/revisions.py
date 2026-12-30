import json
from pathlib import Path
from typing import List, Optional

from .models import Revision, to_dict, from_dict


class RevisionStore:
    def __init__(self, project_dir: Path):
        self.dir = Path(project_dir)
        self.file = self.dir / "revisions.json"
        self.snapshot_dir = self.dir / "snapshots"
        self.snapshot_dir.mkdir(exist_ok=True)

    def load(self) -> List[Revision]:
        if not self.file.exists():
            return []
        with open(self.file, encoding="utf-8") as f:
            data = json.load(f)
        return [from_dict(Revision, d) for d in data]

    def save(self, revisions: List[Revision]) -> None:
        with open(self.file, "w", encoding="utf-8") as f:
            json.dump([to_dict(r) for r in revisions], f, ensure_ascii=False, indent=2)

    def next_id(self, revisions: List[Revision]) -> str:
        max_num = 0
        for r in revisions:
            try:
                max_num = max(max_num, int(r.id.split("-")[1]))
            except Exception:
                pass
        return f"rev-{max_num + 1:04d}"

    def snapshot_path(self, revision_id: str) -> Path:
        return self.snapshot_dir / f"{revision_id}.json"

    def save_snapshot(self, revision_id: str, data: dict) -> None:
        with open(self.snapshot_path(revision_id), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load_snapshot(self, revision_id: str) -> Optional[dict]:
        p = self.snapshot_path(revision_id)
        if not p.exists():
            return None
        with open(p, encoding="utf-8") as f:
            return json.load(f)