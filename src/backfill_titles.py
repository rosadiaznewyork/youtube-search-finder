import json
import time
from pathlib import Path
from urllib.parse import parse_qs, urlparse

import decodo
from finder.check_fit.retry import with_retry

ROOT = Path(__file__).resolve().parent.parent
RUNS_DIR = ROOT / "runs"

REQUEST_PACING_S = 2.0


def video_id_from(video_url: str) -> str | None:
    return parse_qs(urlparse(video_url).query).get("v", [None])[0]


def backfill_run(output_file: Path) -> int:
    leads = json.loads(output_file.read_text())
    updated = 0

    for lead in leads:
        if lead.get("video_title") or not lead.get("video_url"):
            continue
        video_id = video_id_from(lead["video_url"])
        if not video_id:
            continue

        print(f"  {lead['channel']}: fetching title for {lead['video_url']}")
        try:
            result = with_retry(lambda video_id=video_id: decodo.youtube_metadata(video_id))
            title = result["results"][0]["content"]["results"].get("title")
        except (decodo.DecodoError, KeyError, IndexError) as e:
            print(f"    failed: {e}")
            continue
        finally:
            time.sleep(REQUEST_PACING_S)

        if title:
            lead["video_title"] = title
            updated += 1

    if updated:
        output_file.write_text(json.dumps(leads, indent=2))
    return updated


def main() -> None:
    total = 0
    for run_dir in sorted(RUNS_DIR.iterdir()):
        output_file = run_dir / "output.json"
        if not output_file.exists():
            continue
        print(f"[{run_dir.name}]")
        total += backfill_run(output_file)

    print(f"\nbackfilled {total} video title(s)")


if __name__ == "__main__":
    main()
