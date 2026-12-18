import re

EMAIL_RE = re.compile(r"[A-Za-z0-9._%+\-]+@[A-Za-z0-9.\-]+\.[A-Za-z]{2,}")

RESERVED_TLDS = {"example", "test", "invalid", "localhost"}


def find_email(text: str) -> str | None:
    for match in EMAIL_RE.finditer(text):
        email = match.group(0)
        if email.rsplit(".", 1)[-1].lower() not in RESERVED_TLDS:
            return email
    return None
