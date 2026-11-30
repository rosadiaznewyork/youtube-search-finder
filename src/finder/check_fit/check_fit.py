import decodo

from ..run import Run
from ..types import Candidate, QualifiedChannel, QueriesConfig
from .channel_url import is_channel_url, resolve_channel_url
from .niche_keywords import niche_keywords
from .parse_count import parse_count
from .passes_fit import passes_fit
from .retry import with_retry


def check_fit(candidates: list[Candidate], config: QueriesConfig, run: Run) -> list[QualifiedChannel]:
    filters = config["filters"]
    keywords = niche_keywords(config)

    channel_urls: dict[str, str] = {}
    for candidate in candidates:
        url = candidate["url"]
        try:
            channel_url = url if is_channel_url(url) else resolve_channel_url(url, run)
        except decodo.DecodoError:
            continue
        if channel_url:
            channel_urls.setdefault(channel_url, candidate["found_by"])

    run.funnel["channels"] = len(channel_urls)

    qualified: list[QualifiedChannel] = []
    for channel_url, found_by in channel_urls.items():
        try:
            result = with_retry(lambda channel_url=channel_url: decodo.youtube_channel(channel_url))
        except decodo.DecodoError:
            continue
        run.record_request("scrape")
        try:
            channel = result["results"][0]["content"]["results"]
        except (KeyError, IndexError):
            continue

        if not passes_fit(channel, filters, keywords):
            continue

        run.funnel["qualified"] += 1
        qualified.append({
            "url": channel_url,
            "name": channel.get("name", ""),
            "subscriber_count": parse_count(channel.get("subscriber_count", "0")),
            "description": channel.get("description", ""),
            "links": channel.get("links", []),
            "found_by": found_by,
        })

    run.save_metadata()
    return qualified
