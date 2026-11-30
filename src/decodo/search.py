"""/search: real-time Google search results."""

from typing import Unpack

from .client import request
from .types import SearchOptions, SearchResponse


def search(query: str, **kwargs: Unpack[SearchOptions]) -> SearchResponse:
    return request("POST", "/search", json={"query": query, **kwargs})
