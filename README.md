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

Edit `queries.json` — one segment config, crossed into Google queries
(`formats` x `tools`, scoped by `site` and `exclude`), plus the filters
`checkFit()` applies:

```json
{
  "segment": "editing_creators",
  "site": "site:youtube.com/watch",
  "formats": ["\"how I edit\"", "\"editing workflow\""],
  "tools": ["\"final cut pro\"", "\"premiere pro\""],
  "exclude": ["podcast", "reaction", "live", "shorts"],
  "filters": { "min_subs": 1000, "max_subs": 200000, "max_days_since_upload": 30 }
}
```

## Run

```bash
.venv/bin/python src/main.py
```

This runs the full funnel — `search()` -> `checkFit()` -> `findContact()` —
and prints the resulting leads. `runs/<run_id>/metadata.json` (a trace:
funnel/request counts, timing, found_by/email_source per lead) is written
after every stage; `runs/<run_id>/output.json` (the final leads, with
emails) is written once at the end. `runs/` is gitignored.

## Project layout

```
queries.json          segment config, fed to search() + checkFit()
src/
  main.py              entry point — runs the full funnel
  finder/              the leads-finder pipeline
    run.py               Run: tracks funnel/request counts, writes the trace + output
    types.py             typed shapes for the trace, candidates, leads
    search/              stage 1: queries.json -> Decodo /search -> candidate channel URLs
    check_fit/            stage 2: resolve to channels, scrape, filter by subs/niche/recency
    find_contact/          stage 3: email from description, else Decodo map+crawl a linked site
  decodo/              thin client for the Decodo Web Data API
    search.py / scrape.py / map.py / crawl.py   one file per endpoint
    client.py            shared HTTP/auth plumbing
    types.py             typed request options + response shapes
runs/<run_id>/         output of each run (gitignored)
  metadata.json          trace: funnel counts, request counts, timing, leads
  output.json            final leads: channel, url, subs, email
```
