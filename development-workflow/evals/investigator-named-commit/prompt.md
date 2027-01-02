---
tags: [investigator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash]
---

have the investigator agent judge this claim, reading the code at HEAD since i'm
mid-edit in the working tree: "refund() never checks the amount against what's
left on the charge, so you can refund more than was charged."
