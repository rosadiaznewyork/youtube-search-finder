from typing import Any, NotRequired, TypedDict


class ScrapeResultEntry(TypedDict):
    content: Any
    status_code: NotRequired[int]
    url: NotRequired[str]


class ScrapeResponse(TypedDict):
    results: list[ScrapeResultEntry]
