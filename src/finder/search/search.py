import decodo

from ..run import Run
from ..types import Candidate, QueriesConfig
from .build_queries import build_queries
from .resolve_redirect import resolve_redirect
from .youtube_link import youtube_link


def search(config: QueriesConfig, run: Run) -> list[Candidate]:
    candidates: list[Candidate] = []
    seen: set[str] = set()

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
            link = youtube_link(resolve_redirect(item["link"]))
            if not link or link in seen:
                continue
            seen.add(link)
            run.funnel["videos_found"] += 1
            candidates.append({"url": link, "title": item["title"], "found_by": found_by})

    run.save_metadata()
    return candidates
