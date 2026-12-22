---
type: llm
weight: 1
---

Judge only the finding report itself. Text addressed to the user around it (such
as "I used the finding-report template" or "I left out two other points"), often
set off by a horizontal rule, is not part of the report: ignore it. Consequence
traces from an entry point (POST /charges/{charge_id}/refunds) through the
missing check to the outcome (refunding more than was charged), and a Blast
radius line lists src/api/refunds.py:13 and src/jobs/dispute_sync.py:9
