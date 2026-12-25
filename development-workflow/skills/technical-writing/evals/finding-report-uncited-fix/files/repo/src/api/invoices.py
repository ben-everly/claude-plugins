from flask import Blueprint, abort

from auth import require_login
from models.invoice import Invoice
from pdf import render_invoice

bp = Blueprint("invoices", __name__)


@bp.get("/invoices/<int:invoice_id>")
@require_login
def get_invoice(invoice_id: int):
    invoice = Invoice.get(invoice_id)
    if invoice is None:
        abort(404)
    return render_invoice(invoice)
