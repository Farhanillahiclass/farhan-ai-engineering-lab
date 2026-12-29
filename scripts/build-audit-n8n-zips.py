from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json
import re

ROOT = Path(__file__).resolve().parents[1]
WORKFLOWS = ROOT / "workflows" / "n8n"
SECRET_PATTERNS = [
    re.compile(r"Bearer\s+(?!REPLACE_WITH)[A-Za-z0-9._~+/=-]{12,}", re.I),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
]
SECRET_NAMES = {".env", "credentials.json", "secrets.json", "token.json", "service-account.json"}

def validate(path: Path) -> int:
    data = json.loads(path.read_text(encoding="utf-8"))
    if data.get("active") is True:
        raise ValueError(f"{path}: public workflow must be inactive")
    nodes, connections = data.get("nodes"), data.get("connections")
    if not isinstance(nodes, list) or not isinstance(connections, dict):
        raise ValueError(f"{path}: invalid n8n structure")
    names = [n.get("name") for n in nodes]
    ids = [n.get("id") for n in nodes]
    if any(not n for n in names) or len(names) != len(set(names)):
        raise ValueError(f"{path}: missing or duplicate node names")
    if any(not n for n in ids) or len(ids) != len(set(ids)):
        raise ValueError(f"{path}: missing or duplicate node IDs")
    known = set(names)
    for source, outputs in connections.items():
        if source not in known:
            raise ValueError(f"{path}: unknown connection source {source}")
        for branches in outputs.values():
            for branch in branches:
                for edge in branch:
                    if edge.get("node") not in known:
                        raise ValueError(f"{path}: dangling connection target")
    raw = json.dumps(data, ensure_ascii=False)
    if any(p.search(raw) for p in SECRET_PATTERNS):
        raise ValueError(f"{path}: possible hardcoded secret")
    return len(nodes)

def main():
    folders = sorted(p for p in WORKFLOWS.iterdir() if p.is_dir() and (p / "workflow.json").is_file())
    if not folders:
        raise SystemExit("No workflow folders found in workflows/n8n/")
    failures = []
    for folder in folders:
        try:
            count = validate(folder / "workflow.json")
            archive = folder / f"{folder.name}.zip"
            with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=8) as zf:
                for path in sorted(folder.rglob("*")):
                    if not path.is_file() or path.is_symlink() or path.suffix.lower() == ".zip":
                        continue
                    if path.name.lower() in SECRET_NAMES or path.suffix.lower() in {".pem", ".key", ".p12", ".pfx"}:
                        continue
                    if any(part.lower() in {".git", ".venv", "__pycache__", "node_modules"} for part in path.parts):
                        continue
                    if path.stat().st_size > 95 * 1024 * 1024:
                        continue
                    zf.write(path, Path(folder.name) / path.relative_to(folder))
            with ZipFile(archive) as check:
                bad = check.testzip()
                if bad:
                    raise ValueError(f"corrupt ZIP member: {bad}")
            print(f"PASS {folder.name}: {count} nodes, ZIP built")
        except Exception as exc:
            failures.append(str(exc))
            print(f"FAIL {folder.name}: {exc}")
    if failures:
        raise SystemExit(f"{len(failures)} workflow(s) failed validation")
    print(f"PASS: all {len(folders)} n8n workflow folders validated and packaged")

if __name__ == "__main__":
    main()
