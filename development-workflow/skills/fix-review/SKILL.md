---
name: fix-review
description:
  Use when a review's confidently fixable issues should be fixed without walking
  through each one.
---

# Fix Review

Fix and commit every review issue that has a confident fix, then show everything
in one report. The user is away: once investigation starts, never stop to ask
before the report, and never push or post.

## 1. Investigate

Invoke `investigate-review`. Every decision below reads an issue's report; never
judge an issue yourself, however small it looks.

## 2. Sort the issues

Each issue lands in exactly one bucket, by its current report:

- **Fixable** — `Real Problem`, a High or Very High confidence recommendation,
  and the recommended option changes code.
- **Not a problem** — `Not a Problem`.
- **Needs you** — everything else.

Group fixable issues whose recommended options are the same change; a group is
fixed once. Fix groups in order of their highest severity, ties by lowest issue
number.

## 3. Fix one group at a time

Invoke `implement` with the group's recommended option. Wherever `implement`
would ask the user, the fix has failed instead.

- **Committed** — the group is fixed. Re-investigate every unfixed issue the
  commit could affect; the files its report cites are a hint, not the rule.
  Re-sort each by its new report before starting the next group; one whose new
  report says the commit resolved it is fixed by that commit.
- **Failed** — stash any partial work, named after the group's issues, so the
  tree is clean. Re-investigate each issue with the failure as context. An issue
  whose new report is fixable with a different option gets one more attempt;
  every other one goes to needs you with both reports.

**Done when** no fixable group remains.

## 4. Report

One report, sections in this order, each issue under its number and claim with a
short summary:

1. **Fixed** — the commit SHA and what changed.
2. **Needs you** — why it wasn't fixed (verdict, low confidence, no code change,
   or the failure and its stash) and the recommendation.
3. **Not a problem** — the verdict reasoning.

Show a full finding report only when the user asks for it.

End by saying nothing was pushed and no replies were drafted.
