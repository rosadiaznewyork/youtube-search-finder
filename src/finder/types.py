from typing import Any, TypedDict


class Filters(TypedDict):
    min_subs: int
    max_subs: int
    max_days_since_upload: int


class QueriesConfig(TypedDict):
    segment: str
    site: str
    formats: list[str]
    tools: list[str]
    exclude: list[str]
    filters: Filters


class Candidate(TypedDict):
    url: str
    title: str
    found_by: str


class QualifiedChannel(TypedDict):
    url: str
    name: str
    subscriber_count: int
    description: str
    links: list[dict[str, str]]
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


class OutputLead(TypedDict):
    channel: str
    url: str
    subs: int
    email: str


class Metadata(TypedDict):
    run_id: str
    started_at: str
    duration_s: int
    config: Any
    funnel: Funnel
    requests: Requests
    leads: dict[str, Lead]
