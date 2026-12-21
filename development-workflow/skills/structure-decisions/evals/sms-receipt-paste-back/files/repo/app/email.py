import smtplib

from app.models import Receipt

SMTP_HOST = "localhost"


def send_receipt(to: str, receipt: Receipt) -> None:
    body = "\n".join(receipt.lines)
    with smtplib.SMTP(SMTP_HOST) as smtp:
        smtp.sendmail("shop@example.com", [to], f"Subject: Receipt {receipt.order_id}\n\n{body}")
