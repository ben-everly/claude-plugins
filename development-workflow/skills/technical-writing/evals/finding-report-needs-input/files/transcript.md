**User:** review comment from Sam on my branch: "the new /internal/metrics
endpoint skips require_auth." is that a problem?

**Assistant:** _(Reads `src/app/metrics.py`, `src/app/admin.py`,
`src/app/stats.py`, `src/app/__init__.py`; checks history.)_

It does skip it. `metrics()` (`src/app/metrics.py:8-10`) has no `@require_auth`,
while the existing admin route wraps its view in it (`src/app/admin.py:9-11`).
It's registered in `create_app` (`src/app/__init__.py:9`) like the others, so a
GET to `/internal/metrics` returns `snapshot()` to anyone who can reach the
service — that's queue depths and request counts per tenant, keyed by tenant
name (`src/app/stats.py:5-7`). It's the only route that serves `snapshot()`.

`metrics.py` is new on this branch, so there's no history to explain why auth
was left off.

Whether it's a problem depends on something the repo doesn't say: is
`/internal/metrics` meant to be reachable without auth, say because a scraper
hits it and the ingress blocks it from outside? If it is, the fix is to document
that; if it isn't, it needs `require_auth` and the scraper needs credentials. I
can't pick a direction without knowing.

**User:** I honestly don't know, I'd have to ask platform. write it up so I can
send it to them
