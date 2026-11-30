from urllib.parse import parse_qs, urlparse

YOUTUBE_HOSTS = {"youtube.com", "www.youtube.com", "m.youtube.com"}
YOUTUBE_BASIC_URL = "https://www.youtube.com"
YOUTUBE_WATCH = "watch"
YOUTUBE_WATCH_URL = f"{YOUTUBE_BASIC_URL}/{YOUTUBE_WATCH}"


def youtube_link(url: str) -> str | None:
    parsed = urlparse(url)
    if parsed.netloc not in YOUTUBE_HOSTS:
        return None

    segments = [s for s in parsed.path.split("/") if s]
    if not segments:
        return None

    if segments[0].startswith("@"):
        return f"{YOUTUBE_BASIC_URL}/{segments[0]}"
    if segments[0] in ("channel", "c", "user") and len(segments) >= 2:
        return f"{YOUTUBE_BASIC_URL}/{segments[0]}/{segments[1]}"
    if segments[0] == YOUTUBE_WATCH:
        video_id = parse_qs(parsed.query).get("v", [None])[0]
        if video_id:
            return f"{YOUTUBE_WATCH_URL}?v={video_id}"
    return None
