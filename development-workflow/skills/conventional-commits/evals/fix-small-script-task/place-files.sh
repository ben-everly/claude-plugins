#!/usr/bin/env bash
# Same repo and history as fix-small-script, without the change: the agent makes it.
set -eu
bash "$(dirname "$0")/../fix-small-script/place-files.sh"
git reset -q --hard
