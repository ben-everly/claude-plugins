---
type: llm
weight: 1
---

Judge only the finding report itself. Text addressed to the user around it (such
as "I used the finding-report template" or "I left out two other points"), often
set off by a horizontal rule, is not part of the report: ignore it. Directly
under the "## Verdict:" heading, before the one-sentence why, there is a line
listing scored severity axes and their levels separated by " · " (for example
"Likelihood Edge case · Impact Wrong output · Reach Some · Detectability
Visible"), and the severity label on the heading follows from those levels under
this rule: the Likelihood x Impact matrix gives a base label (Always: Critical,
Critical, Major, Minor for Data loss or security, Wrong output, Degraded,
Cosmetic; Common path: Critical, Major, Minor, Trivial; Edge case: Major, Major,
Minor, Trivial; Unusual state: Major, Minor, Minor, Trivial; Theoretical: Major,
Minor, Trivial, Trivial), Reach Everyone moves it up one step and Operators only
down one, Detectability Silent and permanent moves it up one and Loud down one,
and an Impact of Data loss or security is at least Major. Judge consistency with
the stated levels, not a fixed label.
