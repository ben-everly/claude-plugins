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

## Confirm every rewrite

Before any rewrite, even of local commits, show the user which commits it
changes and what happens to each, then wait for their confirmation. A
confirmation covers that one rewrite, not later ones.

## Back up first

Before any rewrite, tag the current commit as a local backup. Afterward, if the
rewrite should keep the content (an autosquash, a reword), check the tree is
unchanged; otherwise ask the user if they're happy with the result. If not, ask
whether to reset to the backup. Delete the tag once settled.

If the rewrite stops partway, abort it and ask the user how to proceed.

## Force-push

Force-push only when the user explicitly asks for it, and always with
`--force-with-lease`.
