from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re
ROOT = Path(__file__).resolve().parents[1]
PROJECTS_DIR = ROOT / "projects"
PROJECTS = [
    "ai-sales-outreach-agent",
    "bacterial-growth-diffusion-simulator",
    "whatsapp-automation-mvp",
    "education-opportunities-alert-bot",
    "exoplanet-detection",
    "galaxy-classification",
    "iris-knn-classifier",
    "loan-approval-classifier",
    "phishing-url-detector",
    "python-programming",
    "python-core-handbook",
    "quantum-star-simulation",
    "pyguide-ai",
    "smart-vision-assistant",
    "student-performance-analysis",
    "taskflow-cli",
    "tech-stack-recommender"
]
EXCLUDED = {".git", ".venv", "venv", "env", "__pycache__", ".pytest_cache", ".mypy_cache", ".idea", ".vscode", "node_modules", ".ipynb_checkpoints"}
SECRET_NAMES = {".env", "credentials.json", "secrets.json", "token.json", "service-account.json", "id_rsa", "id_ed25519"}
def excluded(path):
    name = path.name.lower()
    if {p.lower() for p in path.parts} & EXCLUDED: return True
    if name in SECRET_NAMES or name.endswith((".pem", ".key", ".p12", ".pfx")): return True
    if name == ".env" or (name.startswith(".env.") and name != ".env.example"): return True
    if re.search(r"(secret|credential|private[-_]?key)", name): return True
    return path.suffix.lower() == ".zip"
def main():
    failures = []
    for slug in PROJECTS:
        folder = PROJECTS_DIR / slug
        if not folder.is_dir() or not (folder / "README.md").is_file():
            failures.append(f"MISSING PROJECT OR README: {slug}"); continue
        archive = folder / f"{slug}.zip"; count = 0
        with ZipFile(archive, "w", ZIP_DEFLATED, compresslevel=8) as zf:
            for path in sorted(folder.rglob("*")):
                if not path.is_file() or path.is_symlink(): continue
                rel = path.relative_to(folder)
                if excluded(rel) or path.stat().st_size > 95 * 1024 * 1024: continue
                zf.write(path, Path(slug) / rel); count += 1
        with ZipFile(archive) as check: bad = check.testzip()
        if bad or not count:
            archive.unlink(missing_ok=True); failures.append(f"INVALID ZIP: {slug} ({bad or 'empty'})")
        else: print(f"PASS {slug}: {count} files, {archive.stat().st_size / 1048576:.2f} MB")
    if failures: raise SystemExit("\\n".join(failures))
    print(f"\\nPASS: all {len(PROJECTS)} project ZIPs built inside their project folders.")
if __name__ == "__main__": main()
