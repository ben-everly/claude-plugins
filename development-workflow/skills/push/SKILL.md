---
name: push
description: Use when the user asks to push a branch to its remote.
---

# Push

Invoke the `git-history` skill first and strictly follow all of its rules
throughout.

1. Fetch. If the remote branch has commits the local branch lacks, stop and ask
   the user.
2. Autosquash any unpushed `fixup!`, `amend!`, or `squash!` commits into their
   targets.
3. Push, setting the upstream.
