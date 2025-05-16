# MindCanvas

MindCanvas is a lightweight, local-first note and idea scratchpad for solo makers. It focuses on fast capture, simple tagging, and export-friendly plain files. No server, no database — just your notes in a folder.

Goals:
- Dead-simple: plain-text notes with optional front matter
- Local-first: no background services required
- Fast capture: a tiny CLI to add, tag, and list notes
- Portable: export to Markdown, JSONL, or CSV

This repo tracks the project from the first sketch to a minimal usable CLI. Commits show the slow, hobby-time cadence.

Status: pre-alpha. APIs may change.

\nA tiny CLI helps capture notes quickly.
\nA tiny CLI helps capture notes quickly.
\nUsage:\n- mindcanvas init --path notespace\n- mindcanvas add 'Idea' 'Text' --tags idea scratch\n- mindcanvas list\n- mindcanvas export
\nContributing: open an issue first; tiny PRs welcome.
\nExport: writes export/notes.jsonl with one note per line.
\nRequires Python 3.10+.
\nQuickstart:\npython -m mindcanvas.cli init --path ./mc
