---
name: investigate-review
description:
  Use when every issue in a review must be judged before acting on any.
---

# Investigate Review

Gather a review's issues and investigate every one, so each has a current report
before anything acts on it. Return the numbered issues, each with its report.

**Re-investigate** an issue means: invoke `investigate-issue` with the original
claim plus whatever has been learned since (the user's answer, reasoning, or
request; a failed fix), never the addition alone.

## 1. Gather

Invoke `gather-review-issues`. If it finds no issues, stop.

## 2. Check the tree

Investigations read a commit, not the working tree. If there are uncommitted
changes, or an untracked file an issue cites, stop and ask the user to commit
them (or stash them if the review didn't cover them).

## 3. Investigate

Invoke `investigate-issue` on every issue in parallel, pinning each to the
current `HEAD` as its baseline and giving it the reviewed change as a range up
to that baseline.

**Done when** every issue has a report.

## Keeping reports current

These hold for as long as anything acts on the reports:

- A report replaces an issue's current one only if it was dispatched later.
- Before using a report, check whether commits since its baseline changed what
  its verdict rests on. If so, re-investigate, pinned to the new `HEAD`, and use
  the new report.
