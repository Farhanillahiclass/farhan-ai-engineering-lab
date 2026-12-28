from pathlib import Path
from zipfile import ZipFile
import re

ROOT = Path(__file__).resolve().parents[1]
ZIP_DIR = ROOT / "downloads" / "projects"

TEXT_TYPES = {
    ".py", ".js", ".ts", ".json", ".ipynb", ".yaml", ".yml",
    ".toml", ".ini", ".cfg", ".txt", ".md", ".html", ".xml",
    ".sh", ".bat", ".ps1", ".env", ".sql"
}

PATTERNS = {
    "Private key": re.compile(
        r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----"
    ),
    "GitHub token": re.compile(
        r"\b(?:ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})\b"
    ),
    "AWS access key": re.compile(r"\bAKIA[0-9A-Z]{16}\b"),
    "Google API key": re.compile(r"\bAIza[0-9A-Za-z_-]{30,}\b"),
    "Slack token": re.compile(r"\bxox[baprs]-[A-Za-z0-9-]{10,}\b"),
    "Telegram bot token": re.compile(r"\b\d{8,12}:[A-Za-z0-9_-]{30,}\b"),
    "Secret assignment": re.compile(
        r"""(?i)\b(api[_-]?key|access[_-]?token|client[_-]?secret|password)\b"""
        r"""\s*[:=]\s*["'][^"'\s]{8,}["']"""
    ),
}

def main():
    archives = sorted(ZIP_DIR.glob("*.zip"))
    print(f"ZIP archives found: {len(archives)}")
    total_findings = 0

    for archive in archives:
        findings = []

        with ZipFile(archive) as zf:
            for item in zf.infolist():
                if item.is_dir():
                    continue

                name = Path(item.filename).name.lower()

                if name in {
                    ".env", "credentials.json", "secrets.json", "token.json"
                }:
                    findings.append((item.filename, "Sensitive filename"))
                    continue

                if Path(item.filename).suffix.lower() not in TEXT_TYPES:
                    continue

                if item.file_size > 5 * 1024 * 1024:
                    continue

                try:
                    content = zf.read(item).decode("utf-8", errors="ignore")
                except Exception:
                    continue

                for category, pattern in PATTERNS.items():
                    if pattern.search(content):
                        findings.append((item.filename, category))

        if findings:
            total_findings += len(findings)
            print(f"\nREVIEW: {archive.name}")
            for filename, category in findings:
                print(f"  [{category}] {filename}")
        else:
            print(f"PASS: {archive.name}")

    print(f"\nTotal findings requiring review: {total_findings}")
    print("This is a heuristic scan, not a guarantee of secret-free files.")

if __name__ == "__main__":
    main()
