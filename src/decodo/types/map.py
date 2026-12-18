from typing import NotRequired, TypedDict


class MapLink(TypedDict):
    url: str


class MapContent(TypedDict):
    links: list[MapLink]


class MapResultEntry(TypedDict):
    url: str
    status_code: int
    content: MapContent
    sitemap_status: NotRequired[str]


class MapResponse(TypedDict):
    results: list[MapResultEntry]
    map_id: str
