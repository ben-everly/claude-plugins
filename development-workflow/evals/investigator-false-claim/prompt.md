---
tags: [investigator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash]
---

have the investigator agent check this claim: capture() never checks the amount
against the authorization, so you can capture more than was authorized
