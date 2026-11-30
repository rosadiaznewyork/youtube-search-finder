import re

_AGE_UNIT_DAYS = {"h": 0, "d": 1, "w": 7, "mo": 30, "y": 365}


def parse_relative_age_days(text: str) -> int | None:
    match = re.match(r"(\d+)\s*(h|d|w|mo|y)", text.strip().lower())
    if not match:
        return None
    amount, unit = match.groups()
    return int(amount) * _AGE_UNIT_DAYS[unit]
