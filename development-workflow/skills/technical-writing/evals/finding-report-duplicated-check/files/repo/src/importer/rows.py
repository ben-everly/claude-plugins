import re

from common.validators import is_valid_email

SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def _is_valid_slug(value: str) -> bool:
    return bool(SLUG_RE.match(value))


def accept_row(row: dict) -> bool:
    return _is_valid_slug(row["slug"]) and is_valid_email(row["owner_email"])
