---
name: review-followup
description:
  Use when working through review feedback systematically — phrasings like "go
  through the review feedback," "address the PR comments," "let's work through
  the review," "follow up on those review issues." Triggers on systematic
  walkthrough of multiple review items, not single-fix requests.
---

# Review Follow-up

## Overview

Launch every issue's investigation up front, then walk through review feedback
one issue at a time: present the finding report, implement on the user's signal,
confirm satisfaction, then advance. Issues judged `Not a Problem` are held out
of the walk and listed together at the end, where the user can overrule them.
Replies to the review go out together once every issue is done.

## Workflow

### 1. Gather the issues

Invoke the `gather-review-issues` skill to locate the review and produce the
normalized, numbered issue list (it defines the fields each issue carries). If
`gather-review-issues` reports no issues, stop — there is nothing to walk
through.

Track each issue as a task — with the session's task-tracking tool if it has
one, otherwise as a status on the numbered issue list.

### 2. Investigate every issue

First check the working tree (`git status --porcelain`). If it has staged or
unstaged changes, or an untracked file an issue cites, stop and ask the user to
commit them — or stash them if the review didn't cover them: investigations read
a commit, so they can't see uncommitted work.

Then invoke the `investigate-issue` skill on every issue, without waiting for
one report before starting the next. Reports that arrive early are kept until
their issue comes up.

Each time `investigate-issue` is invoked — here or on any re-invocation below —
record the commit SHA (`git rev-parse HEAD`) as that report's **baseline** and
pass that SHA as the brief's `ref`, so the investigation reads that commit and
not a working tree a fix may be editing. Give the brief's `diff` as the reviewed
change written as a range from the SHA it started at to the baseline; leave
`diff` out when it can't be written that way. A new report replaces an issue's
current one only if it was dispatched after it; discard any other.

**Check a report against its baseline before using it** — to present it, hold
it, or act on a re-check: run `git diff <baseline> HEAD` over the files the
report cites; if the diff changes something the verdict rests on, re-invoke
`investigate-issue` and use the new report.

### 3. Walkthrough — one issue at a time

Take the issues in order, looping the following substeps: 1 → 2 → 3 → next
issue. Never start on an issue while an investigation of it is in progress.

#### 1. Check the report

Use this issue's report, waiting for it if it has not arrived, and check it
against its baseline (step 2).

If the report is `Not a Problem`, the issue is **held**: record the hold on its
task (a note such as "held: Not a Problem", or a `held` status on the numbered
list), say so in one line ("Issue k held: Not a Problem, listed at the end") and
move on without presenting it, the way an acknowledgment does (substep 3): any
reopened issue, else the first issue the walk hasn't reached, else step 4. Clear
the hold when the issue is presented again. Otherwise carry the report into the
next substep; don't re-derive or reshape it.

#### 2. Present the current issue

Mark the issue's task `in_progress`, then present `## Issue k of N` — the
issue's `number` and the size of the list — followed by the report from substep
1, rendered as `finding-report` defines it.

When the report closes with a blocking question instead of directions, there is
nothing to pick: wait for the user's answer, then re-invoke `investigate-issue`
with the **original claim plus the user's answer** (not the answer alone, so the
original context isn't lost) and present the report it returns.

**Then stop and wait. Do not give a menu.** The Recommendation is advice, not a
decision. Expect discussion before a fix signal — the user often wants to talk
through the directions before picking one. Treat new fix ideas as options to
weigh, not directives to code.

#### 3. Implement & confirm

When the user signals which option ("A", "go with B", etc.), invoke the
`implement` skill to carry out the chosen fix. A bare "yes" or similar is only a
signal when there's a single fix option; otherwise it's ambiguous — if the
signal isn't clear, don't proceed; ask the user to clarify. A yes that comes
with a question or any hint of doubt is not a signal: lay out the directions and
confirm the specific change before invoking `implement`.

**A decision to change nothing is terminal whether or not the report lettered
it.** A `Not a Problem` renders no Corrective action at all, so there is no
letter to name — when the user accepts that verdict, nothing is implemented and
the issue is done. When the user disputes it, re-invoke `investigate-issue` with
the **original claim plus the user's reasoning** and present the report it
returns (substep 2). Never ask them to pick an option that was never offered.

**Re-check after each commit.** For every other issue whose report cites a file
the commit touches, judge whether the change affects what its verdict rests on;
if so, invoke `investigate-issue` on it again, and check the new report against
its baseline (step 2) when it arrives. For a `completed` issue, put the user's
decision (the option chosen and its commit, or the decision to change nothing)
in the brief's `context`. It has regressed only when the new report shows that
decision no longer holds — the chosen fix is no longer in effect, a verdict the
user accepted has changed to something other than `Not a Problem`, or a
`Real Problem` the user declined to fix is now more severe or no longer offers
Skip. Then mark it `in_progress` again; it is taken once the current issue is
acknowledged. Otherwise it takes the new report and stays `completed`. A held
issue whose new report is no longer `Not a Problem` is reopened the same way:
clear its hold and mark it `in_progress`.

**Then stop and wait.** Any clear positive acknowledgment ("next" / "move on" /
"lgtm" / "good" / 👍) → mark the issue's task `completed`, then take any
reopened issue (back to substep 2), else the first issue the walk hasn't reached
(back to substep 1), else step 4. A change request ("actually, also do X" /
"tweak it to Y") → iterate on the same issue.

### 4. Review the held issues

When only held issues remain, and on every return here, wait for any
investigation in progress. A held issue whose new report is no longer
`Not a Problem`, and any issue a re-check reopened (`in_progress`), goes back
through step 3 from substep 2, then comes back here.

Then list each held issue as its `number`, its claim, and its verdict reasoning
in one line, with an offer to show the full reports.

**Then stop and wait — even when nothing is held.** This is the user's chance to
review the changes and comment before any reply is drafted. If the user asks to
see a held issue's report, show it; the issue stays held. If the user disputes a
held issue or asks to act on it, re-invoke `investigate-issue` with the
**original claim plus the user's reasoning or request**, then present the report
it returns from step 3 substep 2 — it is not held again — and carry on through
substep 3. If the user asks to change a fix, mark that fix's issue `in_progress`
and take it straight to substep 3's change-request path: invoke `implement` with
the requested change, then re-check per substep 3's "Re-check after each
commit". Either way, the issue is the current one until acknowledged, then come
back here. Any clear positive acknowledgment → mark every issue still held
`completed`, each decided not to fix with its verdict reasoning as the reason,
and say "All N issues addressed", where `N` is the size of the numbered issue
list.

### 5. Reply to the review

When every task is `completed`, invoke the `reply-to-review` skill.
