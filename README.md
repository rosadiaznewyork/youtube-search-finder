## Setup

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt

cp .env.example .env
# then edit .env and set DECODO_API_KEY=<your key>
```

Get a key from your [Decodo dashboard](https://decodo.com/developers).
`.env` is gitignored, so it's safe to put the real key there.

## Configure

Edit `queries.json` — a flat list of search strings, each one run through
Google search looking for creator channels:

```json
[
  "\"my video editing process\" youtube",
  "\"how I edit my videos\" youtube channel"
]
```

## Run

```bash
.venv/bin/python src/main.py
```

This prints the candidate channels found and writes a trace to
`runs/<run_id>/metadata.json`. `runs/` is gitignored — each run gets its
own timestamped folder (e.g. `runs/2026-11-30_1007/`).

## Project layout

```
queries.json          search queries, fed to search()
src/
  main.py              entry point — runs the funnel stages that exist
  finder/              the leads-finder pipeline
    search.py           stage 1: Decodo /search -> candidate channel URLs
    run.py               Run: tracks funnel/request counts, writes the trace
    types.py              typed shapes for the trace and candidates
  decodo/              thin client for the Decodo Web Data API
    search.py / scrape.py / map.py / crawl.py   one file per endpoint
    client.py            shared HTTP/auth plumbing
    types.py             typed request options + response shapes
runs/<run_id>/         output of each run (gitignored)
  metadata.json          trace: funnel counts, request counts, timing
  output.json            final qualified leads (once findContact() exists)
```
