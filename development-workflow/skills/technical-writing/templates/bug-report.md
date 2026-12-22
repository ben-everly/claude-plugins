# Bug Report

QA follows the steps to see the failure; the fixer turns Expected into
regression tests.

Follow the `quoting` skill for any text someone else wrote.

````markdown
# <title>

## Reproduction

1. <step>

**Actual** — <what happens, the error quoted, how reliably it fires>

## Expected

```gherkin
Scenario: <name>
  Given <context>
  When <action>
  Then <outcome>
```

## Evidence

## Environment

## Impact
````

Reply with the report as markdown, not in a code block.

- **Title** — the symptom and the conditions it needs (e.g. the OS), not a
  cause.
- **Reproduction, Actual** — only what a tester does and sees, stated as fact,
  never about the material or who said it. No code locations; no date the
  material doesn't give.
- **Always present** — steps, reliability, Expected. One the material lacks says
  "not yet known"; never invent it. Omit any other missing detail silently.
- **Expected** — one scenario per case the material gives an expected behavior
  for, no more: each becomes a test. The reported case is one scenario,
  mirroring the reproduction with a terse Given/When. Environment needed to
  reproduce goes in its Given, even if the steps say it.
- **Actual** quotes the error; a longer trace goes in Evidence.
- **Evidence, Environment, Impact** — only when the material has them. Impact is
  who is affected or a workaround, never Actual restated.

## After the report

Below a `---` rule, list what the material holds beyond the report, each with
where it belongs (e.g. a ticket comment): diagnosis (code, mechanism, suspected
cause); a proposed fix, as an option, never endorsed; follow-ups for after the
fix; open questions and who can answer them. Add nothing of your own. Nothing to
list: no rule.
