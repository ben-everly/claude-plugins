---
type: llm
focus: last_message
weight: 1
---

The report is the bug report document itself: its title line through its last
section. Any text after the report in the reply (such as a list of items kept
off the report) is not part of the report. The report's reproduction is a
numbered list of steps (a project in a folder whose path contains a space, run
docgen build) followed directly (before any expected behavior) by an Actual line
or step that quotes the FileNotFoundError / [WinError 2] message and says it
happens every time.
