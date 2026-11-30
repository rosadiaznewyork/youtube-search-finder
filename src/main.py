import json
from pathlib import Path

from finder import Run, search

ROOT = Path(__file__).resolve().parent.parent
QUERIES_FILE = ROOT / "queries.json"


def main() -> None:
    queries = json.loads(QUERIES_FILE.read_text())
    run = Run.start(config=queries)

    candidates = search(queries, run)

    print(f"[{run.run_id}] found {len(candidates)} candidate channel(s):")
    for candidate in candidates:
        print(f"  - {candidate['url']}  (via: {candidate['found_by']})")
    print(f"trace written to runs/{run.run_id}/metadata.json")


if __name__ == "__main__":
    main()
