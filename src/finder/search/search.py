import decodo

from ..run import Run
from ..types import Candidate, QueriesConfig
from .article_links import find_youtube_links
from .build_queries import build_queries
from .resolve_redirect import resolve_redirect
from .youtube_link import youtube_link


def search(config: QueriesConfig, run: Run) -> list[Candidate]:
    candidates: list[Candidate] = []
    seen: set[str] = set()
    include_articles = config.get("include_articles", False)

    queries = build_queries(config)
    max_queries = config.get("max_queries")
    if max_queries is not None:
        queries = queries[:max_queries]

    for query, found_by in queries:
        try:
            result = decodo.search(query)
        except decodo.DecodoError:
            continue
        run.record_request("search")
        run.funnel["queries"] += 1

        for item in result.get("organic", []):
            resolved_link = resolve_redirect(item["link"])
            link = youtube_link(resolved_link)
            if link:
                if link in seen:
                    continue
                seen.add(link)
                run.funnel["videos_found"] += 1
                candidates.append({"url": link, "title": item["title"], "found_by": found_by})
                continue

            if not include_articles:
                continue

            for video_url in find_youtube_links(resolved_link, run):
                if video_url in seen:
                    continue
                seen.add(video_url)
                run.funnel["videos_found"] += 1
                candidates.append({"url": video_url, "title": "", "found_by": found_by})

    run.save_metadata()
    return candidates
