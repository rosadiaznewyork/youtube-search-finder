"""/crawl: scrape many pages of a site (asynchronous)."""

import time
from typing import Unpack

from .client import DecodoError, request
from .types import CrawlJob, CrawlOptions, CrawlResult


def crawl_start(
    url: str, limit: int = 10, max_depth: int = 1, **kwargs: Unpack[CrawlOptions]
) -> CrawlJob:
    return request(
        "POST",
        "/crawl",
        json={"url": url, "limit": limit, "max_depth": max_depth, **kwargs},
    )


def crawl_status(crawl_id: str, result_type: str = "content") -> CrawlResult:
    return request("GET", f"/crawl/{crawl_id}", params={"type": result_type})


def crawl(
    url: str,
    limit: int = 10,
    max_depth: int = 1,
    poll_interval: int = 3,
    timeout: int = 180,
    **kwargs: Unpack[CrawlOptions],
) -> CrawlResult:
    """Start a crawl and block until it finishes (or times out)."""
    job = crawl_start(url, limit=limit, max_depth=max_depth, **kwargs)
    crawl_id = job["crawl_id"]

    deadline = time.time() + timeout
    while time.time() < deadline:
        result = crawl_status(crawl_id)
        if result.get("status") not in ("pending", "running"):
            return result
        time.sleep(poll_interval)

    raise DecodoError(f"crawl {crawl_id} did not finish within {timeout}s")
