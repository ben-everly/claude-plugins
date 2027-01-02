from billing.ledger import post_entry


def refund(charge) -> None:
    """Refund a charge in full."""
    amount = charge.amount
    post_entry(charge.account_id, -amount, memo=f"refund {charge.id}")
    charge.refunded += amount
