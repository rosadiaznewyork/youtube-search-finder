from typing import Any, NotRequired, TypedDict


class Filters(TypedDict, total=False):
    min_subs: int
    max_subs: int
    max_days_since_upload: int


class QueriesConfig(TypedDict):
    segment: str
    formats: list[str]
    site: NotRequired[str]
    tools: NotRequired[list[str]]
    exclude: NotRequired[list[str]]
    niche_keywords: NotRequired[list[str]]
    filters: NotRequired[Filters]
    max_queries: NotRequired[int]
    max_qualified: NotRequired[int]
    include_articles: NotRequired[bool]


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
    video_url: str | None
    video_title: str | None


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
    email_source: str | None


class OutputLead(TypedDict):
    channel: str
    url: str
    subs: int
    email: str
    video_url: str | None
    video_title: str | None


class Metadata(TypedDict):
    run_id: str
    started_at: str
    duration_s: int
    config: Any
    funnel: Funnel
    requests: Requests
    leads: dict[str, Lead]
