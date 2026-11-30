import time
from typing import Callable, TypeVar

T = TypeVar("T")


def with_retry(call: Callable[[], T], attempts: int = 3, delay: float = 2) -> T:
    """Retry a Decodo call that comes back with status=='failed' (transient
    parse/render failures that typically succeed on a second try)."""
    result = call()
    for attempt in range(attempts - 1):
        if not isinstance(result, dict) or result.get("status") != "failed":
            return result
        time.sleep(delay)
        result = call()
    return result
