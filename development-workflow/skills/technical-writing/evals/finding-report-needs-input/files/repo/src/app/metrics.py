from flask import Blueprint, jsonify

from app.stats import snapshot

bp = Blueprint("metrics", __name__)


@bp.get("/internal/metrics")
def metrics():
    return jsonify(snapshot())
