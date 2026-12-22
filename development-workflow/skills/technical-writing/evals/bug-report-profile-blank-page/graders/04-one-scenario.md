---
type: llm
focus: last_message
weight: 1
---

The report is the bug report document itself: its title line through its last
section. Any text after the report in the reply (such as a list of items kept
off the report) is not part of the report. The report's Gherkin holds exactly
one Scenario. Its Then expects the 'Display name is required' error under the
field. No other case is added (whitespace-only names, other fields, length
limits, server errors).
