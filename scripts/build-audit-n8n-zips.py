from pathlib import Path
import hashlib
import json
import re
import sys
import zipfile
import tempfile
import os

ROOT = Path(__file__).resolve().parent.parent
SOURCE = ROOT / "automation/n8n/projects"
BUILD = ROOT / "build/n8n-workflows"
OUTPUT = ROOT / "downloads/n8n-workflows"


SECRET_PATTERNS = [
    re.compile(r"Bearer\s+(?!REPLACE_WITH)[A-Za-z0-9._~+/=-]{12,}", re.I),
    re.compile(r"sk-[A-Za-z0-9]{20,}"),
    re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}"),
    re.compile(r"AIza[0-9A-Za-z_-]{30,}"),
]

def fail(message):
    raise RuntimeError(message)

def inspect_workflow(path):
    data = json.loads(path.read_text(encoding="utf-8"))

    if data.get("active") is True:
        fail(f"{path.name}: workflow must remain inactive")

    nodes = data.get("nodes")
    connections = data.get("connections")

    if not isinstance(nodes, list) or not isinstance(connections, dict):
        fail(f"{path}: invalid workflow structure")

    names, ids = [], []
    for node in nodes:
        name = node.get("name")
        node_id = node.get("id")

        if not name or not node_id:
            fail(f"{path}: node missing name or ID")

        names.append(name)
        ids.append(node_id)

    if len(names) != len(set(names)):
        fail(f"{path}: duplicate node names")

    if len(ids) != len(set(ids)):
        fail(f"{path}: duplicate node IDs")

    known_names = set(names)

    for source, outputs in connections.items():
        if source not in known_names:
            fail(f"{path}: unknown connection source: {source}")

        if not isinstance(outputs, dict):
            fail(f"{path}: invalid connection output for {source}")

        for output_type in outputs.values():
            if not isinstance(output_type, list):
                fail(f"{path}: invalid connection list")

            for group in output_type:
                if not isinstance(group, list):
                    fail(f"{path}: invalid connection group")

                for edge in group:
                    target = edge.get("node")
                    if target not in known_names:
                        fail(f"{path}: dangling connection target: {target}")

    serialized = json.dumps(data, ensure_ascii=False)

    for pattern in SECRET_PATTERNS:
        if pattern.search(serialized):
            fail(f"{path}: possible hardcoded credential detected")

    # Check non-placeholder Authorization header values.
    for node in nodes:
        headers = (
            node.get("parameters", {})
                .get("headerParameters", {})
                .get("parameters", [])
        )
        for header in headers:
            if str(header.get("name", "")).lower() == "authorization":
                value = str(header.get("value", ""))
                if value and "REPLACE_WITH" not in value:
                    fail(
                        f"{path}: non-placeholder Authorization header "
                        f"in node {node.get('name')}"
                    )

    return len(nodes)

def sha256(path):
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()

def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)

    source_dirs = sorted(p for p in SOURCE.iterdir() if p.is_dir())
    build_dirs = sorted(p for p in BUILD.iterdir() if p.is_dir())

    if not source_dirs:
        fail("No workflow source folders found.")

    if {p.name for p in source_dirs} != {p.name for p in build_dirs}:
        fail("Source/build folder sets do not match")

    print(f"Found {len(source_dirs)} matching source/build projects.")

    results = []

    for source_dir in source_dirs:
        slug = source_dir.name
        build_dir = BUILD / slug

        workflow = build_dir / "workflow.json"
        readme = build_dir / "README.md"

        if not workflow.is_file() or not readme.is_file():
            fail(f"{slug}: missing workflow.json or README.md")

        node_count = inspect_workflow(workflow)

        zip_path = OUTPUT / f"{slug}.zip"

        # Create a temporary ZIP, verify it, then replace the old ZIP.
        fd, temp_name = tempfile.mkstemp(
            prefix=f".{slug}-",
            suffix=".zip",
            dir=OUTPUT
        )
        os.close(fd)
        temp_path = Path(temp_name)

        try:
            with zipfile.ZipFile(
                temp_path, "w", compression=zipfile.ZIP_DEFLATED
            ) as archive:
                archive.write(workflow, f"{slug}/workflow.json")
                archive.write(readme, f"{slug}/README.md")

            with zipfile.ZipFile(temp_path, "r") as archive:
                members = set(archive.namelist())

                if members != {
                    f"{slug}/workflow.json",
                    f"{slug}/README.md"
                }:
                    fail(f"{slug}: unexpected ZIP contents")

                bad_member = archive.testzip()
                if bad_member:
                    fail(f"{slug}: ZIP integrity error: {bad_member}")

                packaged = json.loads(
                    archive.read(f"{slug}/workflow.json").decode("utf-8")
                )

                if packaged != json.loads(workflow.read_text(encoding="utf-8")):
                    fail(f"{slug}: packaged JSON differs from build JSON")

            os.replace(temp_path, zip_path)

        finally:
            if temp_path.exists():
                temp_path.unlink()

        results.append((slug, node_count, zip_path.stat().st_size, sha256(zip_path)))
        print(f"PASS: {slug} | {node_count} nodes")

    actual_zips = list(OUTPUT.glob("*.zip"))
    expected_zip_names = {f"{p.name}.zip" for p in source_dirs}
    actual_zip_names = {p.name for p in actual_zips}
    if actual_zip_names != expected_zip_names:
        fail(f"ZIP set does not match workflow source set. Expected {sorted(expected_zip_names)}, found {sorted(actual_zip_names)}")

    print("\n===== FINAL PACKAGE REPORT =====")
    for slug, nodes, size, digest in results:
        print(f"{slug}: nodes={nodes}, bytes={size}, sha256={digest}")

    print("\nZIP count:", len(actual_zips))
    print("JSON validation: PASS")
    print("Secret pattern scan: PASS (heuristic)")
    print("ZIP integrity: PASS")
    print("ZIP contents: PASS")
    print(f"\nRESULT: ALL {len(results)} PACKAGES PASSED")

if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print("\nAUDIT FAILED:", error)
        sys.exit(1)
