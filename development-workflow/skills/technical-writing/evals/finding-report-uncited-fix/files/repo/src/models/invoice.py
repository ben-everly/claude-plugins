from dataclasses import dataclass

from db import fetch_one


@dataclass
class Invoice:
    id: int
    account_id: int
    billing_address: str
    card_last4: str
    total_cents: int

    @classmethod
    def get(cls, invoice_id: int) -> "Invoice | None":
        row = fetch_one("SELECT * FROM invoices WHERE id = %s", (invoice_id,))
        return cls(**row) if row else None
