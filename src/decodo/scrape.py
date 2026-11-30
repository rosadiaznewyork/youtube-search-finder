from typing import Any, Unpack, cast

from .client import request
from .types import (
    ScrapeResponse,
    YoutubeChannelOptions,
    YoutubeChannelResponse,
    YoutubeMetadataResponse,
    YoutubeSearchOptions,
)


def scrape(
    target: str | None = None,
    query: str | None = None,
    url: str | None = None,
    **kwargs: Any,
) -> ScrapeResponse:
    body: dict[str, Any] = {**kwargs}
    if target:
        body["target"] = target
    if query is not None:
        body["query"] = query
    if url is not None:
        body["url"] = url
    return request("POST", "/scrape", json=body)


def youtube_search(query: str, **kwargs: Unpack[YoutubeSearchOptions]) -> ScrapeResponse:
    return scrape(target="youtube_search", query=query, **kwargs)


def youtube_channel(
    handle_or_url: str, **kwargs: Unpack[YoutubeChannelOptions]
) -> YoutubeChannelResponse:
    kwargs.setdefault("parse", True)
    return cast(
        YoutubeChannelResponse,
        scrape(target="youtube_channel", query=handle_or_url, **kwargs),
    )


def youtube_metadata(video_id: str, **kwargs: Any) -> YoutubeMetadataResponse:
    return cast(
        YoutubeMetadataResponse,
        scrape(target="youtube_metadata", query=video_id, **kwargs),
    )
