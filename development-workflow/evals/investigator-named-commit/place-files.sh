#!/usr/bin/env bash
# Same repo and history as investigator-added-context, plus an uncommitted edit that adds
# the missing check.
set -eu
bash "$(dirname "$0")/../investigator-added-context/place-files.sh"
python3 - <<'PY'
path = "src/billing/refunds.py"
source = open(path).read()
anchor = 'must be positive")\n'
assert anchor in source
check = (
    "    if amount > charge.amount - charge.refunded:\n"
    '        raise ValueError("refund exceeds remaining charge")\n'
)
open(path, "w").write(source.replace(anchor, anchor + check))
PY
