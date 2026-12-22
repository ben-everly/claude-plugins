import json
from redis import Redis

r = Redis()

CACHE_TTL = 3600
TOTAL_KEY = "revenue:total"


def get_total(compute):
    cached = r.get(TOTAL_KEY)
    if cached is not None:
        return json.loads(cached)
    total = compute()
    r.setex(TOTAL_KEY, CACHE_TTL, json.dumps(total))
    return total
