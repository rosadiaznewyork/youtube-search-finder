import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

from .types import Funnel, Lead, Metadata, Requests

ROOT = Path(__file__).resolve().parents[2]
RUNS_DIR = ROOT / "runs"


def _empty_funnel() -> Funnel:
    return {"queries": 0, "videos_found": 0, "channels": 0, "qualified": 0, "with_email": 0}


def _empty_requests() -> Requests:
    return {"search": 0, "scrape": 0, "map": 0, "crawl": 0}


@dataclass
class Run:
    run_id: str
    dir: Path
    started_at: datetime
    config: Any
    requests: Requests = field(default_factory=_empty_requests)
    funnel: Funnel = field(default_factory=_empty_funnel)
    leads: dict[str, Lead] = field(default_factory=dict)

    @classmethod
    def start(cls, config: Any) -> "Run":
        started_at = datetime.now()
        run_id = started_at.strftime("%Y-%m-%d_%H%M")
        run_dir = RUNS_DIR / run_id
        run_dir.mkdir(parents=True, exist_ok=True)
        return cls(run_id=run_id, dir=run_dir, started_at=started_at, config=config)

    def record_request(self, kind: str, count: int = 1) -> None:
        self.requests[kind] = self.requests.get(kind, 0) + count

    def to_metadata(self) -> Metadata:
        duration_s = round((datetime.now() - self.started_at).total_seconds())
        return {
            "run_id": self.run_id,
            "started_at": self.started_at.isoformat(timespec="seconds"),
            "duration_s": duration_s,
            "config": self.config,
            "funnel": self.funnel,
            "requests": self.requests,
            "leads": self.leads,
        }

    def save_metadata(self) -> None:
        (self.dir / "metadata.json").write_text(json.dumps(self.to_metadata(), indent=2))

    def save_output(self, leads: list[Any]) -> None:
        # Call only once the full funnel has produced the qualified-leads list.
        (self.dir / "output.json").write_text(json.dumps(leads, indent=2))
        self.save_metadata()
