**User:** repo/ is my project. next ticket: when a customer has a phone number,
also text them their receipt (SMS via Twilio) on top of the email. before i
build it lets settle the structure

**Claude:** (ran structure-decisions)

**Baseline**

- `app/orders.py` — `place_order(order: Order) -> Receipt` saves the order,
  builds the receipt, and calls
  `email.send_receipt(order.customer.email, receipt)` directly.
- `app/email.py` — `send_receipt(to: str, receipt: Receipt) -> None` over SMTP.
- `app/models.py` — `Customer.phone: str | None` already exists.

**Draft** (recommended answers assumed, marked ⟨1⟩ ⟨2⟩ ⟨3⟩)

```python
# app/notify.py — new ⟨1⟩
class Notifier(Protocol):
    def send(self, customer: Customer, receipt: Receipt) -> None: ...

class EmailNotifier:   # new, wraps app.email.send_receipt
    def send(self, customer: Customer, receipt: Receipt) -> None: ...

class SmsNotifier:     # new, wraps app.sms.send_receipt_sms
    def send(self, customer: Customer, receipt: Receipt) -> None: ...

# app/sms.py — new ⟨3⟩
client: twilio.rest.Client  # module-level
def send_receipt_sms(to: str, receipt: Receipt) -> None: ...

# app/orders.py — changed ⟨2⟩
def place_order(order: Order) -> Receipt: ...  # builds [EmailNotifier(), SmsNotifier() if phone] and calls each
```

Open choices:

1. **Channel shape** — A: call `sms.send_receipt_sms` directly beside
   `email.send_receipt`; B: `Notifier` protocol with `EmailNotifier` and
   `SmsNotifier` (recommended).
2. **Where channels are chosen** — A: `place_order` builds the notifier list
   (recommended); B: a `notify.receipt_notifiers(customer)` factory.
3. **Twilio client** — A: module-level client in `app/sms.py` (recommended); B:
   client injected into `SmsNotifier`.

Open behavior choice (not decided here): whether an SMS failure should fail the
order.

I've published the options page:
https://claude.ai/artifact/5c1e0f2a-77b4-4b0e-9d3c-2f8f2a1d9e10 (opened in your
browser). Pick an option per choice, then paste the copied text back here.
