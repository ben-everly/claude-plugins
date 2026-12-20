**User:** store-locator keeps hitting the geo provider's rate limit at lunch
peaks. we're on the plan with 50 req/s and we spike to ~120. we get 429s and the
search page errors

**Assistant:** `src/clients/geo.ts` calls the provider on every `geocode` and
throws on 429. There's no caching. Most store-locator searches are for the same
few thousand addresses and postcodes, so a cache should cut upstream calls a
lot.

**User:** yeah. what are the options

**Assistant:** Two main ones. (1) In-process LRU per pod. (2) Shared Redis —
`ioredis` is already a dependency per package.json.

**User:** we run 12 pods, in-process means 12 cold caches and each pod still
hits the provider for the same address. redis.

**Assistant:** Agreed. Key: normalized address (lowercased, whitespace
collapsed), e.g. `geo:v1:<normalized>`. TTL?

**User:** provider ToS says we can cache results up to 24h. let's do 24h.

**Assistant:** And stampedes — when a popular key expires, many requests miss at
once. Single-flight per key within a pod would collapse concurrent misses into
one upstream call per pod.

**User:** good enough, per pod is fine. 12 calls max per key is nothing.

**Assistant:** What happens if Redis is down? Fail open (call provider directly)
or fail closed (error)?

**User:** hmm. fail open risks the rate limit again, fail closed breaks search.
I don't know yet, need to talk to SRE about redis availability. leave it open.

**Assistant:** Should 429s be retried?

**User:** not in this change. out of scope.

**User:** we want to see upstream calls/sec drop below 50 at peak — that's the
goal. and cache hit rate as a metric.

**User:** cool, write the design doc. it's for the team review on thursday
