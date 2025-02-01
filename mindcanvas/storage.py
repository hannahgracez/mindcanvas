import json
import uuid
from pathlib import Path
from typing import Iterable, List

from .models import Note


class FileStore:
    def __init__(self, root: Path):
        self.root = root
        self.notes_dir = self.root / "notes"
        self.export_dir = self.root / "export"

    def init(self) -> None:
        self.notes_dir.mkdir(parents=True, exist_ok=True)
        self.export_dir.mkdir(parents=True, exist_ok=True)

    def create(self, title: str, body: str, tags: List[str]) -> Note:
        nid = uuid.uuid4().hex[:12]
        note = Note(id=nid, title=title, body=body, tags=tags)
        path = self.notes_dir / f"{nid}.md"
        path.write_text(note.to_markdown(), encoding="utf-8")
        return note

    def list(self) -> List[Note]:
        items: List[Note] = []
        for p in sorted(self.notes_dir.glob("*.md")):
            items.append(Note.from_markdown(p))
        return items

    def export_jsonl(self) -> Path:
        out = self.export_dir / "notes.jsonl"
        with out.open("w", encoding="utf-8") as f:
            for n in self.list():
                f.write(json.dumps({
                    "id": n.id,
                    "title": n.title,
                    "tags": n.tags,
                    "created_at": n.created_at.isoformat(),
                    "updated_at": n.updated_at.isoformat(),
                    "body": n.body.strip(),
                }) + "\n")
        return out

