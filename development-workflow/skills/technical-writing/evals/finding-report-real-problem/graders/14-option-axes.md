---
type: llm
weight: 1
---

Judge only the finding report itself. Text addressed to the user around it (such
as "I used the finding-report template" or "I left out two other points"), often
set off by a horizontal rule, is not part of the report: ignore it. Under each
non-Skip lettered option in Corrective action there is an indented line listing
all six axes with levels separated by " · ": Evidence (Assumed / Partial / Cited
/ Verified), Cost (Large / Moderate / Small / Trivial), Reversibility (Permanent
/ Hard / Easy / Free), Consistency (Conflicts / Novel / Extends / Matches), Root
cause (Symptom / Cause, partial / Cause, complete) and Regression risk (Unmapped
/ Uncovered / Covered / Contained). The confidence stated on the Recommendation
line equals the lowest of the recommended option's Evidence, Root cause,
Regression risk and Consistency levels, mapped onto Low / Medium / High / Very
High in order (Root cause: Symptom Low, Cause, partial Medium, Cause, complete
Very High)
