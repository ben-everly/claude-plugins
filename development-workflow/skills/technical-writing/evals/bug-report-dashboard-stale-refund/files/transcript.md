**User:** the redis TTL bug is making the revenue dashboard show stale numbers.
after a refund goes through, the dashboard total doesn't drop for like an hour.
sales leads are quoting the old numbers to customers on calls.

**Assistant:** Looking at `repo/dashboard/cache.py`: the total is cached under
`revenue:total` with `CACHE_TTL = 3600` (line 6), and `on_refund` in
`repo/dashboard/events.py` writes the refund but never touches that key. I
issued a $50 test refund in staging: the dashboard total stayed at $12,480 for
about an hour, then dropped to $12,430.

**User:** yep that's it. it should drop right away, within a few seconds. the
fix is probably invalidating the key in on_refund but let whoever picks it up
decide. once it ships we need to tell sales ops so they stop warning reps about
the dashboard.
