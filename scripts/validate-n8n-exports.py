#!/usr/bin/env python3
"""Locally validate selected n8n JSON exports before committing or importing them."""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROJECTS = ROOT / "automation" / "n8n" / "projects"


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except Exception as exc:
        return [f"{path}: invalid JSON: {exc}"]

    nodes = data.get("nodes")
    if not isinstance(nodes, list):
        return [f"{path}: missing nodes array"]

    names = [node.get("name") for node in nodes]
    ids = [node.get("id") for node in nodes]
    if len(names) != len(set(names)):
        errors.append(f"{path}: duplicate node names")
    if len(ids) != len(set(ids)):
        errors.append(f"{path}: duplicate node IDs")
    if any(not name for name in names):
        errors.append(f"{path}: one or more nodes have no name")
    if any(not node_id for node_id in ids):
        errors.append(f"{path}: one or more nodes have no ID")

    for index, node in enumerate(nodes):
        if "credentials" in node:
            errors.append(f"{path}: node {index} still contains credential bindings")

    name_set = set(names)
    for source, outputs in data.get("connections", {}).items():
        if source not in name_set:
            errors.append(f"{path}: connection source not found: {source}")
        for branches in outputs.values():
            for branch in branches:
                for edge in branch:
                    target = edge.get("node")
                    if target not in name_set:
                        errors.append(f"{path}: connection target not found: {target}")

    if data.get("active") is not False:
        errors.append(f"{path}: workflow should be inactive in the public export")

    return errors


def main() -> int:
    files = sorted(PROJECTS.glob("*/workflow.json"))
    if not files:
        print("No workflow.json files found under automation/n8n/projects/")
        return 2

    all_errors: list[str] = []
    for path in files:
        errors = validate(path)
        if errors:
            all_errors.extend(errors)
            print(f"FAIL  {path.relative_to(ROOT)}")
        else:
            print(f"PASS  {path.relative_to(ROOT)}")

    if all_errors:
        print(f"\nValidation failed: {len(all_errors)} issue(s).")
        for error in all_errors:
            print(f"- {error}")
        return 1

    print(f"\nValidation passed for {len(files)} workflow export(s).")
    print("This checks JSON structure only; it does not test n8n import or runtime behavior.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
