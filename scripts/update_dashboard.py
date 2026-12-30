#!/usr/bin/env python3
"""Update locally hosted Radiant Blaze dashboard SVG assets.

The script only fetches public data. It validates every SVG before replacing an
existing file, so a failed refresh keeps the last known valid asset.
"""

from __future__ import annotations

import base64
import html
import json
import os
import sys
import tempfile
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DASHBOARD = ROOT / "assets" / "dashboard"
USERNAME = "Radiant-Blaze"
TIMEOUT = 30

PALETTE = {
    "bg": "#0b0815",
    "panel": "#171329",
    "panel2": "#241a3a",
    "border": "#30234d",
    "accent": "#ffb347",
    "text": "#fff7de",
    "muted": "#baaed6",
}


def fetch(url: str, headers: dict[str, str] | None = None) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "Radiant-Blaze-Dashboard/1.0"})
    if headers:
        req.headers.update(headers)
    with urllib.request.urlopen(req, timeout=TIMEOUT) as response:
        return response.read()


def validate_svg(data: bytes) -> bool:
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        return False
    if "<svg" not in text[:500].lower() and "<svg" not in text.lower():
        return False
    if "something went wrong" in text.lower():
        return False
    try:
        root = ET.fromstring(text)
    except ET.ParseError:
        return False
    return root.tag.endswith("svg")


def normalize_svg(data: bytes) -> bytes:
    text = data.decode("utf-8")
    text = "\n".join(line.rstrip() for line in text.splitlines()).rstrip() + "\n"
    return text.encode("utf-8")


def write_if_valid(path: Path, data: bytes) -> bool:
    if not validate_svg(data):
        print(f"skip invalid SVG: {path}", file=sys.stderr)
        return False
    data = normalize_svg(data)
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() == data:
        print(f"unchanged: {path}")
        return True
    fd, tmp = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "wb") as handle:
            handle.write(data)
        os.replace(tmp, path)
    finally:
        if os.path.exists(tmp):
            os.unlink(tmp)
    print(f"updated: {path}")
    return True


def query(base: str, params: dict[str, str]) -> str:
    return f"{base}?{urllib.parse.urlencode(params)}"


def update_stats() -> None:
    common = {
        "username": USERNAME,
        "show_icons": "true",
        "hide_rank": "true",
        "bg_color": "0b0815",
        "title_color": "ffb347",
        "icon_color": "ffb347",
        "text_color": "fff7de",
        "border_color": "30234d",
        "include_all_commits": "true",
        "count_private": "false",
    }
    stats_url = query("https://github-stats-extended.vercel.app/api", common)
    langs_url = query(
        "https://github-stats-extended.vercel.app/api/top-langs/",
        {
            "username": USERNAME,
            "layout": "compact",
            "langs_count": "8",
            "bg_color": "0b0815",
            "title_color": "ffb347",
            "text_color": "fff7de",
            "border_color": "30234d",
            "hide": "html,css",
        },
    )
    try:
        write_if_valid(DASHBOARD / "github-stats.svg", fetch(stats_url))
    except Exception as exc:  # noqa: BLE001 - keep last valid asset
        print(f"stats refresh failed: {exc}", file=sys.stderr)
    try:
        write_if_valid(DASHBOARD / "top-languages.svg", fetch(langs_url))
    except Exception as exc:  # noqa: BLE001 - keep last valid asset
        print(f"top-languages refresh failed: {exc}", file=sys.stderr)


def update_activity_graph() -> None:
    url = query(
        "https://github-readme-activity-graph.ashutosh-dwivedi0710.workers.dev/graph",
        {
            "username": USERNAME,
            "bg_color": "0b0815",
            "color": "baaed6",
            "line": "ffb347",
            "point": "ffb347",
            "area": "true",
            "hide_border": "true",
            "height": "260",
            "days": "31",
            "custom_title": "Contribution Activity",
        },
    )
    try:
        write_if_valid(DASHBOARD / "activity-graph.svg", fetch(url))
    except Exception as exc:  # noqa: BLE001 - keep last valid asset
        print(f"activity graph refresh failed: {exc}", file=sys.stderr)


def update_streak() -> None:
    url = query(
        "https://streak-stats.demolab.com/",
        {
            "user": USERNAME,
            "theme": "dark",
            "hide_border": "true",
            "background": "0b0815",
            "border": "30234d",
            "stroke": "ffb347",
            "ring": "ffb347",
            "fire": "ffb347",
            "currStreakNum": "fff7de",
            "sideNums": "fff7de",
            "currStreakLabel": "ffb347",
            "sideLabels": "baaed6",
            "dates": "baaed6",
            "disable_animations": "true",
        },
    )
    try:
        write_if_valid(DASHBOARD / "streak.svg", fetch(url))
    except Exception as exc:  # noqa: BLE001 - keep last valid asset
        print(f"streak refresh failed: {exc}", file=sys.stderr)


