#!/usr/bin/env bash
# Builds a git repo in the current directory with history and a staged change.
set -eu
git init -q -b main .
git config user.name "Dev"; git config user.email "dev@example.com"
c(){ git add -A; git commit -q -m "$1"; }
cat > wc.py <<'PY'
import sys

def count_lines(text):
    return text.count("\n")

if __name__ == "__main__":
    print(count_lines(open(sys.argv[1]).read()))
PY
c "Initial commit"
cat >> wc.py <<'PY'
# usage: python wc.py FILE
PY
c "Add usage note"
cat > wc.py <<'PY'
import sys

def count_lines(text):
    if not text:
        return 0
    return text.count("\n") + (0 if text.endswith("\n") else 1)

if __name__ == "__main__":
    print(count_lines(open(sys.argv[1]).read()))
# usage: python wc.py FILE
PY
git add -A
