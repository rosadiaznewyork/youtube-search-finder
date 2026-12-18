from typing import TypedDict


class YoutubeMetadataResult(TypedDict):
    channel_id: str
    channel_url: str
    uploader: str
    uploader_id: str
    uploader_url: str
    title: str


class YoutubeMetadataContent(TypedDict):
    results: YoutubeMetadataResult


class YoutubeMetadataResultEntry(TypedDict):
    content: YoutubeMetadataContent


class YoutubeMetadataResponse(TypedDict):
    results: list[YoutubeMetadataResultEntry]
