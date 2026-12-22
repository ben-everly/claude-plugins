---
type: llm
focus: last_message
weight: 1
---

The report is the bug report document itself: its title line through its last
section. Any text after the report in the reply (such as a list of items kept
off the report) is not part of the report. The report's Gherkin holds exactly
one Scenario, and it mirrors the reproduction: its Then expects the Müller GmbH
row in the CSV (or 3 rows written). No other cases (other characters, other
fields, an error being raised) are added.
