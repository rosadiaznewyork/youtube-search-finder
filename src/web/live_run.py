import json
import re
import threading
from typing import Any

from finder import Run, check_fit, find_contact, search

from web.paths import RUNS_DIR

JOBS: dict[str, dict[str, Any]] = {}
JOBS_LOCK = threading.Lock()

LIVE_RUN_EXCLUDE = ["podcast", "reaction", "live", "shorts"]
LIVE_RUN_FILTERS = {"min_subs": 500, "max_subs": 2_000_000, "max_days_since_upload": 60}
LIVE_RUN_MAX_QUERIES = 10
LIVE_RUN_MAX_QUALIFIED = 8


def slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "_", text.strip().lower()).strip("_")
    return slug or "live_search"


def build_config(query: str) -> dict[str, Any]:
    formats = [phrase.strip() for phrase in query.split(",") if phrase.strip()]
    return {
        "segment": slugify(query),
        "formats": formats,
        "exclude": LIVE_RUN_EXCLUDE,
        "filters": LIVE_RUN_FILTERS,
        "max_queries": LIVE_RUN_MAX_QUERIES,
        "max_qualified": LIVE_RUN_MAX_QUALIFIED,
        "include_articles": True,
    }


def run_pipeline_job(run: Run, config: dict[str, Any]) -> None:
    try:
        candidates = search(config, run)
        qualified = check_fit(candidates, config, run)
        find_contact(qualified, run)
        with JOBS_LOCK:
            JOBS[run.run_id]["status"] = "done"
    except Exception as exc:
        with JOBS_LOCK:
            JOBS[run.run_id]["status"] = "error"
            JOBS[run.run_id]["error"] = str(exc)


def start_run(query: str) -> str:
    config = build_config(query)
    run = Run.start(config=config)
    with JOBS_LOCK:
        JOBS[run.run_id] = {"status": "running", "error": None}

    threading.Thread(target=run_pipeline_job, args=(run, config), daemon=True).start()
    return run.run_id


def get_run_status(run_id: str) -> dict[str, Any] | None:
    with JOBS_LOCK:
        job = JOBS.get(run_id)
    if job is None:
        return None

    funnel = {}
    metadata_file = RUNS_DIR / run_id / "metadata.json"
    if metadata_file.exists():
        funnel = json.loads(metadata_file.read_text()).get("funnel", {})

    return {"status": job["status"], "error": job.get("error"), "funnel": funnel}
