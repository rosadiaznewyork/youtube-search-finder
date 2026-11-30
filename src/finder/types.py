from typing import Any, NotRequired, TypedDict


class Filters(TypedDict, total=False):
    min_subs: int
    max_subs: int
    max_days_since_upload: int


class QueriesConfig(TypedDict):
    """Everything about what to search for and what counts as a fit lives
    here — swap this file per niche (e.g. "cool youtube builds") and nothing
    in finder/ needs to change. Only segment and formats are required;
    everything else has a permissive default."""

    segment: str
    formats: list[str]
    site: NotRequired[str]
    tools: NotRequired[list[str]]
    exclude: NotRequired[list[str]]
    niche_keywords: NotRequired[list[str]]
    filters: NotRequired[Filters]
    max_queries: NotRequired[int]
    max_qualified: NotRequired[int]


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
