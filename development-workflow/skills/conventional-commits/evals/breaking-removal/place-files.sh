#!/usr/bin/env bash
# Builds a git repo in the current directory with history and a staged change.
set -eu
git init -q -b main .
git config user.name "Dev"; git config user.email "dev@example.com"
c(){ git add -A; git commit -q -m "$1"; }
mkdir -p confparse
cat > confparse/__init__.py <<'PY'
import warnings

def parse(text, strict=False):
    out = {}
    for line in text.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
        elif strict and line.strip():
            raise ValueError(line)
    return out

def load(path):
    """Deprecated since 2.0: use parse(open(path).read())."""
    warnings.warn("load() is deprecated", DeprecationWarning)
    return parse(open(path).read())
PY
echo 'version = "2.3.0"' > pyproject.toml
c "feat: add strict mode to parse"
cat > confparse/__init__.py <<'PY'
def parse(text, strict=False):
    out = {}
    for line in text.splitlines():
        if "=" in line:
            k, v = line.split("=", 1)
            out[k.strip()] = v.strip()
        elif strict and line.strip():
            raise ValueError(line)
    return out
PY
git add -A
