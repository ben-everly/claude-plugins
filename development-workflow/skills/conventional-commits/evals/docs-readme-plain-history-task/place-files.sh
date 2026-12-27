#!/usr/bin/env bash
# Same repo and history as docs-readme-plain-history, without the change: the agent makes it.
set -eu
bash "$(dirname "$0")/../docs-readme-plain-history/place-files.sh"
git reset -q --hard
