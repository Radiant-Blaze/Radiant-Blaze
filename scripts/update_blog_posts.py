#!/usr/bin/env python3
"""Refresh the Radiant Blaze writing list from public feeds.

The README owns the markers; this script only replaces the content between
WRITING-LIST markers. On feed failure, the existing README is left untouched.
"""

from __future__ import annotations

import html
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
FEEDS = (
    "https://radiant-blaze.github.io/feed.json",
    "https://radiant-blaze.github.io/rss.xml",
)
START = "<!-- WRITING-LIST:START -->"
END = "<!-- WRITING-LIST:END -->"
MAX_ITEMS = 4
TIMEOUT = 30


def fetch(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Radiant-Blaze-Profile/1.0"})
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        return response.read()


def json_items(data: bytes) -> list[dict]:
    payload = json.loads(data.decode("utf-8"))
    items = payload.get("items", []) if isinstance(payload, dict) else []
    out = []
    for item in items:
        if not isinstance(item, dict):
            continue
        title = str(item.get("title") or "").strip()
        url = str(item.get("url") or "").strip()
        date = str(item.get("date_published") or item.get("date_modified") or "").strip()
        if title and url:
            out.append({"title": title, "url": url, "date": date[:10]})
    return out


def rss_items(data: bytes) -> list[dict]:
    import xml.etree.ElementTree as ET

    root = ET.fromstring(data)
    out = []
    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        date = (item.findtext("pubDate") or "").strip()
        if title and link:
            out.append({"title": title, "url": link, "date": date[:16]})
    return out


def load_items() -> list[dict]:
    for feed in FEEDS:
        try:
            data = fetch(feed)
            items = json_items(data) if feed.endswith(".json") else rss_items(data)
            if items:
                return items
        except Exception as exc:  # noqa: BLE001 - fall back to next feed
            print(f"feed unavailable: {feed}: {exc}", file=sys.stderr)
    return []


def render(items: list[dict]) -> str:
    lines = []
    seen: set[str] = set()
    for item in items:
        url = item["url"]
        if url in seen:
            continue
        seen.add(url)
        title = html.escape(item["title"], quote=False)
        date = html.escape(item["date"], quote=False)
        lines.append(f"- [{title}]({url})" + (f" · `{date}`" if date else ""))
        if len(lines) >= MAX_ITEMS:
            break
    return "\n".join(lines)


def main() -> int:
    items = load_items()
    if not items:
        print("no feed items; README unchanged", file=sys.stderr)
        return 1
    text = README.read_text(encoding="utf-8")
    if START not in text or END not in text:
        print("WRITING-LIST markers missing; README unchanged", file=sys.stderr)
        return 1
    new = render(items)
    updated = re.sub(
        re.escape(START) + r".*?" + re.escape(END),
        START + "\n" + new + "\n" + END,
        text,
        flags=re.S,
    )
    if updated != text:
        README.write_text(updated, encoding="utf-8", newline="")
        print("updated README writing list")
    else:
        print("README writing list unchanged")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
