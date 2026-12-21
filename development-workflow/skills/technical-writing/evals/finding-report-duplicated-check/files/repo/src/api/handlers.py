import re

from common.validators import is_valid_email

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _is_valid_slug(value: str) -> bool:
    return bool(SLUG_RE.match(value))


def create_product(body: dict):
    if not _is_valid_slug(body["slug"]) or not is_valid_email(body["owner_email"]):
        return {"error": "invalid"}, 400
    return {"slug": body["slug"]}, 201
