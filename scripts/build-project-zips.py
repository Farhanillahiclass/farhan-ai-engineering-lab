from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "projects" / "source"
OUTPUT = ROOT / "downloads" / "projects"

PROJECTS = [
    "AI-Sales-Outreach-Agent-Make",
    "bacterial-growth-diffusion-simulator",
    "chatbot",
    "edu-opportunities-alert-bot",
    "Exoplanet-Detection-DeepLearning",
    "Galaxy-Classification-SDSS-ML",
    "Iris-Classification-using-KNN-Pipeline",
    "loan-approval-logistic-regression",
    "phishing-url-detector",
    "python_programming",
    "Python-Core-and-Advanced-Handbook",
    "quantum_star_simulation",
    "simple_ai_chatbot",
    "smart-vision-assistant-pro",
    "student-performance-eda-feature-engineering",
    "taskflow-cli",
    "tech-stack-recommender",
]

EXCLUDED_DIRS = {
    ".git", ".venv", "venv", "env",
    "__pycache__", ".pytest_cache", ".mypy_cache",
    ".idea", ".vscode", "node_modules",
    ".ipynb_checkpoints",
}

SECRET_NAMES = {
    ".env", "credentials.json", "secrets.json",
    "token.json", "service-account.json",
    "id_rsa", "id_ed25519",
}

def should_exclude(path: Path) -> bool:
    parts = {part.lower() for part in path.parts}
    name = path.name.lower()

    if parts & EXCLUDED_DIRS:
        return True

    if name in SECRET_NAMES:
        return True

    # Keep .env.example, but never include actual .env files.
    if name == ".env" or (name.startswith(".env.") and name != ".env.example"):
        return True

    if name.endswith((".pem", ".key", ".p12", ".pfx")):
        return True

    if re.search(r"(secret|credential|private[-_]?key)", name):
        return True

    return False

def main():
    OUTPUT.mkdir(parents=True, exist_ok=True)
    results = []
    failures = []

    for project in PROJECTS:
        folder = SOURCE / project

        if not folder.is_dir():
            failures.append(f"MISSING PROJECT: {project}")
            continue

        archive = OUTPUT / f"{project}.zip"
        included = 0
        skipped = []

        with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=8) as zf:
            for path in sorted(folder.rglob("*")):
                if not path.is_file() or path.is_symlink():
                    continue

                relative = path.relative_to(folder)

                if should_exclude(relative):
                    skipped.append(str(relative))
                    continue

                if path.stat().st_size > 95 * 1024 * 1024:
                    skipped.append(f"{relative} (over 95 MB)")
                    continue

                zf.write(path, Path(project) / relative)
                included += 1

        if included == 0:
            archive.unlink(missing_ok=True)
            failures.append(f"EMPTY ARCHIVE: {project}")
            continue

        # Re-open archive to verify ZIP integrity.
        with ZipFile(archive, "r") as check:
            bad_file = check.testzip()

        if bad_file:
            archive.unlink(missing_ok=True)
            failures.append(f"CORRUPT ZIP: {project} -> {bad_file}")
            continue

        size_mb = archive.stat().st_size / (1024 * 1024)
        results.append((project, included, size_mb))
        print(f"OK: {project} | {included} files | {size_mb:.2f} MB")

        if skipped:
            print(f"  Excluded {len(skipped)} sensitive/cache/large items.")

    print("\n===== ZIP BUILD SUMMARY =====")
    print(f"Successful: {len(results)}/{len(PROJECTS)}")
    print(f"Failed: {len(failures)}")

    if failures:
        for failure in failures:
            print("ERROR:", failure)
        raise SystemExit(1)

    print(f"\nZIP directory: {OUTPUT}")

if __name__ == "__main__":
    main()
