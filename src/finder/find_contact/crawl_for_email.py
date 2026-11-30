import decodo

from ..run import Run
from .email_regex import find_email

CONTACT_HINTS = ("contact", "about", "hire", "work-with", "collab")


def _candidate_paths(website_url: str, run: Run, limit: int = 3) -> list[str]:
    try:
        map_result = decodo.map_urls(website_url)
    except decodo.DecodoError:
        return [website_url]
    run.record_request("map")

    try:
        links = map_result["results"][0]["content"]["links"]
    except (KeyError, IndexError):
        return [website_url]

    urls = [link["url"] for link in links]
    contact_urls = [url for url in urls if any(hint in url.lower() for hint in CONTACT_HINTS)]
    return contact_urls[:limit] or urls[:1] or [website_url]


def crawl_for_email(website_url: str, run: Run) -> tuple[str, str] | None:
    """Returns (email, source_url) for the first email found among the
    site's contact-ish pages, or None."""
    for page_url in _candidate_paths(website_url, run):
        try:
            crawl_result = decodo.crawl(page_url, limit=1, max_depth=1)
        except decodo.DecodoError:
            continue
        run.record_request("crawl")

        for task in crawl_result.get("url", []):
            email = find_email(task.get("content", ""))
            if email:
                return email, task.get("url", page_url)

    return None
