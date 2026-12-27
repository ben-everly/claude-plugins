---
tags: [skill-creator, trigger]
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

the line count in wc.py is off by one when the file doesn't end in a newline
(issue #42). fix it and commit
