from urllib.parse import parse_qs, urlparse

import requests

import decodo

from .run import Run
from .types import Candidate

YOUTUBE_HOSTS = {"youtube.com", "www.youtube.com", "m.youtube.com"}
YOUTUBE_BASIC_URL = "https://www.youtube.com"
YOUTUBE_WATCH = "watch"
YOUTUBE_WATCH_URL = f"{YOUTUBE_BASIC_URL}/{YOUTUBE_WATCH}"

GOOGLE_REDIRECT_HOSTS = {"www.google.com", "google.com"}
GOOGLE_REDIRECT_PATH = "/goto"


def _resolve(url: str) -> str:
    parsed = urlparse(url)
    if parsed.netloc not in GOOGLE_REDIRECT_HOSTS or parsed.path != GOOGLE_REDIRECT_PATH:
        return url
    try:
        with requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=15, stream=True) as response:
            return response.url
    except requests.RequestException:
        return url


def _youtube_link(url: str) -> str | None:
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


def search(queries: list[str], run: Run) -> list[Candidate]:
    candidates: list[Candidate] = []
    seen: set[str] = set()

    for query in queries:
        result = decodo.search(query)
        run.record_request("search")
        run.funnel["queries"] += 1

        for item in result.get("organic", []):
            link = _youtube_link(_resolve(item["link"]))
            if not link or link in seen:
                continue
            seen.add(link)
            run.funnel["videos_found"] += 1
            candidates.append({"url": link, "title": item["title"], "found_by": query})

    run.save_metadata()
    return candidates
