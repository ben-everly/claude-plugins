from decimal import Decimal

from billing.ledger import post_entry


def refund(charge, amount: Decimal) -> None:
    """Refund part or all of a charge."""
    if amount <= 0:
        raise ValueError("refund amount must be positive")
    post_entry(charge.account_id, -amount, memo=f"refund {charge.id}")
    charge.refunded += amount
