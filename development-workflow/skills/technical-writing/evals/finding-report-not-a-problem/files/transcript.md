**User:** the security scanner flagged this: "findUser builds its SQL from the
id route param, so it's open to SQL injection." is that real?

**Assistant:** _(Reads `src/db/users.ts`, `src/routes/users.ts`.)_

No. `findUser` (`src/db/users.ts:4-7`) passes a fixed query string,
`"SELECT id, email FROM users WHERE id = $1"`, with `id` in the separate values
array. `pg` sends the values apart from the query text, so the id is never
parsed as SQL, whatever the route param holds. The scanner likely matched on
`id` reaching `pool.query` without looking at how.

Unrelated, but `findUser` is also called from `src/routes/users.ts:7` with no
validation that the id is a UUID, so garbage ids just 404. And `email` isn't
lowercased anywhere. Neither is an injection issue.

**User:** ok good. I'll mark it a false positive
