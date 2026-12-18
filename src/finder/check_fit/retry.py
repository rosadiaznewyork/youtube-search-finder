import time
from typing import Callable, TypeVar

from decodo import DecodoError

T = TypeVar("T")


def with_retry(call: Callable[[], T], attempts: int = 3, delay: float = 2) -> T:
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
