# Refreshing the Spring Revolution Foreign Affairs Monitor

The page (`index.html`) is static. It reads two files published beside it:

- `data/feed.json` — the merged, de-duplicated item list (rebuilt on every refresh)
- `tools/sources.json` — the source directory and feed URLs (edit to add or drop a source)
- `data/diplomacy.json` — the curated 2021–2026 event log, country positions and trend readings behind the
  "Since 2021" tab; generated from `tools/diplomacy_data.py` (edit that file, run it, republish the JSON)

Classification into themes and actors happens in the page's own JavaScript, so the
feed file only needs raw items.

## Automation (from v1.3)

- Daily: GitHub Action `Refresh live wire` fetches the feeds with `tools/fetch_feeds.py`, rebuilds
  `data/feed.json` and commits it. Sources that fail on a given day keep their earlier items.
- Weekly: a scheduled Claude task refreshes the analysis (log entries, positions, trends, calendar, Burmese)
  and opens a pull request for review. Merge it to publish.

## Manual procedure (run from a Claude session that can use WebFetch and the Artifact tool)

1. Read the artifact (`Artifact` action `read`, then `read` with `path: tools/sources.json`,
   `path: tools/build_feed.py`).
2. For every source whose `feed` is not null, call `WebFetch` on the feed URL with this prompt
   (for `filter: true` sources, add "that mentions Myanmar, Burma, Rohingya, junta, ASEAN or Min Aung Hlaing"):

   > List every item in this RSS feed as JSON lines:
   > {"title":..., "link":..., "date":..., "summary": first 200 chars of description}.
   > Output only JSON lines. If none, output NONE. If this is not a feed, output NOTFEED.

   Save the JSON lines to `raw/<source id>.jsonl`. A failed or blocked fetch gets an empty file.
   Some sites refuse fetches intermittently; do not retry more than once.
3. Run `python3 tools/build_feed.py raw data/feed.json`. It rewrites each link's hostname to the
   source's canonical host (the fetcher sometimes misspells domains), normalises dates, drops
   off-topic items from filtered sources, de-duplicates, and keeps 45 days.
4. Publish `data/feed.json` to the artifact URL with the `files` parameter. Leave every other file
   out of the call so it is kept as is.

## Sources that cannot be fetched (as of September 2026)

Reuters, AP, Nikkei Asia, The Diplomat, Bangkok Post, BBC, Guardian, Mizzima, BNI, UN News,
ReliefWeb, OHCHR, Justice For Myanmar, Fortify Rights and Google News RSS all refuse automated
readers (403, robots.txt, geo-block or paywall). They are listed in the directory as "monitor by hand".
Re-test them occasionally; move any that start working into the fetched list by giving them a `feed` URL.
