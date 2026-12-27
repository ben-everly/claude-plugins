#!/usr/bin/env bash
# Same repo and history as feat-monorepo-scope, without the change: the agent makes it.
set -eu
bash "$(dirname "$0")/../feat-monorepo-scope/place-files.sh"
git reset -q --hard
