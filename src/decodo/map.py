"""/map: discover URLs on a site (synchronous)."""

from typing import Any

from .client import request
from .types import MapResponse


def map_urls(url: str, **kwargs: Any) -> MapResponse:
    # Decodo's docs mention path-filter/domain-scope/sitemap options here but
    # don't name them, so kwargs stays untyped rather than guessing field names.
    return request("POST", "/map", json={"url": url, **kwargs})
