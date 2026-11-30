import time

import decodo

from ..run import Run
from ..types import Candidate, QualifiedChannel, QueriesConfig
from .channel_url import is_channel_url, resolve_channel_url
from .niche_keywords import niche_keywords
from .parse_count import parse_count
from .passes_fit import passes_fit
from .retry import with_retry

# Decodo's youtube_channel parser gets noticeably less reliable under burst
# load — the same channels that fail back-to-back succeed reliably once
# spaced out. This trades a bit of speed for a much lower failure rate.
REQUEST_PACING_S = 2.0

# How many channel candidates to resolve per qualified channel wanted, when
# max_qualified is set — without this, max_qualified only bounds the second
# loop and resolving every candidate from search() can still take forever.
CANDIDATE_BUFFER_FACTOR = 5


def check_fit(candidates: list[Candidate], config: QueriesConfig, run: Run) -> list[QualifiedChannel]:
    raw_filters = config.get("filters", {})
    filters = {
        "min_subs": raw_filters.get("min_subs", 0),
        "max_subs": raw_filters.get("max_subs", 10**12),
        "max_days_since_upload": raw_filters.get("max_days_since_upload", 10**6),
    }
    keywords = niche_keywords(config)
    max_qualified = config.get("max_qualified")
    max_candidates = max_qualified * CANDIDATE_BUFFER_FACTOR if max_qualified is not None else None

    channel_urls: dict[str, str] = {}
    for i, candidate in enumerate(candidates, start=1):
        if max_candidates is not None and len(channel_urls) >= max_candidates:
            break
        url = candidate["url"]
        if is_channel_url(url):
            channel_urls.setdefault(url, candidate["found_by"])
            continue
        print(f"  resolving {i}/{len(candidates)}: {url}")
        try:
            channel_url = resolve_channel_url(url, run)
        except decodo.DecodoError:
            continue
        finally:
            time.sleep(REQUEST_PACING_S)
        if channel_url:
            channel_urls.setdefault(channel_url, candidate["found_by"])
        if i % 5 == 0:
            run.save_metadata()

    run.funnel["channels"] = len(channel_urls)

    qualified: list[QualifiedChannel] = []
    for i, (channel_url, found_by) in enumerate(channel_urls.items(), start=1):
        if max_qualified is not None and len(qualified) >= max_qualified:
            break
        print(f"  checking fit {i}/{len(channel_urls)}: {channel_url}")
        try:
            result = with_retry(lambda channel_url=channel_url: decodo.youtube_channel(channel_url))
        except decodo.DecodoError:
            continue
        finally:
            time.sleep(REQUEST_PACING_S)
        run.record_request("scrape")
        if i % 5 == 0:
            run.save_metadata()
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
