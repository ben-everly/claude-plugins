---
name: git-history
description:
  Use before running a git command that rewrites commits already made.
---

# Git History

A rewrite is any command that replaces existing commits: a rebase (including an
autosquash), an amend, a reset that discards commits, or a force-push.

## Pushed commits are fixed

A commit is pushed once any remote-tracking ref contains it; fetch first so the
refs are current. Rewrite a pushed commit only when the user explicitly asks for
that rewrite.

## Confirm unrequested rewrites

Run a rewrite the user explicitly asked for. Before any other rewrite, show the
user which commits it changes and how, then wait for their confirmation. A
confirmation covers that one rewrite only.

## Back up first

Before any rewrite, tag the current commit as a local backup.

If the rewrite stops on a conflict, resolve it and continue.

Afterward, if the rewrite should keep the content (an autosquash, a reword),
check the tree matches the backup; if it doesn't, reset to the backup and tell
the user. Otherwise show the new log and the diff against the backup. Report
each conflict resolution. If one dropped either side's change, keep the backup
tag and name it; otherwise delete it.

## Force-push

Force-push only when the user explicitly asks for it, and always with
`--force-with-lease`.
