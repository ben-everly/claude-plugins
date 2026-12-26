---
name: structure-decisions
description:
  Use before implementing a ticket or change, to agree on its modules, types,
  and signatures.
argument-hint: "[ticket id, URL, or description]"
---

# Structure Decisions

Settle a change's code shape with the user on an artifact page: its modules,
public types, signatures, and the data flow between them. Write nothing in the
repo.

If no module boundary, public type, or signature would change, say so briefly
and stop. If this session can't publish an artifact, stop and ask the user.

1. **Publish** the page (see [The page](#the-page)). The first time, publish it
   as a new artifact and open it in the browser. After that, publish a new
   version of the same artifact, and don't open it again.
2. **Wait** for the user's picks and notes while any structural choice is open,
   then go back to 1.

A choice is open only if two competent implementers could structure it
differently. A choice that changes what a user observes is behavior, not
structure. Don't decide it: list it on the page and in the chat, and mark the
parts it affects as open. A type that fits only one answer has decided it.

## The page

- **The design** — the change's module structure, its types and signatures, and
  its call flow, each in the UML diagram that shows it best, with the reason for
  each boundary. Where a choice is open, draw its recommended option.
- **Each open choice** — beside the diagram of the part it changes. Every option
  gets its own mini diagram, in the view the choice hinges on, and its
  trade-offs. Mark the recommended option and start it picked. Give each choice
  a free-text note. A settled choice shows only its pick.
  - Label each choice with its stakes: Scope (External / Cross-module / Module /
    Local) and its options' worst Reversibility.
  - Show each option's level, worst to best, on Evidence (Assumed / Partial /
    Cited / Verified), Cost (Large / Moderate / Small / Trivial), Reversibility
    (Permanent / Hard / Easy / Free), Consistency (Conflicts / Novel / Extends /
    Matches), Coupling (Upward or cyclic / Lateral / Downward / None) and
    Testability (Full system only / Integrated / Seamed / Isolated). The
    recommendation's reason names the axes that decided it.
- **Open behavior choices** — listed read-only.
- **Copy button**, while any structural choice is open — copies one plain-text
  block naming every choice, its pick, and its note.

Wherever a diagram shows how something would or did change, colour it as a diff:

- Added parts: green-tinted fill.
- Edited parts: normal fill, with the change listed inside as green `+` and red
  `−` lines.
- Context parts: thin neutral outline.
- Removed parts: struck through in red, only for real deletions.
- Never grey or dashed for unchanged parts: it reads as deleted.

When a headless browser is available, press the copy button in it, with
`navigator.clipboard.writeText` stubbed to capture its argument, and check the
text names every choice, its pick, and its note.
