import json
from pathlib import Path

from finder import Run, check_fit, find_contact, search

ROOT = Path(__file__).resolve().parent.parent
QUERIES_FILE = ROOT / "queries.json"


def main() -> None:
    config = json.loads(QUERIES_FILE.read_text())
    run = Run.start(config=config)

    candidates = search(config, run)
    print(f"[{run.run_id}] found {len(candidates)} candidate(s)")

    qualified = check_fit(candidates, config, run)
    print(f"{run.funnel['channels']} unique channel(s), {len(qualified)} qualified")

    leads = find_contact(qualified, run)
    print(f"{len(leads)} lead(s) with an email:")
    for lead in leads:
        print(f"  - {lead['channel']}  {lead['email']}  ({lead['subs']} subs)  found via {lead['video_url']}")

    print(f"output written to runs/{run.run_id}/output.json")


if __name__ == "__main__":
    main()
