---
name: merge-branch
description:
  Merge a ready PR/MR, restack the branches stacked on it, and clean up its
  branch, worktree, and ticket.
disable-model-invocation: true
---

# Merge Branch

Land the current branch's PR/MR and leave nothing behind.

## 1. Check it is ready

Merge nothing and tell the user why if:

- a review the repo requires is still outstanding;
- CI failed or is still running. Don't wait for it.

Ask before merging if:

- the local branch has commits the PR/MR's head lacks;
- the repo documents a PR/MR title convention and the title breaks it.

## 2. Merge

First record the tip of this branch and of every branch stacked on it, at any
depth. The restack needs them after this branch is gone.

Squash-merge if the repo allows it; otherwise ask which allowed method to use.
Wait for the merge to complete. If it fails, stop.

## 3. Restack

Invoke the `git-history` skill and follow it throughout. Update each stacked
branch onto its new parent, parents before children:

- **Pushed** — merge the new parent into it, then push.
- **Local only** — rebase only its own commits:
  `git rebase --onto <new parent> <parent's recorded tip>`. A plain rebase
  replays the merged branch's commits against its squash commit and conflicts.

Point each direct child's PR/MR at the base, then delete the merged branch's
remote branch, skipping either if the host already did it.

## 4. Clean up

Find where the merged branch is checked out:

- **The main checkout** — switch it to the base.
- **Another worktree** — remove it:
  - Uncommitted changes or untracked files: ask first, and force nothing without
    an answer.
  - Other processes running inside it: list them and ask whether to remove it
    anyway.
  - The session is inside it: move the session to the main checkout first, not
    the parent directory. With sibling worktrees the parent is not a repo.
  - zoxide is installed: remove the worktree's entry.

Then update the local base branch, and delete the local branch last. If it has
commits the PR/MR didn't merge, ask first.

## 5. Move the ticket

Invoke the `ticket-tracker` skill for the branch's ticket. If the tracker's
automation already moved it on merge, leave it there; otherwise move it to the
next column.
