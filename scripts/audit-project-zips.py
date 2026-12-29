from pathlib import Path
from zipfile import ZipFile
import re

ROOT = Path(__file__).resolve().parents[1]
PROJECTS_DIR = ROOT / "projects"
TEXT_TYPES = {".py", ".js", ".ts", ".json", ".ipynb", ".yaml", ".yml", ".toml", ".ini", ".cfg", ".txt", ".md", ".html", ".xml", ".sh", ".bat", ".ps1", ".sql"}
PATTERNS = {
    "Private key": re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"),
    "GitHub token": re.compile(r"\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b"),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Google API key": re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    "Telegram bot token": re.compile(r"\b\d{8,12}:[A-Za-z0-9_-]{30,}\b"),
}
def main():
    archives = sorted(p for folder in PROJECTS_DIR.iterdir() if folder.is_dir() for p in folder.glob("*.zip"))
    if not archives:
        raise SystemExit("No project ZIPs found inside projects/<project-name>/")
    findings = 0
    for archive in archives:
        issues = []
        with ZipFile(archive) as zf:
            bad = zf.testzip()
            if bad:
                issues.append(("ZIP integrity", bad))
            for item in zf.infolist():
                if item.is_dir() or Path(item.filename).suffix.lower() not in TEXT_TYPES or item.file_size > 5 * 1024 * 1024:
                    continue
                if Path(item.filename).name.lower() in {".env", "credentials.json", "secrets.json", "token.json"}:
                    issues.append(("Sensitive filename", item.filename))
                    continue
                content = zf.read(item).decode("utf-8", errors="ignore")
                for label, pattern in PATTERNS.items():
                    if pattern.search(content):
                        issues.append((label, item.filename))
        if issues:
            findings += len(issues)
            print(f"REVIEW {archive}:")
            for label, file in issues:
                print(f"  [{label}] {file}")
        else:
            print(f"PASS {archive.parent.name}: ZIP integrity and heuristic scan")
    print(f"\nReview findings: {findings}. Heuristic scan is not a guarantee of secret-free files.")

if __name__ == "__main__":
    main()
