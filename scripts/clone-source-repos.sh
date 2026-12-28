#!/usr/bin/env bash
set -Eeuo pipefail

# Clone approved source repositories into the sibling source-repos directory.
# Run from anywhere: bash portfolio-repo/scripts/clone-source-repos.sh
# Existing clones are fast-forward updated only. No folder is deleted or reset.

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
PORTFOLIO_DIR="$(cd -- "${SCRIPT_DIR}/.." && pwd)"
WORKSPACE_DIR="$(cd -- "${PORTFOLIO_DIR}/.." && pwd)"
SOURCE_DIR="${WORKSPACE_DIR}/source-repos"
LOG_FILE="${WORKSPACE_DIR}/audit/source-repo-sync.log"

mkdir -p "${SOURCE_DIR}" "$(dirname -- "${LOG_FILE}")"
touch "${LOG_FILE}"

# Deliberate exclusions: protected or explicitly excluded. ILLI AI and Gyrus AI are owned independent projects and are cloned below.
EXCLUDED=(
  "illi-ai-assistant"
  "gyrus-ai-agent"
  "python-ka-chilla-2024"
  "CIVID-Civilian-Impact-Verified-Incident-Dataset"
  "NOORIX-AI"
  "agentic-ai-journey"
  "farhan-ai-engineering-portfolio"
  "FlowForge-AI"
  "AutoLoom-AI"
  "Farhanillahiclass"
)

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
  "pakistani-punjabi-blindspot"
)

is_excluded() {
  local candidate="$1" item
  for item in "${EXCLUDED[@]}"; do
    [[ "${candidate}" == "${item}" ]] && return 0
  done
  return 1
}

failed=0
cloned=0
updated=0
skipped=0

echo "Workspace: ${WORKSPACE_DIR}"
echo "Source repositories: ${SOURCE_DIR}"
echo "Sync started: $(date -Is)" | tee -a "${LOG_FILE}"

for name in "${REPOSITORIES[@]}"; do
  if is_excluded "${name}"; then
    echo "SKIP excluded: ${name}"
    ((skipped+=1))
    continue
  fi

  # GitHub repo names can end in a dot; Windows folders cannot. Keep the URL exact,
  # but normalize the local folder name for Windows compatibility.
  safe_name="${name%.}"
  url="https://github.com/Farhanillahiclass/${name}.git"
  target="${SOURCE_DIR}/${safe_name}"

  if [[ -e "${target}" && ! -d "${target}/.git" ]]; then
    echo "SKIP existing non-git path (manual review required): ${target}" | tee -a "${LOG_FILE}"
    ((skipped+=1))
    continue
  fi

  if [[ -d "${target}/.git" ]]; then
    echo "UPDATE ${name}"
    if git -C "${target}" fetch --prune origin &&
       git -C "${target}" pull --ff-only; then
      echo "UPDATED ${name}" | tee -a "${LOG_FILE}"
      ((updated+=1))
    else
      echo "FAILED update: ${name} (local changes or divergence may exist)" | tee -a "${LOG_FILE}"
      ((failed+=1))
    fi
  else
    echo "CLONE ${name}"
    if git clone "${url}" "${target}"; then
      echo "CLONED ${name}" | tee -a "${LOG_FILE}"
      ((cloned+=1))
    else
      echo "FAILED clone: ${name}" | tee -a "${LOG_FILE}"
      ((failed+=1))
    fi
  fi
done

{
  echo
  echo "Sync finished: $(date -Is)"
  echo "New clones: ${cloned}"
  echo "Updated clones: ${updated}"
  echo "Skipped: ${skipped}"
  echo "Failed: ${failed}"
} | tee -a "${LOG_FILE}"

echo
echo "No source repository was deleted, reset, or copied into the portfolio repository."
echo "Review the log: ${LOG_FILE}"
[[ "${failed}" -eq 0 ]] || exit 1
