import re

_COUNT_SUFFIXES = {"K": 1_000, "M": 1_000_000, "B": 1_000_000_000}


def parse_count(text: str) -> int:
    match = re.match(r"^([\d.]+)([KMB]?)$", text.strip().upper().replace(",", ""))
    if not match:
        return 0
    number, suffix = match.groups()
    return int(float(number) * _COUNT_SUFFIXES.get(suffix, 1))
