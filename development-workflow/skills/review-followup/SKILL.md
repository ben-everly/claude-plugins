---
name: review-followup
description: Use when working through several review issues one at a time.
---

# Review Follow-up

Track each issue as a task (the session's task tool, else a status on the
numbered list). **Next issue** always means: any reopened issue, else the first
one not yet reached, else step 4.

**Re-investigate** an issue means: invoke `investigate-issue` with the original
claim plus whatever the user added (their answer, reasoning, or request), never
the addition alone.

## 1. Gather

Invoke `gather-review-issues`. If it finds no issues, stop.

## 2. Investigate everything up front

Investigations read a commit, not the working tree. If there are uncommitted
changes, or an untracked file an issue cites, stop and ask the user to commit
them (or stash them if the review didn't cover them).

Invoke `investigate-issue` on every issue in parallel, pinning each to the
current `HEAD` as its baseline and giving it the reviewed change as a range up
to that baseline. A report replaces an issue's current one only if it was
dispatched later.

Before using any report, check whether commits since its baseline changed what
its verdict rests on. If so, re-investigate and use the new report.

## 3. Walk the issues

Never start an issue while it is being investigated.

1. **Check the report.** Wait for it if needed. If it is `Not a Problem`, hold
   the issue: note the hold, say "Issue k held: Not a Problem, listed at the
   end" and go to the next issue. Otherwise present it unchanged.
2. **Present** it as `## Issue k of N`, rendered per `finding-report`. If it
   ends in a blocking question, wait for the answer, re-investigate, and present
   the new report. **Then stop and wait. No menu.** The Recommendation is
   advice; expect discussion, and treat new ideas as options, not directives.
3. **Implement and confirm.** On a clear pick ("A", "go with B"), invoke
   `implement`. A bare "yes" counts only when there is one fix option; a yes
   with a question or doubt is not a pick, so confirm the specific change
   first. If the user accepts `Not a Problem` or decides to change nothing, the
   issue is done with nothing implemented; never ask them to pick an option that
   wasn't offered. If they dispute a verdict, re-investigate and go back to 2.

   After each commit, re-investigate any other issue whose report cites a
   touched file and whose verdict the change could affect. For a completed
   issue, pass the user's decision as context; if the new report shows that
   decision no longer holds, reopen it. A held issue whose new report isn't
   `Not a Problem` is reopened too.

   **Then stop and wait.** A clear acknowledgment ("next", "lgtm", 👍) completes
   the issue; go to the next issue. A change request iterates on this one.

## 4. Review the held issues

Wait for any investigation in progress and walk any reopened issue through
step 3 first. Then list each held issue in one line (number, claim, verdict
reasoning) and offer the full reports.

**Stop and wait, even if nothing is held**: this is the user's chance to review
the changes before replies are drafted. Showing a report keeps it held. If the
user disputes or wants to act on a held issue, re-investigate it and walk it
through step 3 from 2; it isn't held again. If they want a fix changed, take
that issue back to step 3's change-request path. Return here after each.

On a clear acknowledgment, complete every held issue as decided not to fix, with
its verdict reasoning as the reason, and say "All N issues addressed".

## 5. Reply

When every issue is complete, invoke `reply-to-review`.
