**User:** security keeps asking for audit log exports per team for the quarterly
access review. right now they export everything and filter it by hand in a
spreadsheet, which takes them most of a day

**Assistant:** Looking at `internal/audit/export.go`: `auditctl export` writes
every entry in a date range to CSV. Entries carry `actor_id` only, and the
`users` table has no team field, so there is nothing to filter on by team yet.

**User:** right, PLAT-212 adds team to user records. dana's on it, it should
land next sprint. this one waits on that

**Assistant:** What should a team-filtered export contain?

**User:** same columns as today, just only the entries whose actor is on that
team at the time of the export. and an unknown team name has to be an error, not
an empty file. security got burned by empty files that looked like "no activity"
before

**Assistant:** Should it take more than one team at a time?

**User:** one team is fine
