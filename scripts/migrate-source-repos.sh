#!/usr/bin/env bash
set -Eeuo pipefail

# Safe, explicit migration of approved source trees into projects/source/.
# Default mode is DRY RUN. Run with --apply only after reviewing the report.
# This script never deletes or modifies any original repository.

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PORTFOLIO_DIR="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
WORKSPACE_DIR="$(cd -- "${PORTFOLIO_DIR}/.." && pwd)"
SOURCE_DIR="${WORKSPACE_DIR}/source-repos"
DEST_ROOT="${PORTFOLIO_DIR}/projects/source"
HISTORY_DIR="${WORKSPACE_DIR}/audit/source-history"
REPORT_DIR="${WORKSPACE_DIR}/audit"
REPORT_FILE="${REPORT_DIR}/source-migration-preflight.txt"

MODE="dry-run"
if [[ "${1:-}" == "--apply" ]]; then
  MODE="apply"
elif [[ "${1:-}" != "" ]]; then
  echo "Usage: bash scripts/migrate-source-repos.sh [--apply]"
  exit 2
fi

REPOSITORIES=(
  "python_programming"
  "chatbot"
  "AI-Sales-Outreach-Agent-Make"
  "Galaxy-Classification-SDSS-ML"
  "quantum_star_simulation"
  "Exoplanet-Detection-DeepLearning."
  "simple_ai_chatbot"
  "tech-stack-recommender"
  "Iris-Classification-using-KNN-Pipeline"
  "smart-vision-assistant-pro"
  "edu-opportunities-alert-bot"
  "taskflow-cli"
  "student-performance-eda-feature-engineering"
  "bacterial-growth-diffusion-simulator"
  "loan-approval-logistic-regression"
  "Python-Core-and-Advanced-Handbook"
  "phishing-url-detector"
)

# Files with these names need manual review before public migration.
SENSITIVE_NAME_RE='(^|/)(\.env($|\.)|.*secret.*|.*credential.*|.*token.*|.*private.*|.*session.*|.*founder.*|id_rsa|id_ed25519|.*\.pem$|.*\.key$|.*service.account.*|.*client_secret.*)'
# Runtime/cache folders are not source deliverables.
EXCLUDES=(
  ".git"
  ".venv"
  "venv"
  "__pycache__"
  ".pytest_cache"
  ".mypy_cache"
  ".ruff_cache"
  "node_modules"
  ".idea"
  ".vscode"
  "dist"
  "build"
  "*.pyc"
  "*.pyo"
  ".DS_Store"
)

mkdir -p "${REPORT_DIR}" "${DEST_ROOT}"
: > "${REPORT_FILE}"
flagged=0
missing=0
existing=0

{
  echo "Source migration preflight"
  echo "Mode: ${MODE}"
  echo "Generated: $(date -Is)"
  echo "Source: ${SOURCE_DIR}"
  echo "Destination: ${DEST_ROOT}"
  echo
} | tee -a "${REPORT_FILE}"

for name in "${REPOSITORIES[@]}"; do
  safe_name="${name%.}"
  src="${SOURCE_DIR}/${safe_name}"
  dest="${DEST_ROOT}/${safe_name}"

  echo "## ${name}" | tee -a "${REPORT_FILE}"

  if [[ ! -d "${src}/.git" ]]; then
    echo "MISSING: expected Git clone at ${src}" | tee -a "${REPORT_FILE}"
    ((missing+=1))
    continue
  fi

  if [[ -e "${dest}" ]]; then
    echo "DESTINATION EXISTS: ${dest} (will not overwrite)" | tee -a "${REPORT_FILE}"
    ((existing+=1))
  fi

  while IFS= read -r -d '' file; do
    rel="${file#"${src}/"}"
    if [[ "${rel}" == ".env.example" ]]; then
      # This exact chatbot template was manually inspected: it contains placeholders only.
      # Any other .env* file remains subject to the sensitive-file review below.
      if [[ "${safe_name}" == "chatbot" ]]; then
        echo "SAFE TEMPLATE (manually inspected; placeholder values only): ${rel}" | tee -a "${REPORT_FILE}"
      else
        echo "REVIEW REQUIRED: ${rel}" | tee -a "${REPORT_FILE}"
        ((flagged+=1))
      fi
    elif [[ "${rel}" =~ ${SENSITIVE_NAME_RE} ]]; then
      echo "REVIEW REQUIRED: ${rel}" | tee -a "${REPORT_FILE}"
      ((flagged+=1))
    fi
  done < <(find "${src}" -type f -not -path "*/.git/*" -print0)

  echo "Tracked files: $(git -C "${src}" ls-files | wc -l | tr -d ' ')" | tee -a "${REPORT_FILE}"
  echo "Latest commit: $(git -C "${src}" log -1 --format='%h %s')" | tee -a "${REPORT_FILE}"
  echo | tee -a "${REPORT_FILE}"
done

{
  echo "Summary: missing clones=${missing}; existing destinations=${existing}; sensitive-name reviews=${flagged}"
  echo "Report: ${REPORT_FILE}"
} | tee -a "${REPORT_FILE}"

if [[ "${MODE}" == "dry-run" ]]; then
  echo
  echo "DRY RUN ONLY. No source files were copied and no original repositories were changed."
  echo "Review the report. Resolve every flagged file and ensure all 17 clones exist."
  echo "Then run: bash scripts/migrate-source-repos.sh --apply"
  exit 0
fi

if [[ "${missing}" -gt 0 || "${existing}" -gt 0 || "${flagged}" -gt 0 ]]; then
  echo "STOP: migration blocked. Resolve missing clones, destination conflicts and sensitive-file review flags first."
  exit 1
fi

mkdir -p "${HISTORY_DIR}"

for name in "${REPOSITORIES[@]}"; do
  safe_name="${name%.}"
  src="${SOURCE_DIR}/${safe_name}"
  dest="${DEST_ROOT}/${safe_name}"
  bundle="${HISTORY_DIR}/${safe_name}.bundle"

  echo "Backing up Git history: ${safe_name}"
  git -C "${src}" bundle create "${bundle}" --all
  git bundle verify "${bundle}"

  mkdir -p "${dest}"
  tar -C "${src}" \
    --exclude='./.git' \
    --exclude='./.venv' --exclude='./venv' \
    --exclude='./__pycache__' --exclude='./.pytest_cache' \
    --exclude='./.mypy_cache' --exclude='./.ruff_cache' \
    --exclude='./node_modules' --exclude='./.idea' \
    --exclude='./dist' --exclude='./build' \
    --exclude='*.pyc' --exclude='*.pyo' --exclude='.DS_Store' \
    -cf - . | tar -C "${dest}" -xf -

  echo "COPIED: ${safe_name}"
done

echo
echo "Migration copy completed. Original repositories were not modified or deleted."
echo "Git history bundles are stored outside the portfolio at: ${HISTORY_DIR}"
echo "Next: review licenses, secrets, file sizes, screenshots, links and run project checks before committing."
