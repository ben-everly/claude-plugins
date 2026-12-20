---
name: technical-writing
description:
  Use when writing or revising any document meant to stand on its own for a
  reader.
---

# Technical Writing

## 1. Settle the type

Use the type the request names. Otherwise pick the first whose test fits:

| Template                           | When it applies                                                      |
| ---------------------------------- | -------------------------------------------------------------------- |
| `templates/bug-report.md`          | Current behavior is wrong, written up for whoever picks up the work. |
| `templates/feature-request.md`     | A new or changed capability for a user, as an intake ticket.         |
| `templates/finding-report.md`      | One investigated claim, with its verdict and evidence.               |
| `templates/design-doc.md`          | An agreed design, written up at design altitude.                     |
| `templates/implementation-plan.md` | A settled design, cut into commit-by-commit tasks.                   |
| `templates/pr-body.md`             | The description of a pull request.                                   |

When none fits, use the document type the request implies. Name the type you
picked to the user in one line of your reply, outside the document.

An implementation plan goes through the `implementation-plan` skill, which
checks the design is settled first. Invoke it instead, unless it sent you here.

## 2. Write

Follow the type's template, if it has one. Write up only what was observed or
decided. Never supply a decision, reason, requirement, or value the conversation
did not give, not even a plausible one.

## 3. Cut

Cut from the draft:

- **Traces of the conversation or of your process**: "as discussed", "the user
  said", "per the reporter", "was considered", "was chosen", "this checkout",
  "last week". State a decision and its reason, not how it was reached.
- **Any sentence whose removal loses nothing.**

Return the document itself, in full. Never choose where it is stored or filed —
that is the user's call.
