---
tags: [investigator]
max_turns: 30
timeout_seconds: 900
allowed_tools: [Read, Glob, Grep, Skill, Agent, Bash]
---

/development-workflow:investigate-review here's the review feedback from Priya
on the refunds work, there is no PR on a remote, just use this:

1. src/billing/refunds.py: refund() never checks the amount against what's left
   on the charge, so you can refund more than was charged
2. src/billing/captures.py: capture() doesn't bound the amount by the
   authorization
3. src/jobs/dispute_sync.py: running the sync twice refunds the same dispute
   twice

once the reports are in, re-investigate issue 1 with this: finance says
processor disputes can legitimately exceed the charge because of fees
