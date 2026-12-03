"""A run is kept only when the tool tape has at least one call."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['episodictape']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import episodictape

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, called):
    tape = []
    if called:
        episodictape.record(tape, "read_file", {"path": "lease.py"}, "March")
    summary = episodictape.summarize(tape)
    if summary["count"] == 0:
        return _refuse("no calls")
    return _keep(directory, summary["tools"][0])
