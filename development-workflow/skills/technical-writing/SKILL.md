---
name: technical-writing
description:
  Use when writing or revising any document meant to stand on its own for a
  reader.
---

# Technical Writing

Write a brief from the conversation, dispatch the
`development-workflow:technical-writer` agent with it, and return its document
unchanged.

## 1. Settle the type

Use the type the request names. Otherwise pick the first whose test fits:

| Type                | When it applies                                                      |
| ------------------- | -------------------------------------------------------------------- |
| bug report          | Current behavior is wrong, written up for whoever picks up the work. |
| feature request     | A new or changed capability for a user, as an intake ticket.         |
| finding report      | One investigated claim, with its verdict and evidence.               |
| design doc          | An agreed design, written up at design altitude.                     |
| implementation plan | A settled design, cut into commit-by-commit tasks.                   |
| PR body             | The description of a pull request.                                   |

When none fits, use the document type the request implies. Name the type you
picked to the user in one line.

An implementation plan goes through the `implementation-plan` skill, which
checks the design is settled first. Invoke it instead, unless it sent you here.

## 2. Settle the audience

Decide who reads the document and what they already know. When that is unclear
and the answer would change the document, ask the user before dispatching. When
it is only unstated, infer the likeliest reader.

## 3. Write the brief

The agent cannot see the conversation; the brief is all it gets.

| Field      | Required | Content                                                                                                                                         |
| ---------- | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------- |
| `type`     | Yes      | The document type in plain words: "bug report", "PR body", "design doc".                                                                        |
| `audience` | Yes      | Who reads it and what they already know.                                                                                                        |
| `material` | Yes      | What the conversation settled that the agent cannot find: facts, decisions and their stated reasons, what was ruled out, and what it left open. |
| `sources`  | No       | Paths, SHAs, commands, or URLs the agent can read for itself.                                                                                   |
| `existing` | No       | For a revision: the document being revised, as a path, or its full text when it is not on disk.                                                 |
| `format`   | No       | A document structure the user prescribed.                                                                                                       |

Give `sources` as references, not pasted contents. Carry only what the
conversation contained: never add a fact, reason, option, or open question of
your own. The agent finds gaps itself.

## 4. Dispatch

Dispatch `development-workflow:technical-writer` by name with the brief. Its
final message is the document; return it unchanged. Never write the document
yourself. Never choose where it is stored or filed — that is the user's call.
