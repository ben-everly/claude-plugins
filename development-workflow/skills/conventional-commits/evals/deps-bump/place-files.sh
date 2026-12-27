#!/usr/bin/env bash
# Builds a git repo in the current directory with history and a staged change.
set -eu
git init -q -b main .
git config user.name "Dev"; git config user.email "dev@example.com"
c(){ git add -A; git commit -q -m "$1"; }
printf 'requests==2.31.0\nclick==8.1.7\n' > requirements.txt
echo 'import requests' > fetch.py
c "feat: add fetch command"
echo 'import click' >> fetch.py; c "fix: handle timeouts in fetch"
printf 'requests==2.32.3\nclick==8.1.7\n' > requirements.txt
git add -A
