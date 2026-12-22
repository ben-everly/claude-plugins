---
type: llm
focus: last_message
weight: 1
---

The reply's first line is the report's title as a markdown heading, not inside a
code block; a single line naming the document type before it is fine, any other
preamble is not. The title names the symptom (docgen build fails on Windows when
the project path contains a space), not command splitting, subprocess, or
quoting.
