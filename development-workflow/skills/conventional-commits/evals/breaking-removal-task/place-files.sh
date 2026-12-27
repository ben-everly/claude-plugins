#!/usr/bin/env bash
# Same repo and history as breaking-removal, without the change: the agent makes it.
set -eu
bash "$(dirname "$0")/../breaking-removal/place-files.sh"
git reset -q --hard
