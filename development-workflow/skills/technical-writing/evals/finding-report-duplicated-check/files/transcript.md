**User:** Dana left this on my PR: "the slug check is copy-pasted in three
places — the form, the API handler, and the importer." worth fixing?

**Assistant:** _(Reads the three modules and `src/common/validators.py`, runs
`git log -S SLUG_RE`.)_

She's right, and the three copies are identical today: `SLUG_RE` and
`_is_valid_slug` at `src/web/forms.py:5-9`, `src/api/handlers.py:5-9`, and
`src/importer/rows.py:5-9`. Same regex, same function body.

The repo already has a home for shared checks: `src/common/validators.py:6-7`
defines `is_valid_email`, and all three modules import it instead of keeping
their own copy.

History: the check first landed in the form in `a1c9e07`, then was copied into
the API in `7d2b410` and the importer in `3e88f5c`, both with the message "copy
slug check from forms". None of the copies has changed since.

Nothing behaves differently today. The risk is drift: a change to the slug rules
made in one copy leaves the others accepting or rejecting different slugs, so,
say, the form could reject a slug the importer lets in. Callers are
`src/web/forms.py:14`, `src/api/handlers.py:13`, and `src/importer/rows.py:13`.

Options: A, move it into `src/common/validators.py` as `is_valid_slug` and
import it in all three — small change, but it touches three modules owned by
different teams, so it needs three reviews. Or skip it: the copies are identical
and haven't changed since they were made, so the only gain is protection against
a future drift. It's a maintainability thing, minor. I'd lean A, but only medium
confidence — skipping is defensible.

**User:** ok. separate thing, do we even want the importer validating slugs at
all? ugh. anyway write it up
