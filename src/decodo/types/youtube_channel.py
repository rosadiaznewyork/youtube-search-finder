from typing import Literal, NotRequired, TypedDict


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
