from flask import Blueprint, jsonify

from app.auth import require_auth
from app.stats import tenants

bp = Blueprint("admin", __name__)


@bp.get("/admin/tenants")
@require_auth
def list_tenants():
    return jsonify(tenants())
