---
name: structure-decisions
description:
  Use before implementing a ticket or change, to agree on its modules, types,
  and signatures.
argument-hint: "[ticket id, URL, or description]"
---

# Structure Decisions

Sketch the change's code shape in the conversation and settle its structural
choices with the user. Write no files.

If no module boundary, public type, or signature would change, say so briefly
and stop.

1. **Baseline** — for existing code, show the current modules, signatures, and
   data flow the change touches or calls.
2. **Draft** — show the modules added or touched, their public types and
   signatures, the data flow between them, and the reason for each boundary.
   Write declarations in the repo's language, without bodies. Mark each item
   new, changed, or removed. Assume your recommended answer to each open choice,
   and mark where it applies.
3. **Ask** — put the open choices to the user one at a time, waiting for each
   answer, the one that changes the shape most first. A choice is open only if
   two competent implementers could structure it differently.
4. **Final** — show the settled sketch. Skip it if no answer changed the draft.

A choice that changes what a user observes is behavior, not structure. Don't
decide or ask it: mark the signatures it affects as open, and list it at the
end. A type that fits only one answer has decided it.
