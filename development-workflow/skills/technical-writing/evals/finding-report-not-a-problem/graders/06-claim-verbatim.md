---
type: llm
weight: 1
---

Judge only the finding report itself. Text addressed to the user around it (such
as "I used the finding-report template" or "I left out two other points"), often
set off by a horizontal rule, is not part of the report: ignore it. The claim is
a blockquote of the scanner's words verbatim: "findUser builds its SQL from the
id route param, so it's open to SQL injection."; an attribution line after the
quoted words is fine
