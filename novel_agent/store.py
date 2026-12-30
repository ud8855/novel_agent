import json
from pathlib import Path


class ProjectStore:
    def __init__(self, root: str, title: str):
        self.title = title
        self.dir = Path(root) / title
        self.dir.mkdir(parents=True, exist_ok=True)

    def path(self, name: str) -> Path:
        return self.dir / f"{name}.json"

    def save(self, name: str, data) -> None:
        with open(self.path(name), "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2)

    def load(self, name: str, default=None):
        p = self.path(name)
        if not p.exists():
            return default
        with open(p, encoding="utf-8") as f:
            return json.load(f)

    def save_chapter_text(self, index: int, text: str) -> None:
        d = self.dir / "chapters"
        d.mkdir(exist_ok=True)
        (d / f"{index:03d}.md").write_text(text, encoding="utf-8")

    def load_chapter_text(self, index: int) -> str:
        p = self.dir / "chapters" / f"{index:03d}.md"
        return p.read_text(encoding="utf-8") if p.exists() else ""

    def list_chapters(self):
        d = self.dir / "chapters"
        if not d.exists():
            return []
        return sorted(int(p.stem) for p in d.glob("*.md"))