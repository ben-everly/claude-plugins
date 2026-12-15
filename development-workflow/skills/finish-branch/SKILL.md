---
name: finish-branch
description:
  Push a finished branch, open or update its PR/MR, and transition its ticket.
disable-model-invocation: true
---

# Finish Branch

Turn a finished local branch into an open PR/MR, with its ticket transitioned.

## 1. Resolve the merge target

Determine the branch the PR/MR will target. This is the skill's one hard
precondition — proceed only when the target can be named confidently:

- If the repo documents a branching convention that dictates the target (e.g. in
  `CONTRIBUTING`/ `README`, or an established release/hotfix pattern) → follow
  it.
- Otherwise → target the repo's default branch, as reported by the remote (not
  an assumption).
- If the current branch _is_ the default branch, or the target is otherwise
  unclear → stop and ask the user.

If no target can be resolved, do nothing and notify the user.

## 2. Push and open the PR/MR

- If the working tree is dirty, ask whether to commit first.
- Push the branch with the `push` skill. If the push does not complete, stop.
- Check for an existing PR/MR for the branch.
- Invoke `technical-writing` for a PR body and update the PR/MR if one exists,
  otherwise open a **ready (non-draft)** one against the target from step 1.
- Print the URL of the PR/MR.
- Invoke the `ticket-tracker` skill to transition the related ticket.
