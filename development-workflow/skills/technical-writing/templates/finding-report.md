# Finding Report

## Overview

Render one investigated claim as a report: what the code does, what it should
do, why it is that way, what goes wrong, and what to do about it. This template
is the report's format — the authoritative definition of its shape and of the
fields only an investigation can establish. It is not an instruction to perform
one.

One claim per report.

Load the `quoting` skill and strictly follow it wherever the report shows text
someone else wrote.

## Audience

Default reader, unless the request names another: The developer deciding whether
to act on the claim: they know the codebase but have not traced this claim.

## The template

```markdown
# <title>

## Condition

<what the code actually does, cited `path:line`>

## Criteria

<what it should do, and per what authority — a test or sibling pattern cited by
file path, or an external source cited by the URL actually reached>

## Cause

<why the code is this way, cited by commit SHA>

## Consequence

<entry point → condition → outcome, naming everything affected>

**Blast radius** — <call sites as `path:line`, or the search that established
there are none>

<where — see Location>

> <the claim, quoted>

## Verdict: <verdict>[ · <category> · <severity>]

[<Real Problem only: each scored axis and its level, separated by `·`>]

<one sentence: why>

## Corrective action

- **<letter>** — <direction> — <one-line tradeoff>\
  <Evidence> · <Cost> · <Reversibility> · <Consistency> · <Root cause> ·
  <Regression risk>

**Recommendation: <letter>** (<Low | Medium | High | Very High> confidence) —
<one-sentence justification>
```

### What renders by verdict

- **`Real Problem`** — all of it.
- **`Not a Problem`** — the title and Condition, then the location, the claim,
  and the verdict with its reasoning. Then stop. No category, no severity, no
  axis line, no Criteria, Cause, Consequence or Corrective action.
- **`Needs Input`** — all of it except category, severity and the axis line, and
  Corrective action holds the blocking question alone — no options, no
  recommendation:

  ```markdown
  ## Corrective action

  **Blocked** — is this endpoint meant to be reachable without auth? The fix
  differs entirely either way.
  ```

## Filling the slots

### Title

The claim's subject and what it asserts, in one line, whatever the verdict: a
reader scanning a list of reports sees what each is about.

### Location

Point at the most relevant code — a `path:line` or line range. When the claim
concerns code that does not exist, name what you searched and did not find.

### The claim

Render it as a quote, as the `quoting` skill defines.

### Verdict, category, severity, confidence

- **verdict** — `Real Problem` · `Not a Problem` · `Needs Input`
- **category** — `Correctness` · `Security` · `Performance` · `Maintainability`
  · `Readability` · `Testing` · `Documentation`. Pick the primary one; note a
  second only when the issue genuinely spans two. Extensible — add one if none
  fit.
- **severity** — `Critical` · `Major` · `Minor` · `Trivial` (see Severity)
- **confidence** — `Low` · `Medium` · `High` · `Very High` (see Corrective
  action)

`Real Problem` means the claim holds and a fix would change something
meaningful. `Not a Problem` means it doesn't hold, or a fix would change nothing
— no real consumer, not actually broken, no correctness or security concern.
`Needs Input` is reserved for when you cannot even frame the directions.

### Severity

Score a `Real Problem` on the axes for where its harm falls, not its category.
Levels run worst to best. Each level, here and on the options, is a judgment of
the report's evidence, not a fact the source must state.

- **Harm while the code runs:** Likelihood (Always / Common path / Edge case /
  Unusual state / Theoretical), Impact (Data loss or security / Wrong output /
  Degraded / Cosmetic), Reach (Everyone / Many / Some / Operators only) and
  Detectability (Silent and permanent / Silent but recoverable / Visible /
  Loud). When an attacker triggers the harm, read their access as Likelihood: No
  authentication, remote as Always; Any logged-in user as Common path;
  Privileged or local as Unusual state; Already compromised as Theoretical.
- **Harm to people working in the code:** Contact (Hot / Regular / Occasional /
  Rare) and Cost per contact (Causes bugs / Misleads / Slows / Cosmetic).
- **Both:** score both sets and take the more severe label.

At runtime the matrix gives the label, then Reach Everyone or Operators only and
Detectability Silent and permanent or Loud each move it one step up or down. An
Impact of Data loss or security is never below Major.

| Impact \ Likelihood   | Always   | Common path | Edge case | Unusual state | Theoretical |
| --------------------- | -------- | ----------- | --------- | ------------- | ----------- |
| Data loss or security | Critical | Critical    | Major     | Major         | Major       |
| Wrong output          | Critical | Major       | Major     | Minor         | Minor       |
| Degraded              | Major    | Minor       | Minor     | Minor         | Trivial     |
| Cosmetic              | Minor    | Trivial     | Trivial   | Trivial       | Trivial     |

For harm to people working in the code, this matrix alone gives the label:

| Cost per contact \ Contact | Hot     | Regular | Occasional | Rare    |
| -------------------------- | ------- | ------- | ---------- | ------- |
| Causes bugs                | Major   | Major   | Minor      | Minor   |
| Misleads                   | Major   | Minor   | Minor      | Trivial |
| Slows                      | Minor   | Minor   | Trivial    | Trivial |
| Cosmetic                   | Trivial | Trivial | Trivial    | Trivial |

### Condition, Criteria, Cause, Consequence

One with nothing behind it still renders, so the omission is visible rather than
silent:

```markdown
## Cause

Not applicable — the file is new in this branch, so there is no history to read.
```

### Corrective action

One bullet per direction, lettered in order. Even a single obvious fix is **A**,
so the user can answer by letter.

List Skip last, only when a reasonable reviewer could decline the fix because
its gain may not justify its cost. A fix that would change nothing meaningful
makes the finding `Not a Problem`.

**Option axes.** Score every option except Skip, worst to best:

- Evidence: Assumed / Partial / Cited / Verified — how much of the fix's
  premises is checked
- Cost: Large / Moderate / Small / Trivial
- Reversibility: Permanent / Hard / Easy / Free
- Consistency: Conflicts / Novel / Extends / Matches — fit with existing
  patterns
- Root cause: Symptom / Cause, partial / Cause, complete
- Regression risk: Unmapped / Uncovered / Covered / Contained — callers not all
  found / no test exercises the change / tests exercise it / cannot reach past
  its target

**Confidence** is the lowest of the recommended option's Evidence, Root cause,
Regression risk and Consistency, read as Low / Medium / High / Very High (Root
cause: Low / Medium / Very High). A recommended Skip takes the Evidence behind
the severity.

Pick the recommendation by judgment, weighing cost and reversibility against
severity. Its justification names the axes that decided it.
