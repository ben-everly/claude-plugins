import csv
import logging

log = logging.getLogger(__name__)

FIELDS = ["invoice_id", "customer_name", "amount", "issued_at"]


def write_invoices(path, invoices):
    """Write invoices to a CSV file for the finance export."""
    written = 0
    with open(path, "w", newline="", encoding="ascii") as fh:
        writer = csv.DictWriter(fh, fieldnames=FIELDS)
        writer.writeheader()
        for inv in invoices:
            try:
                writer.writerow({k: inv[k] for k in FIELDS})
                written += 1
            except UnicodeEncodeError:
                log.debug("skipping invoice %s", inv["invoice_id"])
                continue
    return written
