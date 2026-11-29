#!/usr/bin/env bash
# Builds a git history where a secret is committed, then "removed".
# Working tree is clean afterwards, but the secret stays in history.
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d .git ] && { echo "already initialised (make clean to reset)"; exit 0; }

git init -q -b main
git config user.name  "Lab User"
git config user.email "lab@example.com"

git add app.py requirements.txt .env README.md Makefile scripts
git commit -q -m "initial vulnerable app"

# token is split so this script itself does not match the secret scanners
TOKEN="ghp_""a1B2c3D4e5F6g7H8i9J0kLmNoPqRsTuVwXyZ"
printf 'GITHUB_TOKEN = "%s"\n' "$TOKEN" > legacy_settings.py
git add legacy_settings.py
git commit -q -m "add legacy settings"

git rm -q legacy_settings.py
git commit -q -m "remove leaked token (oops, still in history)"

echo "done:"; git log --oneline
