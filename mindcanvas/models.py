from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import List, Optional


@dataclass
class Note:
    id: str
    title: str
    body: str
    tags: List[str] = field(default_factory=list)
    created_at: datetime = field(default_factory=datetime.utcnow)
    updated_at: datetime = field(default_factory=datetime.utcnow)

    def to_markdown(self) -> str:
        header = ["---", f"id: {self.id}", f"title: {self.title}", f"tags: {','.join(self.tags)}", f"created_at: {self.created_at.isoformat()}", f"updated_at: {self.updated_at.isoformat()}", "---", ""]
        return "\n".join(header + [self.body.strip(), ""])  # trailing newline

    @staticmethod
    def from_markdown(path: Path) -> "Note":
        text = path.read_text(encoding="utf-8")
        if text.startswith("---\n"):
            try:
                header, body = text.split("\n---\n", 1)
                lines = [l.strip() for l in header.splitlines()[1:]]
                meta = {}
                for l in lines:
                    if ":" in l:
                        k, v = l.split(":", 1)
                        meta[k.strip()] = v.strip()
                tags = [t for t in meta.get("tags", "").split(",") if t]
                return Note(
                    id=meta.get("id", path.stem),
                    title=meta.get("title", path.stem),
                    body=body.strip() + "\n",
                    tags=tags,
                    created_at=datetime.fromisoformat(meta.get("created_at")) if meta.get("created_at") else datetime.utcnow(),
                    updated_at=datetime.fromisoformat(meta.get("updated_at")) if meta.get("updated_at") else datetime.utcnow(),
                )
            except Exception:
                pass
        # fallback minimal
        return Note(id=path.stem, title=path.stem, body=text, tags=[])

