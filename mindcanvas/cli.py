import argparse
from pathlib import Path
from typing import List

from .storage import FileStore


def cmd_init(args: argparse.Namespace) -> None:
    root = Path(args.path).resolve()
    fs = FileStore(root)
    fs.init()
    print(f"Initialized MindCanvas at {root}")


def cmd_add(args: argparse.Namespace) -> None:
    root = Path(args.path).resolve()
    fs = FileStore(root)
    fs.init()
    tags: List[str] = args.tags or []
    note = fs.create(args.title, args.body, tags)
    print(note.id)


def cmd_list(args: argparse.Namespace) -> None:
    root = Path(args.path).resolve()
    fs = FileStore(root)
    for n in fs.list():
        tag_s = (",".join(n.tags)) if n.tags else "-"
        print(f"{n.id}\t{n.title}\t{tag_s}")


def cmd_export(args: argparse.Namespace) -> None:
    root = Path(args.path).resolve()
    fs = FileStore(root)
    out = fs.export_jsonl()
    print(out)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="mindcanvas", description="Local-first notes scratchpad (no sync, just files)")
    p.add_argument("--path", default=".", help="workspace directory (default: .)")
    sub = p.add_subparsers(dest="cmd", required=True)

    sp = sub.add_parser("init", help="initialize workspace")
    sp.set_defaults(func=cmd_init)

    sp = sub.add_parser("add", help="add a note")
    sp.add_argument("title")
    sp.add_argument("body")
    sp.add_argument("--tags", nargs="*")
    sp.set_defaults(func=cmd_add)

    sp = sub.add_parser("list", help="list notes")
    sp.set_defaults(func=cmd_list)

    sp = sub.add_parser("export", help="export as JSONL")
    sp.set_defaults(func=cmd_export)
    return p


def main(argv: List[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    args.func(args)
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
