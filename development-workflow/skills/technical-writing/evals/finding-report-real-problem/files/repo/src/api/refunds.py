from decimal import Decimal

from billing.charges import get_charge
from billing.refunds import refund
from api.app import router


@router.post("/charges/{charge_id}/refunds")
def create_refund(charge_id: str, body: dict):
    charge = get_charge(charge_id)
    amount = Decimal(body["amount"])
    # TODO: idempotency key
    refund(charge, amount)
    return {"charge_id": charge.id, "refunded": str(charge.refunded)}
