---
tags: [skill-creator, trigger]
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

dedupe in importer.py takes ~40s on our 200k row import. make it fast and commit
