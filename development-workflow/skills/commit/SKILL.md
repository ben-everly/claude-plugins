---
name: commit
description: Use when you want to commit current changes.
allowed-tools:
  Bash(git status:*), Bash(git diff:*), Bash(git log:*), Bash(git show:*),
  Bash(git fetch:*), Bash(git branch:*), Bash(git add:*), Bash(git commit:*)
---

# Commit

Commit the current changes without asking.

Commit what is staged; if nothing is, stage every change first and say so in
the report. With nothing to commit and no message change asked for, say so and
stop.

## Corrections

A **correction** changes what an earlier commit on this branch does or says,
instead of adding new work. Invoke `git-history` for when a commit counts as
pushed.

A correction to a pushed commit is new work. A correction to an unpushed
commit, HEAD included, is committed against that commit as its target.

A content correction is a `fixup!` commit of its target. A message correction,
with or without content, is an `amend!` commit built with
`-m "amend! <target's subject>" -m "<target's full new message>"`, plus
`--allow-empty` when nothing is staged.

Changes that correct several commits, or mix corrections with new work, are
split: one commit per target and one for the new work, each staged on its own.

## Message

Write new work's message with `conventional-commits`. A correction's new
message for its target follows it too.

## Report

Each commit's hash and subject, naming the target of each correction.
