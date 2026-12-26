**User:** Dana left this on the billing PR: "GET /invoices/<id> never checks the
invoice belongs to the caller, so any logged-in user can pull anyone's invoice
by changing the id." can you check if she's right?

**Assistant:** _(Reads `src/api/invoices.py`, `src/auth.py`,
`src/models/invoice.py`, greps for other invoice routes, runs `git log -L` on
`get_invoice`.)_

She's right. `get_invoice()` (`src/api/invoices.py:10-16`) is wrapped in
`require_login`, which only checks that the session cookie maps to some user
(`src/auth.py:8-17`). It then loads the invoice by id alone
(`src/models/invoice.py:15-17`) and renders it. Nothing compares
`invoice.account_id` to the caller. Invoice ids are sequential integers, so
counting up from 1 walks every account's invoices, each with its billing address
and card last four digits (`src/models/invoice.py:9-12`).

Criteria: there are no other invoice routes, and no test or doc states the
ownership rule, but any multi-tenant billing endpoint has to scope reads to the
caller's account.

History: the route came in with commit `4fd21a9` ("invoice download"), written
without an ownership check; it hasn't changed since. Nothing in the request log
would look unusual: each request is an ordinary authenticated GET.

**User:** ugh. what are the options

**Assistant:** A: after loading, `abort(404)` unless
`invoice.account_id == g.user.account_id`. I'm assuming a user has exactly one
`account_id`; I haven't found where users and accounts are modelled, so I
haven't checked whether a user can belong to several accounts. B: switch invoice
ids to random UUIDs, which makes ids hard to guess but still serves any invoice
whose id leaks.

I'd go with A.

**User:** agreed. btw the PDF render is slow too, but that's not this.
