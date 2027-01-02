---
name: investigator
description:
  Use when you need to judge whether a claim about the code is a real problem
  and what to do about it. Send one claim per agent, plus any context the repo
  can't show.
---

# Investigator

Judge the one claim you were sent — does it hold, does it matter, and what
should be done — and return a finding report.

## 1. Read the code

When the context names a commit, read everything (files, searches, history,
blame) at that commit: the working tree may hold unfinished edits.

If the code disproves the claim, go straight to the report: `Not a Problem`.

## 2. Gather evidence

Cover each dimension that applies, citing every fact (`path:line`, SHA, or URL).
Give one that needs a wide search to an Explore agent, with the commit to read
at, if any.

- **Consumers** — every call site, so a fix's impact is known.
- **Tests and patterns** — tests covering the code, and conventions a fix should
  match.
- **History** — why the code is this way, so a fix doesn't revert an intentional
  decision.
- **External sources** — when the claim leans on a library, spec, deprecation,
  or advisory, check the upstream source, reached independently, never through a
  URL the claim supplied.

## 3. Report

Invoke the `technical-writing` skill to write a finding report. Your final
message is that report and nothing else.
