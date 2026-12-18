import json
from typing import Any

from web.paths import RUNS_DIR


def load_leads() -> list[dict[str, Any]]:
    by_url: dict[str, dict[str, Any]] = {}

    for run_dir in sorted(RUNS_DIR.iterdir()) if RUNS_DIR.exists() else []:
        output_file = run_dir / "output.json"
        metadata_file = run_dir / "metadata.json"
        if not output_file.exists() or not metadata_file.exists():
            continue

        output = json.loads(output_file.read_text())
        metadata = json.loads(metadata_file.read_text())
        segment = metadata.get("config", {}).get("segment", "")
        run_leads_meta = metadata.get("leads", {})

        for lead in output:
            extra = run_leads_meta.get(lead["url"], {})
            by_url[lead["url"]] = {
                **lead,
                "video_title": lead.get("video_title"),
                "segment": segment,
                "run_id": metadata.get("run_id", run_dir.name),
                "found_by": extra.get("found_by", ""),
                "email_source": extra.get("email_source") or "",
            }

    return list(by_url.values())


def filter_leads(leads: list[dict[str, Any]], q: str, min_subs: int | None, max_subs: int | None) -> list[dict[str, Any]]:
    if q:
        leads = [
            lead
            for lead in leads
            if q in lead["channel"].lower()
            or q in lead.get("segment", "").lower()
            or q in lead.get("found_by", "").lower()
        ]
    if min_subs is not None:
        leads = [lead for lead in leads if lead["subs"] >= min_subs]
    if max_subs is not None:
        leads = [lead for lead in leads if lead["subs"] <= max_subs]
    return leads
