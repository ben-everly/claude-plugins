#!/usr/bin/env bash
# Same repo and history as deps-bump, without the change: the agent makes it.
set -eu
bash "$(dirname "$0")/../deps-bump/place-files.sh"
git reset -q --hard
