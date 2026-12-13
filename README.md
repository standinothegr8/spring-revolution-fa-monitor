# Spring Revolution Foreign Affairs Monitor

A public tracker of how the world has responded to Myanmar's post-coup crisis since February 2021:
a live wire of vetted Myanmar and international reporting, four data stories with maps (the junta chief's
travel, where capitals stand, sanctions versus summits, the border), a curated 2021–2026 milestone log,
country positions, and a forward outlook (calendar, actor profiles, scenarios, federalism notes).
English and Burmese; light and dark. By Stan · v1.0.

## Structure

- `index.html` — the whole page (HTML, CSS, JS). Loads D3 and TopoJSON from cdnjs.
- `data/feed.json` — live wire items (rebuilt on each refresh)
- `data/diplomacy.json` — milestone log, positions, trends, map geography (from `tools/diplomacy_data.py`)
- `data/workshop.json` — outlook content: calendar, actor profiles, scenarios, federalism, glossary (from `tools/workshop_data.py`)
- `data/i18n-my.json` — Burmese translations (from `tools/i18n_my.py`)
- `data/world-110m.json`, `data/asia-50m.json` — basemaps (world-atlas, simplified)
- `tools/sources.json` — source directory and feed URLs
- `tools/fetch_feeds.py` — fetches every feed into `raw/` (standard library; used by the daily Action)
- `tools/build_feed.py` — merges `raw/<source>.jsonl` pulls into `data/feed.json`
- `tools/REFRESH.md` — refresh procedure

## Deploy

Static site; no build step. On Vercel, import the repository and deploy with the default settings
(framework: Other, output directory: repository root). `index.html#burmese` opens in Burmese.

## Refreshing the feed

Automatic: `.github/workflows/refresh-feed.yml` runs daily (and on demand from the Actions tab). It runs
`tools/fetch_feeds.py` and `tools/build_feed.py` and commits `data/feed.json` when it changes; Vercel redeploys on
the push. A weekly Claude task drafts new log entries, profile updates and Burmese translations as a pull request.

Manual: 
From a machine with open internet, fetch each `feed` URL in `tools/sources.json`, write one JSON object per
item to `raw/<id>.jsonl` (`{"title","link","date","summary"}`), then run
`python3 tools/build_feed.py raw data/feed.json` and commit `data/feed.json`.

## Editing the analysis

Edit `tools/diplomacy_data.py` (events, positions, trends, map pins and their stability levels),
`tools/workshop_data.py` (outlook) or `tools/i18n_my.py` (Burmese), run the script, and commit the
regenerated JSON in `data/`.
