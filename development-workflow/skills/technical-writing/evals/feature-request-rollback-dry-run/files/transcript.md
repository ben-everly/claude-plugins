**User:** on-call keeps asking for a way to see what `deployctl rollback` will
actually do before they run it. last week priya rolled back billing-api at 2am
and it reverted two migrations she didn't expect

**Assistant:** Looking at `cmd/rollback.go`: rollback finds the previous
release, runs `migrations.Down` to its schema version, then deploys it — all in
one go, with no preview. `deploy` already has `--dry-run` per the README, so a
`--dry-run` on rollback would be consistent.

**User:** yeah exactly, same flag. what would it show?

**Assistant:** At minimum: the release it would roll back to (tag), and the
migrations it would revert. Maybe also the currently running release so you can
see from → to.

**User:** yes all three. from, to, and the list of migrations that would be
reverted. and it should change nothing obviously

**Assistant:** One alternative: an interactive confirmation prompt instead of a
dry-run flag — "this will revert 2 migrations, continue? y/n".

**User:** no, we run rollback from scripts in the incident runbook, a prompt
would break those. dry run only.

**Assistant:** Makes sense. One thing I'm not sure about: whether `migrations`
can list what `Down` would revert without running it. I only see `Down` called
here; I don't have the migrations package in this checkout.

**User:** no idea honestly, marco owns that package. someone needs to ask him.

**User:** ok can you write up a feature request for this? it's for the platform
team backlog
