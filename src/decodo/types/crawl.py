from typing import Literal, TypedDict


class CrawlOptions(TypedDict, total=False):
    sitemap: Literal["skip", "include"]
    select_paths: list[str]
    callback_url: str


class CrawlJob(TypedDict):
    crawl_id: str
    status: str
    url: str
    crawl_status: str
    results_tasks: str
    results_content: str


class CrawlTask(TypedDict, total=False):
    task_id: str
    status: str
    url: str
    depth: int
    content: str
    content_error: str


class CrawlResult(TypedDict):
    crawl_id: str
    url: list[CrawlTask]
    total: int
