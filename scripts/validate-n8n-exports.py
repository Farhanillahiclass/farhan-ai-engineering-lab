#!/usr/bin/env python3
"""Locally validate n8n JSON exports stored in each workflow's own folder."""
from __future__ import annotations
import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / "workflows" / "n8n"
def validate(path: Path) -> list[str]:
    errors = []
    try: data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc: return [f"{path}: invalid JSON: {exc}"]
    nodes = data.get("nodes")
    if not isinstance(nodes, list): return [f"{path}: missing nodes array"]
    names, ids = [n.get("name") for n in nodes], [n.get("id") for n in nodes]
    if len(names) != len(set(names)): errors.append(f"{path}: duplicate node names")
    if len(ids) != len(set(ids)): errors.append(f"{path}: duplicate node IDs")
    if any(not n for n in names): errors.append(f"{path}: node missing name")
    if any(not n for n in ids): errors.append(f"{path}: node missing ID")
    if data.get("active") is not False: errors.append(f"{path}: public workflow must be inactive")
    if any("credentials" in n for n in nodes): errors.append(f"{path}: credential binding found")
    known = set(names)
    for source, outputs in data.get("connections", {}).items():
        if source not in known: errors.append(f"{path}: unknown connection source {source}")
        for branches in outputs.values():
            for branch in branches:
                for edge in branch:
                    if edge.get("node") not in known: errors.append(f"{path}: dangling connection target")
    return errors
def main() -> int:
    files = sorted(p for folder in WORKFLOWS.iterdir() if folder.is_dir() for p in [folder / "workflow.json"] if p.is_file())
    if not files:
        print("No workflow.json files found under workflows/n8n/"); return 2
    all_errors = []
    for path in files:
        errors = validate(path)
        if errors: all_errors.extend(errors); print(f"FAIL {path.parent.name}")
        else: print(f"PASS {path.parent.name}")
    if all_errors:
        print("\\n".join(all_errors)); return 1
    print(f"\\nPASS: {len(files)} n8n workflow exports validated."); return 0
if __name__ == "__main__": raise SystemExit(main())