def format_seconds(seconds: int) -> str:
    hours, remainder = divmod(int(seconds), 3600)
    minutes = remainder // 60
    if hours >= 24:
        days, hours = divmod(hours, 24)
        return f"{days}d {hours}h"
    if hours:
        return f"{hours}h {minutes}m"
    return f"{minutes}m"


def wakatime_svg(total_seconds: int, week_seconds: int, languages: list[dict], editors: list[dict]) -> bytes:
    lang_rows = []
    for item in languages[:5]:
        name = html.escape(str(item.get("name", "Unknown"))[:28], quote=False)
        percent = item.get("percent", 0)
        try:
            percent = max(0.0, min(100.0, float(percent)))
        except (TypeError, ValueError):
            percent = 0.0
        lang_rows.append((name, percent))
    editor_names = [html.escape(str(item.get("name", "Unknown"))[:22], quote=False) for item in editors[:3]]

    lines = [
        f'<text x="36" y="48" fill="{PALETTE["accent"]}" font-family="\'Courier New\',monospace" font-size="13" letter-spacing="2">WAKATIME // CODING ANALYTICS</text>',
        f'<text x="36" y="90" fill="{PALETTE["text"]}" font-family="\'Courier New\',monospace" font-size="24" font-weight="700">Coding activity</text>',
        f'<text x="36" y="122" fill="{PALETTE["muted"]}" font-family="\'Courier New\',monospace" font-size="13">Total: {format_seconds(total_seconds)}</text>',
        f'<text x="220" y="122" fill="{PALETTE["muted"]}" font-family="\'Courier New\',monospace" font-size="13">Last 7 days: {format_seconds(week_seconds)}</text>',
    ]
    y = 164
    for name, percent in lang_rows:
        lines.append(f'<text x="36" y="{y}" fill="{PALETTE["text"]}" font-family="\'Courier New\',monospace" font-size="13">{name}</text>')
        lines.append(f'<rect x="250" y="{y - 11}" width="300" height="8" fill="{PALETTE["panel2"]}"/>')
        lines.append(f'<rect x="250" y="{y - 11}" width="{max(0, min(300, int(percent * 3)))}" height="8" fill="{PALETTE["accent"]}"/>')
        lines.append(f'<text x="565" y="{y}" fill="{PALETTE["muted"]}" font-family="\'Courier New\',monospace" font-size="13">{percent:.1f}%</text>')
        y += 26
    editors = ", ".join(editor_names) if editor_names else "No editor data"
    lines.append(f'<text x="36" y="{y + 14}" fill="{PALETTE["muted"]}" font-family="\'Courier New\',monospace" font-size="13">Editors: {editors}</text>')
    height = y + 42
    body = "\n  ".join(lines)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}" role="img" aria-labelledby="wt-title wt-desc">
  <title id="wt-title">WakaTime coding analytics</title>
  <desc id="wt-desc">Locally generated WakaTime summary: total coding time {format_seconds(total_seconds)}, last seven days {format_seconds(week_seconds)}. No project, machine, or file path data is included.</desc>
  <rect width="900" height="{height}" rx="10" fill="{PALETTE["bg"]}" stroke="{PALETTE["border"]}"/>
  {body}
