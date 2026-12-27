#!/usr/bin/env python3
"""Generate a self-hosted dark-mode Star History SVG chart (zero third-party deps).

Usage:
    python3 scripts/generate_star_history.py --repo Gald3r-Labs/gald3r \
        --output assets/star-history.svg --milestones assets/star-milestones.json

When the existing SVG already carries the same ``data-key`` comment (same star
count, latest star timestamp, and milestones digest), the file is left untouched
so scheduled GitHub Actions runs produce zero noise commits on quiet days.
"""
from __future__ import annotations

import argparse
from datetime import datetime, timedelta, timezone
import hashlib
import html
import json
import math
import os
from pathlib import Path
import re
import sys
import urllib.error
import urllib.request

SVG_WIDTH = 860
SVG_HEIGHT = 420
PAD_LEFT = 64
PAD_RIGHT = 68
PAD_TOP = 92
PAD_BOTTOM = 68
PLOT_W = SVG_WIDTH - PAD_LEFT - PAD_RIGHT
PLOT_H = SVG_HEIGHT - PAD_TOP - PAD_BOTTOM

DATA_KEY_RE = re.compile(r"<!--\s*star-history-data-key:\s*([a-f0-9]{16,64})\s*-->")


def format_count(n: int) -> str:
    if n >= 1_000_000:
        return f"{n / 1_000_000:.1f}M".replace(".0M", "M")
    if n >= 1_000:
        return f"{n / 1_000:.1f}K".replace(".0K", "K")
    return str(n)


def parse_iso_utc(raw: str) -> datetime:
    text = raw.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    dt = datetime.fromisoformat(text)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return dt.astimezone(timezone.utc)


def compute_nice_max(max_val: int) -> int:
    if max_val <= 5:
        return 5
    if max_val <= 10:
        return 10
    if max_val <= 20:
        return 20
    magnitude = 10 ** int(math.floor(math.log10(max_val)))
    scaled = max_val / magnitude
    for step in (1, 1.5, 2, 2.5, 4, 5, 8, 10):
        candidate = int(math.ceil(step * magnitude))
        if candidate >= max_val:
            return candidate
    return int(math.ceil(scaled) * magnitude)


