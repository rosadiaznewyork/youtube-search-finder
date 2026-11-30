from typing import Any, Literal, NotRequired, TypedDict


# ---- /search ----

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


# ---- /scrape (generic) ----

class ScrapeResultEntry(TypedDict):
    content: Any
    status_code: NotRequired[int]
    url: NotRequired[str]


class ScrapeResponse(TypedDict):
    results: list[ScrapeResultEntry]


# ---- /scrape target=youtube_search ----

YoutubeSearchOptions = TypedDict(
    "YoutubeSearchOptions",
    {
        "upload_date": Literal["today", "last_hour", "this_week", "this_month", "this_year"],
        "type": Literal["video", "channel", "playlist", "movie"],
        "duration": str,
        "sort_by": Literal["rating", "relevance", "view_count", "upload_date"],
        "live": bool,
        "4k": bool,
        "hd": bool,
        "subtitles": bool,
        "creative_commons": bool,
        "360": bool,
        "vr180": bool,
        "3d": bool,
        "hdr": bool,
        "location": bool,
        "purchased": bool,
    },
    total=False,
)


# ---- /scrape target=youtube_channel ----

class YoutubeChannelOptions(TypedDict, total=False):
    parse: bool
    headless: Literal["html"]
    limit: int


class ChannelLink(TypedDict):
    title: str
    url: str


class ChannelVideo(TypedDict):
    pos: int
    title: str
    url: str
    view_count: str
    upload_date_relative: str


class ChannelResult(TypedDict):
    id: str
    name: str
    avatar_url: str
    description: str
    subscriber_count: str
    video_count: int
    links: list[ChannelLink]
    videos: list[ChannelVideo]
    parse_status_code: int
    country: NotRequired[str]
    joined_date: NotRequired[str]


class YoutubeChannelContent(TypedDict):
    results: ChannelResult


class YoutubeChannelResultEntry(TypedDict):
    content: YoutubeChannelContent


class YoutubeChannelResponse(TypedDict):
    results: list[YoutubeChannelResultEntry]


# ---- /scrape target=youtube_metadata ----

class YoutubeMetadataResult(TypedDict):
    channel_id: str
    channel_url: str
    uploader: str
    uploader_id: str
    uploader_url: str


class YoutubeMetadataContent(TypedDict):
    results: YoutubeMetadataResult


class YoutubeMetadataResultEntry(TypedDict):
    content: YoutubeMetadataContent


class YoutubeMetadataResponse(TypedDict):
    results: list[YoutubeMetadataResultEntry]


# ---- /map ----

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


# ---- /crawl ----

class CrawlOptions(TypedDict, total=False):
    sitemap: Literal["skip", "include"]
    select_paths: list[str]
    callback_url: str


class CrawlJob(TypedDict):
    crawl_id: str
    status: str
    url: str
    crawl_status: str
    results_tasks: str
    results_content: str


class CrawlTask(TypedDict, total=False):
    task_id: str
    status: str
    url: str
    depth: int
    content: str
    content_error: str


class CrawlResult(TypedDict):
    crawl_id: str
    url: list[CrawlTask]
    total: int
