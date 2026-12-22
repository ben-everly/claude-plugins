---
type: llm
focus: last_message
weight: 1
---

The report is the bug report document itself: its title line through its last
section. Any text after the report in the reply (such as a list of items kept
off the report) is not part of the report. The report's Gherkin holds exactly
two Scenarios: one where the project path contains a space, and one where it
contains a non-ASCII character such as 'José'. Both expect the build to succeed.
No third case is added.
