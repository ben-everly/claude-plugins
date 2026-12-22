import re

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[a-z]{2,}$")


def is_valid_email(value: str) -> bool:
    return bool(EMAIL_RE.match(value.lower()))
