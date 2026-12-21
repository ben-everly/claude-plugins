from dataclasses import dataclass, field


@dataclass
class Customer:
    id: str
    email: str
    phone: str | None = None


@dataclass
class LineItem:
    sku: str
    quantity: int
    unit_price_cents: int


@dataclass
class Order:
    id: str
    customer: Customer
    items: list[LineItem] = field(default_factory=list)


@dataclass
class Receipt:
    order_id: str
    lines: list[str]
