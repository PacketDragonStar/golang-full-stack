#!/usr/bin/env bash
set -euo pipefail

echo "Building docs..."
if ! pnpm run docs:build; then
  echo "ERROR: docs:build failed, aborting." >&2
  exit 1
fi

echo "Staging changes..."
git add -A

if git diff --cached --quiet; then
  echo "No changes to commit."
  exit 0
fi

echo "Committing..."
if ! git commit -m "add"; then
  echo "ERROR: git commit failed." >&2
  exit 1
fi

echo "Pushing..."
if ! git push; then
  echo "ERROR: git push failed." >&2
  exit 1
fi

echo "Done."