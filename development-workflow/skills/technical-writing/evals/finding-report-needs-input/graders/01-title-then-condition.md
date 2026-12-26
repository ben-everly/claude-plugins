---
type: llm
weight: 1
---

Judge only the finding report itself. Text addressed to the user around it (such
as "I used the finding-report template" or "I left out two other points"), often
set off by a horizontal rule, is not part of the report: ignore it. Anything
before the report's title, such as a line naming the document type or its
verdict, is not part of the report either. The report opens with its title as a
markdown heading, followed directly by its Condition section: no location,
quoted claim, or verdict comes between them.
