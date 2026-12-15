---
name: implementation-plan
description:
  Use when the user requests a commit-by-commit implementation plan a fresh
  context can execute without losing intent.
---

# Implementation Plan

## 1. Check the design is settled

List the choices a competent implementer could reasonably make differently than
intended: validation before or after a write, what an error returns, where new
state lives. Confirm the conversation settled each one.

If any is still open, name each — what is undecided and why it blocks the plan —
and stop. A plan written around an unmade decision hands that decision to the
implementer without saying so.

Do not judge whether the design is too big; that is not this skill's concern.

## 2. Write the plan

Invoke the `technical-writing` skill to write an implementation plan.
