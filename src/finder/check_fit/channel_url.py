from urllib.parse import parse_qs, urlparse

import decodo

from ..run import Run
from .retry import with_retry


def is_channel_url(url: str) -> bool:
    segments = [s for s in urlparse(url).path.split("/") if s]
    return bool(segments) and (segments[0].startswith("@") or segments[0] in ("channel", "c", "user"))


def channel_query(channel_url: str) -> str:
    segments = [s for s in urlparse(channel_url).path.split("/") if s]
    if segments and segments[0].startswith("@"):
        return segments[0]
    return "/".join(segments) if segments else channel_url


def resolve_channel_url(video_url: str, run: Run) -> tuple[str, str | None] | None:
    video_id = parse_qs(urlparse(video_url).query).get("v", [None])[0]
    if not video_id:
        return None

    result = with_retry(lambda: decodo.youtube_metadata(video_id))
    run.record_request("scrape")
    try:
        content = result["results"][0]["content"]["results"]
    except (KeyError, IndexError):
        return None

    channel_url = content.get("uploader_url") or content.get("channel_url")
    if not channel_url:
        return None
    return channel_url, content.get("title")
