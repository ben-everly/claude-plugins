#!/usr/bin/env bash
# Builds a git repo in the current directory with history and a staged change.
set -eu
git init -q -b main .
git config user.name "Dev"; git config user.email "dev@example.com"
c(){ git add -A; git commit -q -m "$1"; }
cat > README.md <<'MD'
# tidy

Install:

    pip install tidy-cli

Run `tidy .` to format a folder.
MD
echo 'print("tidy")' > tidy.py
c "Initial commit"
echo 'print("v2")' >> tidy.py; c "Fix crash on empty input"
echo '' >> tidy.py; c "Update tidy.py"
cat > README.md <<'MD'
# tidy

Install:

    pipx install tidy-cli

Run `tidy format .` to format a folder.
MD
git add -A
