#!/usr/bin/env bash
# Same repo and history as perf-with-why, without the change: the agent makes it.
set -eu
bash "$(dirname "$0")/../perf-with-why/place-files.sh"
git reset -q --hard
