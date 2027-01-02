from billing.charges import get_charge
from billing.refunds import refund


def sync_lost_disputes(processor):
    """Mirror disputes the processor ruled against us into the ledger."""
    for dispute in processor.lost_disputes():
        charge = get_charge(dispute.charge_id)
        refund(charge, dispute.amount)
