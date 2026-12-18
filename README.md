# YouTube Leads Finder

Finds YouTube channels that match a niche you describe, checks whether
they're actually a good fit (subscriber count, upload recency, keywords),
then digs up a contact email for each one. Results get written to disk and
you can browse them in a simple local web UI.

It works by searching Google (via the [Decodo](https://decodo.com) web data
API) for phrases people say in videos — things like `"i built this in a
weekend"` — scoped to `site:youtube.com/watch`, then following each result
back to the channel and checking if it fits your criteria.

## 1. Prerequisites

- **Python 3.11 or newer.** Check yours with `python3 --version`.
- **A Decodo API key.** This is what actually pays for and performs the
  Google searches and YouTube scrapes — the finder doesn't work without
  one. Grab a key from your [Decodo dashboard](https://decodo.com/developers).

  🔗 [Try Decodo's Web Data API free](https://decodo.com?utm_medium=influencer&utm_source=Gauri+diaz&promoter_id=16032364&fpr=gauri-a360ee) — up to 10,000 requests/month, no card needed.
  💸 Upgrading later? Use code `SCALE10` for 10% off.

## 2. Set up the project

Clone the repo, then from inside it, run:

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
```

This creates an isolated Python environment in `.venv/` and installs the
three packages this project needs (`requests`, `python-dotenv`, `flask`).

Now create your local env file and drop your API key in it:

```bash
cp .env.example .env
```

Open `.env` in any text editor — it'll look like this:

```
DECODO_API_KEY=
```

Paste your key after the `=` (no quotes needed), so it looks like:

```
DECODO_API_KEY=abc123yourrealkeyhere
```

Save the file. `.env` is already in `.gitignore`, so your key will never
get committed or pushed — it's safe to put the real value in there.

## 3. Tell it what to search for

Open `queries.json` in the project root. This is the one file you edit to
point the finder at a different niche. Here's what ships by default:

```json
{
  "segment": "indie_builders",
  "site": "site:youtube.com/watch",
  "formats": [
    "\"built this solo\"",
    "\"i built this in a weekend\"",
    "\"indie hacker journey\"",
    "\"build in public\"",
    "\"i built a saas\"",
    "\"solo founder\""
  ],
  "exclude": ["podcast", "reaction", "live", "shorts"],
  "filters": {
    "min_subs": 500,
    "max_subs": 1500000
  },
  "max_queries": 10,
  "max_qualified": 10
}
```

What each field means:

| Field | What it does |
|---|---|
| `segment` | A short label for this batch of leads — shows up in the UI and the output files. |
| `formats` | The exact phrases to search for. Each one becomes its own Google search, so keep quotes around multi-word phrases to search for them exactly. |
| `tools` *(optional)* | A list of tool/product names (e.g. `"figma"`, `"notion"`) to cross with every format — if set, you get one search per format-tool combination instead of just one per format. |
| `site` | Restricts results to YouTube video pages. You generally shouldn't need to change this. |
| `exclude` | Words that, if present, rule a result out (podcasts, reactions, etc.) |
| `filters.min_subs` / `max_subs` | Only keep channels whose subscriber count falls in this range. |
| `filters.max_days_since_upload` *(optional)* | Only keep channels whose most recent video is this many days old or newer. |
| `max_queries` *(optional)* | Caps how many of the generated searches actually run — useful while testing, since every search spends Decodo credits. |
| `max_qualified` *(optional)* | Stops once this many channels have qualified, instead of checking every single candidate. |

Start with small values for `max_queries` and `max_qualified` the first
time you run this, just to make sure everything's wired up correctly
before spending a lot of API credits on a full run.

## 4. Run it

```bash
.venv/bin/python src/main.py
```

You'll see progress printed to the terminal as it works through three
stages:

1. **Search** — runs your `formats` (× `tools`, if any) through Google,
   scoped to YouTube, and collects candidate video/channel URLs.
2. **Check fit** — resolves each candidate to a channel, scrapes its
   stats, and keeps only the ones that pass your filters.
3. **Find contact** — looks for an email in the channel's own description
   first, then falls back to crawling the channel's linked website.

When it finishes, you'll get a summary like:

```
[2026-01-15_1430] found 42 candidate(s)
18 unique channel(s), 7 qualified
4 lead(s) with an email:
  - Some Channel  hello@example.com  (12000 subs)  found via https://youtube.com/watch?v=...
output written to runs/2026-01-15_1430/output.json
```

Every run creates a timestamped folder under `runs/` (which is gitignored
— these are your personal results, not part of the repo) containing:

- **`output.json`** — the final list of leads: channel name, URL,
  subscriber count, email, and the video that surfaced them.
- **`metadata.json`** — a trace of the run: how many requests each stage
  made, timing, and per-lead detail like which search phrase found it.

You can run this as many times as you like with different `queries.json`
configs — each run's results are kept separately and merged together when
you browse them (next step).

## 5. Browse your leads in the UI

```bash
.venv/bin/python src/web/server.py
```

Then open **http://127.0.0.1:5050** in your browser.

This serves a YouTube-styled page over every lead you've collected across
all your runs in `runs/`, deduplicated by channel (if the same channel
turns up in two runs, the most recent one wins). You can:

- **Search** by channel name, segment, or the phrase that found it.
- **Filter** by subscriber count using the "Subscribers" chip.
- **Switch between Videos and Channels view** using the toggle.
- **Click "Run live search"** to kick off a new search right from the
  browser — type a phrase (or several, comma-separated) into the search
  box first, then click the button. This runs the same three-stage
  pipeline in the background and the page will update automatically once
  it's done. Note this spends real Decodo credits, same as step 4.

This page is otherwise read-only — browsing and filtering never spends
API credits, only the "Run live search" button does.

## Project layout

```
queries.json             your search config — edit this to change niches
requirements.txt         Python dependencies
.env                     your Decodo API key (gitignored, not committed)

src/
  main.py                 entry point — runs the full pipeline once, from the terminal

  finder/                 the leads-finding pipeline itself
    run.py                  Run: tracks progress and writes runs/<id>/*.json
    types.py                shared typed shapes (configs, leads, trace data)
    search/                  stage 1: queries.json -> Google search -> candidate URLs
    check_fit/               stage 2: resolve to channels, scrape stats, apply filters
    find_contact/            stage 3: find an email in the bio, or crawl the linked site

  decodo/                 a small client for the Decodo web data API
    client.py               shared HTTP + auth logic
    search.py / scrape.py / map.py / crawl.py   one file per API endpoint
    types/                   typed request options + response shapes, one file per endpoint

  web/                    the local browsing UI (read-only + the live-search button)
    server.py                starts the Flask app
    routes.py                the actual /api/* and / endpoints
    leads.py                 merges runs/*/output.json into one deduped list
    live_run.py              kicks off and tracks a "Run live search" job
    static/
      index.html              page markup
      css/                    one stylesheet per section of the page
      js/                     one script per concern (search, cards, live run, etc.)

  backfill_titles.py      one-off helper: fills in missing video titles on old runs/*/output.json

runs/<run_id>/           output of each run (gitignored — these are yours, not committed)
  output.json              the leads from that run
  metadata.json            trace: request counts, timing, which query found each lead
```
