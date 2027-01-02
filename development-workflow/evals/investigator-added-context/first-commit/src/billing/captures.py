from decimal import Decimal

from billing.ledger import post_entry


def capture(charge, amount: Decimal) -> None:
    """Capture part or all of an authorization."""
    if amount <= 0:
        raise ValueError("capture amount must be positive")
    if amount > charge.authorized - charge.captured:
        raise ValueError("capture exceeds remaining authorization")
    post_entry(charge.account_id, amount, memo=f"capture {charge.id}")
    charge.captured += amount