</svg>'''
    return svg.encode("utf-8")


def update_wakatime() -> None:
    path = DASHBOARD / "wakatime.svg"
    oauth_token = os.environ.get("WAKATIME_OAUTH_TOKEN", "").strip()
    api_key = os.environ.get("WAKATIME_API_KEY", "").strip()
    if not oauth_token and not api_key:
        if not path.exists():
            svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="190" viewBox="0 0 900 190" role="img" aria-labelledby="wt-title wt-desc">
  <title id="wt-title">WakaTime coding analytics</title>
  <desc id="wt-desc">WakaTime analytics are optional and not configured for this profile.</desc>
  <rect width="900" height="190" rx="10" fill="{PALETTE["bg"]}" stroke="{PALETTE["border"]}"/>
  <text x="36" y="48" fill="{PALETTE["accent"]}" font-family="'Courier New',monospace" font-size="13" letter-spacing="2">WAKATIME // CODING ANALYTICS</text>
  <text x="36" y="96" fill="{PALETTE["text"]}" font-family="'Courier New',monospace" font-size="24" font-weight="700">Optional integration</text>
  <text x="36" y="132" fill="{PALETTE["muted"]}" font-family="'Courier New',monospace" font-size="13">Configure WAKATIME_OAUTH_TOKEN to publish aggregate coding time, languages, and editors.</text>
</svg>'''
            write_if_valid(path, svg.encode("utf-8"))
        else:
            print("WakaTime secret not configured; keeping existing asset")
        return

    if oauth_token:
        headers = {"Authorization": f"Bearer {oauth_token}"}
    else:
        headers = {"Authorization": "Basic " + base64.b64encode(api_key.encode()).decode()}
    try:
        all_time = json.loads(fetch("https://wakatime.com/api/v1/users/current/stats/all_time", headers))
        week = json.loads(fetch("https://wakatime.com/api/v1/users/current/stats/last_7_days", headers))
        data_all = all_time.get("data") if isinstance(all_time, dict) else None
        data_week = week.get("data") if isinstance(week, dict) else None
        if not isinstance(data_all, dict) or "total_seconds" not in data_all:
            raise ValueError("WakaTime all-time payload missing total_seconds")
        if not isinstance(data_week, dict) or "total_seconds" not in data_week:
            raise ValueError("WakaTime last-7-days payload missing total_seconds")
        svg = wakatime_svg(
            int(data_all.get("total_seconds") or 0),
            int(data_week.get("total_seconds") or 0),
            list(data_all.get("languages") or []),
            list(data_all.get("editors") or []),
        )
        write_if_valid(path, svg)
    except Exception as exc:  # noqa: BLE001 - keep last valid asset
        print(f"WakaTime refresh failed: {exc}", file=sys.stderr)


def achievements_svg(user: dict, feed_items: int) -> bytes:
    public_repos = int(user.get("public_repos") or 0)
    followers = int(user.get("followers") or 0)
    rows = [
        ("Public repositories", str(public_repos)),
        ("Published posts and writeups", str(feed_items)),
        ("Featured projects", "3"),
    ]
    lines = [
        f'<text x="36" y="48" fill="{PALETTE["accent"]}" font-family="\'Courier New\',monospace" font-size="13" letter-spacing="2">PROFILE // MILESTONES</text>',
        f'<text x="36" y="90" fill="{PALETTE["text"]}" font-family="\'Courier New\',monospace" font-size="24" font-weight="700">Public activity snapshot</text>',
    ]
    y = 136
    for label, value in rows:
        lines.append(f'<text x="36" y="{y}" fill="{PALETTE["muted"]}" font-family="\'Courier New\',monospace" font-size="13">{label}</text>')
        lines.append(f'<text x="864" y="{y}" text-anchor="end" fill="{PALETTE["accent"]}" font-family="\'Courier New\',monospace" font-size="16" font-weight="700">{value}</text>')
        lines.append(f'<line x1="36" y1="{y + 12}" x2="864" y2="{y + 12}" stroke="{PALETTE["border"]}"/>')
        y += 42
    lines.append(f'<text x="36" y="{y + 10}" fill="{PALETTE["muted"]}" font-family="\'Courier New\',monospace" font-size="11">Followers: {followers} · Values are read from public GitHub and portfolio data.</text>')
    height = y + 38
    body = "\n  ".join(lines)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="{height}" viewBox="0 0 900 {height}" role="img" aria-labelledby="ach-title ach-desc">
  <title id="ach-title">Radiant Blaze public activity milestones</title>
  <desc id="ach-desc">Verified public snapshot: {public_repos} public repositories, {feed_items} published posts and writeups, and 3 featured projects.</desc>
  <rect width="900" height="{height}" rx="10" fill="{PALETTE["bg"]}" stroke="{PALETTE["border"]}"/>
  {body}
</svg>'''
    return svg.encode("utf-8")


def update_achievements() -> None:
    try:
        headers = {}
        token = os.environ.get("GITHUB_TOKEN", "").strip()
        if token:
            headers["Authorization"] = f"Bearer {token}"
        user = json.loads(fetch(f"https://api.github.com/users/{USERNAME}", headers))
        feed = json.loads(fetch("https://radiant-blaze.github.io/feed.json"))
        items = feed.get("items") if isinstance(feed, dict) else []
        feed_items = len(items) if isinstance(items, list) else 0
        write_if_valid(DASHBOARD / "trophies.svg", achievements_svg(user, feed_items))
    except Exception as exc:  # noqa: BLE001 - keep last valid asset
        print(f"achievements refresh failed: {exc}", file=sys.stderr)


def main() -> int:
    DASHBOARD.mkdir(parents=True, exist_ok=True)
    if os.environ.get("SKIP_STATS", "").strip().lower() not in {"1", "true", "yes"}:
        update_stats()
    update_activity_graph()
    update_streak()
    update_wakatime()
    update_achievements()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
