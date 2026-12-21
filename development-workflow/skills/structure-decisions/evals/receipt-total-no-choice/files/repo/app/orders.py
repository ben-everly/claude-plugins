from app import email
from app.models import Order, Receipt
from app.store import save_order


def build_receipt(order: Order) -> Receipt:
    lines = [f"{i.quantity} x {i.sku} @ {i.unit_price_cents / 100:.2f}" for i in order.items]
    return Receipt(order_id=order.id, lines=lines)


def place_order(order: Order) -> Receipt:
    save_order(order)
    receipt = build_receipt(order)
    email.send_receipt(order.customer.email, receipt)
    return receipt
