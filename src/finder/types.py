from typing import Any, TypedDict


class Candidate(TypedDict):
    url: str
    title: str
    found_by: str


class Funnel(TypedDict):
    queries: int
    videos_found: int
    channels: int
    qualified: int
    with_email: int


class Requests(TypedDict):
    search: int
    scrape: int
    map: int
    crawl: int


class Lead(TypedDict, total=False):
    found_by: str
    email_source: str


class Metadata(TypedDict):
    run_id: str
    started_at: str
    duration_s: int
    config: Any
    funnel: Funnel
    requests: Requests
    leads: dict[str, Lead]
