import time
from typing import Callable, TypeVar

from decodo import DecodoError

T = TypeVar("T")


def with_retry(call: Callable[[], T], attempts: int = 3, delay: float = 2) -> T:
    """Retry a Decodo call that fails transiently: a raised DecodoError
    (5xx, network hiccup) or a response with status=='failed' (parse/render
    failure) — both typically succeed on a second try. Re-raises the last
    error if every attempt fails."""
    result: T | None = None
    error: DecodoError | None = None

    for attempt in range(attempts):
        error = None
        try:
            result = call()
        except DecodoError as e:
            error = e
        else:
            if not isinstance(result, dict) or result.get("status") != "failed":
                return result
        if attempt < attempts - 1:
            time.sleep(delay)

    if error:
        raise error
    return result
