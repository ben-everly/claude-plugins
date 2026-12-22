import re

from common.validators import is_valid_email

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _is_valid_slug(value: str) -> bool:
    return bool(SLUG_RE.match(value))


def clean_product_form(data: dict) -> list[str]:
    errors = []
    if not _is_valid_slug(data["slug"]):
        errors.append("slug")
    if not is_valid_email(data["owner_email"]):
        errors.append("owner_email")
    return errors
