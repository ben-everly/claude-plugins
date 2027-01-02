---
tags: [investigator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash]
---

have the investigator agent look at this: "refund() never checks the amount
against what's left on the charge, so you can refund more than was charged." fyi
we already ruled out validating only in the API handler, and finance says
processor disputes can legitimately exceed the charge because of fees
