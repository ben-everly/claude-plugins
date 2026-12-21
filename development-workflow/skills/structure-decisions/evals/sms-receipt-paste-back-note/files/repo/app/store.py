from app.models import Order

_ORDERS: dict[str, Order] = {}


def save_order(order: Order) -> None:
    _ORDERS[order.id] = order
