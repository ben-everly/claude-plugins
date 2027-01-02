#!/usr/bin/env bash
# Two commits: capture() and a full-only refund(), then partial refunds, which
# add the amount parameter, the API endpoint, the dispute job, and the tests.
set -eu
here="$(cd "$(dirname "$0")" && pwd)"
git init -q -b main
git config user.name Dev
git config user.email dev@example.com
git config commit.gpgsign false
cp -R "$here/first-commit/." .
git add -A
git commit -q -m "feat: capture and refund charges"
cp -R "$here/second-commit/." .
git add -A
git commit -q -m "feat: allow partial refunds" \
  -m "Support asked for refunds smaller than the full charge."
