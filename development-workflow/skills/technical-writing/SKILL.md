---
name: technical-writing
description:
  Use when writing or revising any formal technical document, one meant to stand
  on its own for a reader.
---

# Technical Writing

Write a brief from the conversation, dispatch the
`development-workflow:technical-writer` agent with it, and return its document
unchanged.

## 1. Settle the audience

Decide who reads the document and what they already know. When that is unclear
and the answer would change the document, ask the user before dispatching. When
it is only unstated, infer the likeliest reader.

## 2. Write the brief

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

## 3. Dispatch

Dispatch `development-workflow:technical-writer` by name with the brief. Its
final message is the document; return it unchanged. Never write the document
yourself. Never choose where it is stored or filed — that is the user's call.
