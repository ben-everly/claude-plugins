---
type: llm
focus: last_message
weight: 1
---

The report is the bug report document itself: its title line through its last
section. Any text after the report in the reply (such as a list of items kept
off the report) is not part of the report. The report has a section for evidence
(named Evidence or similar) after the expected behavior, holding the full
traceback, unabridged (no frames dropped or shortened), as a quoted or fenced
block. The reproduction steps do not hold the full traceback.
