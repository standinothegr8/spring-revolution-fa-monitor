#!/usr/bin/env python3
"""Fetch every RSS/Atom feed in tools/sources.json into raw/<id>.jsonl,
ready for tools/build_feed.py. Standard library only, for GitHub Actions.

Usage:  python3 tools/fetch_feeds.py [raw_dir]

Also copies the items already in data/feed.json into the raw files, so the
rebuilt feed keeps its 45-day history even when a source fails on a given day.
"""
import json, os, re, sys, html
import urllib.request
import xml.etree.ElementTree as ET

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
RAW = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "raw")
UA = "Mozilla/5.0 (compatible; SpringRevolutionFAMonitor/1.3; +https://github.com/standinothegr8/spring-revolution-fa-monitor)"

def text(el):
    return (el.text or "").strip() if el is not None else ""

def clean(s):
    s = re.sub(r"<[^>]+>", " ", html.unescape(s or ""))
    return re.sub(r"\s+", " ", s).strip()[:200]

def parse(data):
    root = ET.fromstring(data)
    out = []
    for it in root.iter():
        tag = it.tag.split("}")[-1]
        if tag not in ("item", "entry"):
            continue
        get = lambda name: next((c for c in it if c.tag.split("}")[-1] == name), None)
        link_el = get("link")
        link = text(link_el) or (link_el.get("href") if link_el is not None else "")
        date = text(get("pubDate")) or text(get("published")) or text(get("updated")) or text(get("date"))
        desc = text(get("description")) or text(get("summary")) or text(get("content"))
        out.append({"title": clean(text(get("title")))[:300], "link": link, "date": date, "summary": clean(desc)})
    return out

def main():
    os.makedirs(RAW, exist_ok=True)
    sources = json.load(open(os.path.join(HERE, "sources.json")))["sources"]
    try:
        old = json.load(open(os.path.join(ROOT, "data", "feed.json")))["items"]
    except Exception:
        old = []
    for s in sources:
        if not s.get("feed"):
            continue
        items = []
        try:
            req = urllib.request.Request(s["feed"], headers={"User-Agent": UA, "Accept": "application/rss+xml, application/xml, text/xml, */*"})
            with urllib.request.urlopen(req, timeout=30) as r:
                items = parse(r.read())
            print(f"{s['id']}: {len(items)} items")
        except Exception as e:
            print(f"{s['id']}: failed ({e.__class__.__name__}: {e})", file=sys.stderr)
        with open(os.path.join(RAW, s["id"] + ".jsonl"), "w") as f:
            for it in items:
                f.write(json.dumps(it, ensure_ascii=False) + "\n")
            for it in old:
                if it.get("source") == s["id"]:
                    f.write(json.dumps({k: it.get(k) for k in ("title", "link", "date", "summary")}, ensure_ascii=False) + "\n")

if __name__ == "__main__":
    main()
