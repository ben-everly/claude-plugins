from .db import payments


def on_refund(refund):
    """Record a refund against its payment."""
    payments.insert_refund(refund.payment_id, refund.amount)
