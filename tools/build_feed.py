#!/usr/bin/env python3
"""Merge raw per-source JSONL files into data/feed.json for the
Spring Revolution Foreign Affairs Monitor.

Usage:  python3 tools/build_feed.py  [raw_dir] [out_file]

Each raw file is named <source id>.jsonl (ids from tools/sources.json)
and holds one JSON object per line: {title, link, date, summary}.
The script:
  * rewrites every link's hostname to the source's canonical host
    (the items are transcribed by a language model, which sometimes
    misspells hostnames);
  * normalises dates to ISO-8601 UTC;
  * drops items from 'filter: true' sources that do not mention Myanmar;
  * de-duplicates by link, then by near-identical title;
  * keeps the last 45 days;
  * records which sources were fetched and how many items each gave.
"""
import json, re, sys, os, hashlib
from datetime import datetime, timezone, timedelta
from email.utils import parsedate_to_datetime
from urllib.parse import urlsplit, urlunsplit

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "..", "raw")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "..", "data", "feed.json")

with open(os.path.join(HERE, "sources.json")) as f:
    SOURCES = {s["id"]: s for s in json.load(f)["sources"]}

MYANMAR = re.compile(r"\b(myanmar|burma|burmese|rohingya|junta|min aung hlaing|naypyi?daw|rakhine|arakan|kachin|karen|kayin|karenni|shan state|sagaing|nug\b|national unity government|five-point consensus|tatmadaw)", re.I)

def parse_date(s):
    if not s:
        return None
    s = s.strip()
    for fn in (parsedate_to_datetime, datetime.fromisoformat):
        try:
            d = fn(s)
            if d.tzinfo is None:
                d = d.replace(tzinfo=timezone.utc)
            return d.astimezone(timezone.utc)
        except Exception:
            pass
    m = re.match(r"(\d{4})-(\d{2})-(\d{2})", s)
    if m:
        return datetime(int(m[1]), int(m[2]), int(m[3]), tzinfo=timezone.utc)
    return None

def fix_link(link, host):
    try:
        p = urlsplit(link.strip())
        if not p.scheme:
            p = urlsplit("https://" + link.strip())
        # drop tracking query strings from feeds
        return urlunsplit(("https", host, p.path, "", ""))
    except Exception:
        return "https://" + host

def norm_title(t):
    return re.sub(r"[^a-z0-9]+", " ", t.lower()).strip()

items, seen_links, seen_titles = [], set(), set()
fetched = []
now = datetime.now(timezone.utc)
cutoff = now - timedelta(days=45)

for fname in sorted(os.listdir(RAW)):
    if not fname.endswith(".jsonl"):
        continue
    sid = fname[:-6]
    src = SOURCES.get(sid)
    if not src:
        print("skip unknown source", sid, file=sys.stderr)
        continue
    count = 0
    with open(os.path.join(RAW, fname)) as f:
        for line in f:
            line = line.strip().rstrip(",")
            if not line or line.startswith("```"):
                continue
            try:
                it = json.loads(line)
            except json.JSONDecodeError:
                continue
            title = (it.get("title") or "").strip()
            if not title or len(title) < 8:
                continue
            text = title + " " + (it.get("summary") or "")
            if src.get("filter") and not MYANMAR.search(text):
                continue
            d = parse_date(it.get("date"))
            if d and d < cutoff:
                continue
            link = fix_link(it.get("link") or src["home"], src["host"])
            nt = norm_title(title)
            if link in seen_links or nt in seen_titles:
                continue
            seen_links.add(link); seen_titles.add(nt)
            items.append({
                "id": hashlib.sha1(link.encode()).hexdigest()[:10],
                "title": title,
                "link": link,
                "date": d.isoformat().replace("+00:00", "Z") if d else None,
                "summary": (it.get("summary") or "").strip()[:320],
                "source": sid,
            })
            count += 1
    fetched.append({"id": sid, "items": count})

items.sort(key=lambda x: x["date"] or "", reverse=True)

out = {
    "generated_at": now.isoformat(timespec="seconds").replace("+00:00", "Z"),
    "fetched": fetched,
    "items": items,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with open(OUT, "w") as f:
    json.dump(out, f, ensure_ascii=False, indent=1)
print(f"{len(items)} items from {len(fetched)} sources -> {OUT}")
