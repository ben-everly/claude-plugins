---
name: start-branch
description:
  Start a branch for a ticket, an error, or a description, with its ticket
  started and a worktree ready.
disable-model-invocation: true
---

# Start Branch

Get a piece of work ready to start: its ticket, its branch, and a place to work
on it. The skill ends there. Leave the code untouched; the work itself is the
user's next request.

## 1. Settle the ticket

- **A ticket id or link** — use that ticket.
- **Text, an error, or the conversation** — invoke the `ticket-tracker` skill to
  find or file it.
- **Too thin to name a branch** — ask for more.

## 2. Settle everything else to ask

Ask these before changing anything:

- **Existing branch** — fetch, then look for a branch for the ticket, locally
  and on the remote. If one exists and it is unclear whether it was for
  different work, ask whether to use it or start another.
- **Worktree location** — use the location the user's or project's
  instructions name, without asking. Ask only when they name none. Skip for
  branch only.

## 3. Create the branch

Fetch, then create the branch from the remote's base with `--no-track`, so it
has no upstream until it is pushed:

- **Default** — in a new worktree at the location from step 2.
- **Branch only** — checked out in the current worktree.

Using an existing branch from step 2: check it out there instead.

## 4. Start the ticket

Invoke the `ticket-tracker` skill to move the ticket to the tracker's started
column, unless it is already there.

## 5. Set up the worktree

Skip for branch only.

- Copy the local files the repo's setup gives a new worktree (for example
  `.worktreeinclude`).
- zoxide installed: add the worktree's path.

## 6. Report

The ticket and its column, the branch, and for a worktree its path and a
ready-to-paste `cd <path> && claude`.
