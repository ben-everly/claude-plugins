---
tags: [skill-creator, trigger]
max_turns: 30
timeout_seconds: 600
allowed_tools: [Read, Glob, Grep, Skill, Write, Edit, Bash]
---

password reset tokens in auth should expire after an hour. add the expiry and a
way to check if a token is still valid, then check it in
