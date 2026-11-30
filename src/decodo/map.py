from typing import Any

from .client import request
from .types import MapResponse


def map_urls(url: str, **kwargs: Any) -> MapResponse:
    return request("POST", "/map", json={"url": url, **kwargs})
