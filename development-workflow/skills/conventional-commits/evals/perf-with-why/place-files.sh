#!/usr/bin/env bash
# Builds a git repo in the current directory with history and a staged change.
set -eu
git init -q -b main .
git config user.name "Dev"; git config user.email "dev@example.com"
c(){ git add -A; git commit -q -m "$1"; }
cat > importer.py <<'PY'
def dedupe(rows):
    seen = []
    out = []
    for r in rows:
        key = (r["email"].lower(), r["account_id"])
        if key not in seen:
            seen.append(key)
            out.append(r)
    return out
PY
c "Add importer"
echo '# TODO: batch inserts' >> importer.py; c "Add TODO"
cat > importer.py <<'PY'
def dedupe(rows):
    seen = set()
    out = []
    for r in rows:
        key = (r["email"].lower(), r["account_id"])
        if key not in seen:
            seen.add(key)
            out.append(r)
    return out
# TODO: batch inserts
PY
git add -A
