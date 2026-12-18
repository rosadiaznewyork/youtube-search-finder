from typing import Any, TypedDict


class SearchOptions(TypedDict, total=False):
    locale: str
    gl: str


class SearchParameters(TypedDict):
    engine: str
    query: str
    locale: str
    gl: str


class OrganicResult(TypedDict):
    rank: int
    link: str
    original_link: str
    title: str
    description: str
    extensions: list[Any]


class SearchResponse(TypedDict):
    status: str
    url: str
    search_parameters: SearchParameters
    organic: list[OrganicResult]
