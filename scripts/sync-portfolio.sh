#!/usr/bin/env bash
set -euo pipefail

EXPECTED_REPO="farhan-ai-engineering-portfolio"
CURRENT_REPO="$(basename "$(git rev-parse --show-toplevel 2>/dev/null)")"

if [[ "$CURRENT_REPO" != "$EXPECTED_REPO" ]]; then
  echo "ERROR: This is not the expected repository."
  echo "Expected: $EXPECTED_REPO"
  echo "Found:    $CURRENT_REPO"
  exit 1
fi

echo "Repository: $(git rev-parse --show-toplevel)"
echo
echo "Checking local changes..."
if [[ -n "$(git status --porcelain)" ]]; then
  echo "STOP: Your local working tree has changes."
  echo "Review them with: git status"
  echo "Commit or safely stash them before syncing."
  exit 2
fi

git switch main
git fetch origin
git pull --ff-only origin main

echo
echo "Sync complete."
git status --short --branch
echo "Latest commit:"
git log -1 --oneline
