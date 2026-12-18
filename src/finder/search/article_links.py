import re

import decodo

from ..run import Run

YOUTUBE_URL_RE = re.compile(
    r"(?:https?://)?(?:www\.|m\.)?(?:youtube\.com/watch\?v=|youtu\.be/)([A-Za-z0-9_-]{11})"
)


def find_youtube_links(page_url: str, run: Run) -> list[str]:
    try:
        result = decodo.scrape(url=page_url)
    except decodo.DecodoError:
        return []
    run.record_request("scrape")

    try:
        content = result["results"][0]["content"]
    except (KeyError, IndexError):
        return []
    if not isinstance(content, str):
        return []

    video_ids: list[str] = []
    for match in YOUTUBE_URL_RE.finditer(content):
        video_id = match.group(1)
        if video_id not in video_ids:
            video_ids.append(video_id)

    return [f"https://www.youtube.com/watch?v={video_id}" for video_id in video_ids]
