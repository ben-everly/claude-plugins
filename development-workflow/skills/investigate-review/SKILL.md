---
name: investigate-review
description:
  Use when every issue in a review must be judged before acting on any.
---

# Investigate Review

Gather a review's issues and investigate every one, so each has a current report
before anything acts on it. Return the numbered issues, each with its report.

**Investigate** an issue means: dispatch a `development-workflow:investigator`
agent with its claim and, as context, the commit to read: the current `HEAD`,
which is the report's baseline.

**Re-investigate** means: investigate again with the original claim, adding to
the context whatever has been learned since (the user's answer, reasoning, or
request; a failed fix).

## 1. Gather

Invoke `gather-review-issues`. If it finds no issues, stop.

## 2. Check the tree

Investigations read a commit, not the working tree. If there are uncommitted
changes, or an untracked file an issue cites, stop and ask the user to commit
them (or stash them if the review didn't cover them).

## 3. Investigate

Investigate every issue in parallel.

**Done when** every issue has a report.

## Keeping reports current

These hold for as long as anything acts on the reports:

- A report replaces an issue's current one only if it was dispatched later.
- Before using a report, check whether commits since its baseline changed what
  its verdict rests on. If so, re-investigate and use the new report.