def fetch_stargazer_timestamps(repo: str, token: str | None = None) -> list[datetime]:
    timestamps: list[datetime] = []
    page = 1
    while True:
        url = f"https://api.github.com/repos/{repo}/stargazers?per_page=100&page={page}"
        headers = {
            "Accept": "application/vnd.github.star+json",
            "User-Agent": "gald3r-star-history/1.0",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        if token:
            headers["Authorization"] = f"Bearer {token}"
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                batch = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            raise RuntimeError(f"GitHub API HTTP {exc.code} while fetching {repo} stargazers page {page}") from exc
        if not batch:
            break
        for entry in batch:
            starred_at = entry.get("starred_at")
            if starred_at:
                timestamps.append(parse_iso_utc(starred_at))
        if len(batch) < 100:
            break
        page += 1
    timestamps.sort()
    return timestamps


def load_milestones(path: Path | None) -> list[dict]:
    if path is None or not path.exists():
        return []
    raw = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(raw, list):
        raise ValueError("milestones JSON must be a list of objects")
    items: list[dict] = []
    for entry in raw:
        if not isinstance(entry, dict) or not entry.get("date") or not entry.get("label"):
            raise ValueError("each milestone requires 'date' (YYYY-MM-DD) and 'label'")
        date_str = str(entry["date"]).strip()
        dt = parse_iso_utc(f"{date_str}T12:00:00Z") if len(date_str) == 10 else parse_iso_utc(date_str)
        items.append({
            "date": dt,
            "label": str(entry["label"]).strip(),
            "sub": str(entry.get("sub") or dt.strftime("%b %-d")).strip(),
        })
    items.sort(key=lambda item: item["date"])
    return items


def compute_data_key(timestamps: list[datetime], milestones: list[dict]) -> str:
    payload = {
        "count": len(timestamps),
        "latest": timestamps[-1].isoformat() if timestamps else "",
        "milestones": [
            {"d": m["date"].date().isoformat(), "l": m["label"], "s": m["sub"]}
            for m in milestones
        ],
    }
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(encoded).hexdigest()[:24]


def _month_ticks(start: datetime, end: datetime) -> list[datetime]:
    ticks: list[datetime] = []
    cur = datetime(start.year, start.month, 1, tzinfo=timezone.utc)
    if cur < start:
        month = cur.month + 1
        year = cur.year + (month - 1) // 12
        month = ((month - 1) % 12) + 1
        cur = datetime(year, month, 1, tzinfo=timezone.utc)
    while cur <= end:
        ticks.append(cur)
        month = cur.month + 1
        year = cur.year + (month - 1) // 12
        month = ((month - 1) % 12) + 1
        cur = datetime(year, month, 1, tzinfo=timezone.utc)
    if len(ticks) > 12:
        step = max(2, math.ceil(len(ticks) / 10))
        ticks = ticks[::step]
    return ticks


def _build_cumulative_series(
    timestamps: list[datetime],
    start: datetime,
    end: datetime,
) -> list[tuple[datetime, int]]:
    points: list[tuple[datetime, int]] = [(start, 0)]
    count = 0
    for ts in timestamps:
        count += 1
        if ts < start:
            points[0] = (start, count)
            continue
        if points[-1][0] == ts:
            points[-1] = (ts, count)
        else:
            points.append((ts, count))
    if points[-1][0] < end:
        points.append((end, count))
    return points


def _interp_count(series: list[tuple[datetime, int]], target: datetime) -> int:
    value = 0
    for ts, count in series:
        if ts <= target:
            value = count
        else:
            break
    return value


def render_svg(
    repo: str,
    timestamps: list[datetime],
    milestones: list[dict] | None = None,
    as_of: datetime | None = None,
) -> tuple[str, str]:
    milestones = milestones or []
    now = (as_of or datetime.now(timezone.utc)).astimezone(timezone.utc)
    sorted_ts = sorted(timestamps)
    total = len(sorted_ts)
    cutoff_30d = now - timedelta(days=30)
    recent_30d = sum(1 for ts in sorted_ts if ts >= cutoff_30d)

    if sorted_ts:
        start = min(sorted_ts[0], cutoff_30d) - timedelta(days=3)
    else:
        start = now - timedelta(days=90)
    end = max(now, sorted_ts[-1] if sorted_ts else now)
    if end <= start:
        end = start + timedelta(days=1)

    total_seconds = (end - start).total_seconds()
    series = _build_cumulative_series(sorted_ts, start, end)
    y_max = compute_nice_max(total)

    def x_of(dt: datetime) -> float:
        return PAD_LEFT + ((dt - start).total_seconds() / total_seconds) * PLOT_W

    def y_of(val: int) -> float:
        return PAD_TOP + PLOT_H - (val / y_max) * PLOT_H

    coords = [(x_of(dt), y_of(val)) for dt, val in series]
    line_d = " ".join(
        f"{'M' if i == 0 else 'L'} {x:.1f} {y:.1f}" for i, (x, y) in enumerate(coords)
    )
    area_d = (
        f"{line_d} L {coords[-1][0]:.1f} {PAD_TOP + PLOT_H:.1f} "
        f"L {coords[0][0]:.1f} {PAD_TOP + PLOT_H:.1f} Z"
    )

    grid_parts: list[str] = []
    for tick_frac in (0.0, 0.5, 1.0):
        val = int(round(y_max * tick_frac))
        y = y_of(val)
        label = format_count(val)
        if tick_frac > 0:
            grid_parts.append(
                f'<line x1="{PAD_LEFT}" y1="{y:.1f}" x2="{PAD_LEFT + PLOT_W}" y2="{y:.1f}" '
                'stroke="#30363d" stroke-width="1" stroke-dasharray="4 4"/>'
            )
        else:
            grid_parts.append(
                f'<line x1="{PAD_LEFT}" y1="{y:.1f}" x2="{PAD_LEFT + PLOT_W}" y2="{y:.1f}" '
                'stroke="#30363d" stroke-width="1"/>'
            )
        grid_parts.append(
            f'<text x="{PAD_LEFT - 10}" y="{y + 4:.1f}" text-anchor="end" '
            f'fill="#8b949e" font-size="11" font-family="ui-sans-serif,system-ui,sans-serif">{html.escape(label)}</text>'
        )

    month_parts: list[str] = []
    for tick in _month_ticks(start, end):
        x = x_of(tick)
        if x < PAD_LEFT + 12 or x > PAD_LEFT + PLOT_W - 12:
            continue
        month_parts.append(
            f'<text x="{x:.1f}" y="{PAD_TOP + PLOT_H + 22}" text-anchor="middle" '
            f'fill="#8b949e" font-size="11" font-family="ui-sans-serif,system-ui,sans-serif">'
            f'{html.escape(tick.strftime("%b"))}</text>'
        )

    milestone_parts: list[str] = []
    for idx, ms in enumerate(milestones):
        dt = ms["date"]
        if dt < start or dt > end:
            continue
        mx = x_of(dt)
        my = y_of(_interp_count(series, dt))
        offset_x = -62 if mx > PAD_LEFT + PLOT_W * 0.65 else -12
        offset_y = -44 if idx % 2 == 0 else -68
        lx = max(PAD_LEFT + 44, min(PAD_LEFT + PLOT_W - 44, mx + offset_x))
        ly = max(PAD_TOP + 18, my + offset_y)
        milestone_parts.append(
            f'<line x1="{mx:.1f}" y1="{my:.1f}" x2="{lx:.1f}" y2="{ly + 14:.1f}" '
            'stroke="#6e7681" stroke-width="1" stroke-dasharray="2 3"/>'
            f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="4.5" fill="#0d1117" stroke="#58a6ff" stroke-width="2"/>'
            f'<text x="{lx:.1f}" y="{ly:.1f}" text-anchor="middle" fill="#f0f6fc" '
            'font-size="11" font-weight="600" font-family="ui-sans-serif,system-ui,sans-serif">'
            f'{html.escape(ms["label"])}</text>'
            f'<text x="{lx:.1f}" y="{ly + 13:.1f}" text-anchor="middle" fill="#8b949e" '
            'font-size="10" font-family="ui-sans-serif,system-ui,sans-serif">'
            f'{html.escape(ms["sub"])}</text>'
        )

    last_x, last_y = coords[-1]
    start_label = sorted_ts[0].strftime("%b %Y") if sorted_ts else start.strftime("%b %Y")
    end_label = now.strftime("%b %-d, %Y")
    updated_label = now.strftime("%b %-d, %Y")
    subtitle = f"{start_label} — {end_label} · +{format_count(recent_30d)} last 30d"
    badge_text = f"★ {total:,}"
    data_key = compute_data_key(sorted_ts, milestones)

    svg = f"""<!-- star-history-data-key: {data_key} -->
<svg xmlns="http://www.w3.org/2000/svg" width="{SVG_WIDTH}" height="{SVG_HEIGHT}" viewBox="0 0 {SVG_WIDTH} {SVG_HEIGHT}" role="img" aria-label="Star History for {html.escape(repo)}">
  <defs>
    <linearGradient id="areaFill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#3b82f6" stop-opacity="0.32"/>
      <stop offset="100%" stop-color="#3b82f6" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="lineStroke" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#58a6ff"/>
      <stop offset="100%" stop-color="#79c0ff"/>
    </linearGradient>
  </defs>
  <rect x="0.5" y="0.5" width="{SVG_WIDTH - 1}" height="{SVG_HEIGHT - 1}" rx="12" fill="#0d1117" stroke="#30363d"/>
  <text x="28" y="38" fill="#f0f6fc" font-size="16" font-weight="700" font-family="ui-sans-serif,system-ui,sans-serif">Star History</text>
  <text x="132" y="38" fill="#8b949e" font-size="13" font-family="ui-monospace,SFMono-Regular,Menlo,monospace">{html.escape(repo)}</text>
  <text x="28" y="58" fill="#8b949e" font-size="12" font-family="ui-sans-serif,system-ui,sans-serif">{html.escape(subtitle)}</text>
  <rect x="{SVG_WIDTH - 118}" y="22" width="90" height="28" rx="14" fill="#1f242c" stroke="#d29922" stroke-opacity="0.65"/>
  <text x="{SVG_WIDTH - 73}" y="40" text-anchor="middle" fill="#e3b341" font-size="12" font-weight="700" font-family="ui-sans-serif,system-ui,sans-serif">{html.escape(badge_text)}</text>
  {"".join(grid_parts)}
  <path d="{area_d}" fill="url(#areaFill)"/>
  <path d="{line_d}" fill="none" stroke="url(#lineStroke)" stroke-width="2.5" stroke-linejoin="round" stroke-linecap="round"/>
  {"".join(milestone_parts)}
  <circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="8" fill="#58a6ff" fill-opacity="0.22"/>
  <circle cx="{last_x:.1f}" cy="{last_y:.1f}" r="4.5" fill="#0d1117" stroke="#79c0ff" stroke-width="2.5"/>
  <text x="{last_x + 12:.1f}" y="{last_y - 2:.1f}" fill="#79c0ff" font-size="12" font-weight="700" font-family="ui-sans-serif,system-ui,sans-serif">{html.escape(format_count(total))}</text>
  <text x="{last_x + 12:.1f}" y="{last_y + 12:.1f}" fill="#8b949e" font-size="10" font-family="ui-sans-serif,system-ui,sans-serif">{html.escape(now.strftime("%b %-d"))}</text>
  {"".join(month_parts)}
  <text x="28" y="{SVG_HEIGHT - 18}" fill="#6e7681" font-size="11" font-family="ui-sans-serif,system-ui,sans-serif">GitHub Stars</text>
  <text x="{SVG_WIDTH - 28}" y="{SVG_HEIGHT - 18}" text-anchor="end" fill="#6e7681" font-size="11" font-family="ui-sans-serif,system-ui,sans-serif">Updated {html.escape(updated_label)} · Auto-updated daily</text>
</svg>
"""
    return svg, data_key


def existing_data_key(path: Path) -> str | None:
    if not path.exists():
        return None
    match = DATA_KEY_RE.search(path.read_text(encoding="utf-8"))
    return match.group(1) if match else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate a dark-mode Star History SVG chart.")
    parser.add_argument("--repo", required=True, help="GitHub repository in owner/name format")
    parser.add_argument("--output", type=Path, default=Path("assets/star-history.svg"))
    parser.add_argument("--milestones", type=Path, default=Path("assets/star-milestones.json"))
    parser.add_argument("--from-json", type=Path, help="Read stargazers JSON offline instead of calling GitHub API")
    parser.add_argument("--force", action="store_true", help="Rewrite output even if data-key is unchanged")
    args = parser.parse_args(argv)

    if args.from_json:
        raw = json.loads(args.from_json.read_text(encoding="utf-8"))
        timestamps = [parse_iso_utc(item["starred_at"] if isinstance(item, dict) else item) for item in raw]
    else:
        token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
        timestamps = fetch_stargazer_timestamps(args.repo, token=token)

    milestones = load_milestones(args.milestones)
    svg, data_key = render_svg(args.repo, timestamps, milestones=milestones)

    if not args.force and existing_data_key(args.output) == data_key:
        print(f"Unchanged (data-key={data_key}, stars={len(timestamps)}); skipped write.")
        return 0

    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(svg, encoding="utf-8")
    print(f"Wrote {args.output} (data-key={data_key}, stars={len(timestamps)}).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
