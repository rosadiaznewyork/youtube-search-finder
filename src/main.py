import json
from pathlib import Path

from finder import Run, check_fit, search

ROOT = Path(__file__).resolve().parent.parent
QUERIES_FILE = ROOT / "queries.json"


def main() -> None:
    config = json.loads(QUERIES_FILE.read_text())
    run = Run.start(config=config)

    candidates = search(config, run)
    print(f"[{run.run_id}] found {len(candidates)} candidate(s)")

    qualified = check_fit(candidates, config, run)
    print(f"{run.funnel['channels']} unique channel(s), {len(qualified)} qualified:")
    for channel in qualified:
        print(f"  - {channel['name']}  {channel['url']}  ({channel['subscriber_count']} subs)")

    print(f"trace written to runs/{run.run_id}/metadata.json")


if __name__ == "__main__":
    main()
