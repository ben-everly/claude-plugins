**User:** Priya left this on the refunds PR: "refund() never checks the amount
against what's left on the charge, so you can refund more than was charged." can
you check if she's right?

**Assistant:** _(Reads `src/billing/refunds.py`, `src/billing/captures.py`,
greps for callers, runs `git log -L` on `refund`, reads
`tests/test_refunds.py`.)_

She's right. `refund()` only rejects amounts that are zero or negative
(`src/billing/refunds.py:8-9`), then posts the credit and bumps
`charge.refunded` (lines 10-11). Nothing compares `amount` to
`charge.amount - charge.refunded`.

`tests/test_refunds.py` exercises `refund()` (the zero/negative rejection, and
the credit posted and `charge.refunded` bumped) and the dispute-sync path.

The sibling `capture()` does bound its amount: `src/billing/captures.py:10-11`
raises `ValueError` when `amount > charge.authorized - charge.captured`. Refunds
should follow the same pattern.

History: until commit `4f9e2a1` ("allow partial refunds") `refund()` took no
amount and always refunded `charge.amount` in full, so it could never exceed it.
That commit added the `amount` parameter but no upper bound.

Two callers:

- `src/api/refunds.py:13` — `POST /charges/{charge_id}/refunds` passes the
  request body's amount straight through.
- `src/jobs/dispute_sync.py:9` — the lost-dispute sync passes the processor's
  dispute amount.

So a POST with an amount larger than the charge posts a ledger credit for the
whole amount and the customer gets back more than they paid. Same for two
partial refunds that together exceed it.

**User:** ugh. what are the options

**Assistant:** A: add the bound inside `refund()`, matching `capture()`, so both
callers are covered — the dispute sync will start raising if a processor ever
reports a dispute larger than what's left. B: validate only in the API handler —
leaves the dispute sync unguarded.

I'd go with A, high confidence. It's a correctness bug and I'd call it major —
it moves money.

**User:** agreed. btw the memo string format is ugly too but that's not this.
also the TODO about idempotency keys in the handler is a separate ticket.
