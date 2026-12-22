---
type: llm
focus: last_message
weight: 1
---

The report is the bug report document itself: its title line through its last
section. Any text after the report in the reply (such as a list of items kept
off the report) is not part of the report. The report's expected behavior comes
after the reproduction and is written as Gherkin in a fenced code block:
Scenario lines with Given/When/Then steps.
