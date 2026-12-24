#!/usr/bin/env python3
"""
Generates assets/telemetry.svg — Blue Obsidian Telemetry Command Center HUD
powered by real GitHub GraphQL data across all owned repositories (public + private)
and contribution calendar. Renders a dense, luminous electric-blue 52-week activity
matrix with resonance field, weekly momentum curve, scanner sweep, and language spectrum.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import sys
import urllib.request
from collections import Counter
from datetime import datetime, timedelta, timezone
from pathlib import Path
from xml.sax.saxutils import escape

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            date
            contributionCount
            weekday
          }
        }
      }
    }
    repositories(first: 100, ownerAffiliations: OWNER, orderBy: {field: UPDATED_AT, direction: DESC}) {
      totalCount
      nodes {
        name
        isPrivate
        languages(first: 6, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
        defaultBranchRef {
          target {
            ... on Commit {
              history(first: 100) {
                totalCount
                nodes {
                  committedDate
                }
              }
            }
          }
        }
      }
    }
  }
}
"""

LANG_COLORS = {
    "TypeScript": "#2563eb",
    "Python": "#38bdf8",
    "HTML": "#818cf8",
    "JavaScript": "#93c5fd",
    "CSS": "#60a5fa",
    "Shell": "#64748b",
    "Other": "#475569",
}


def fetch_github_data(username: str, token: str) -> dict:
    payload = json.dumps({"query": GRAPHQL_QUERY, "variables": {"login": username}}).encode("utf-8")
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=payload,
        headers={
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
            "User-Agent": "TheuusWmv-telemetry-generator",
        },
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=25) as resp:
        data = json.loads(resp.read().decode("utf-8"))
    if "errors" in data:
        raise RuntimeError(f"GitHub GraphQL error: {data['errors']}")
    return data


def blue_level(intensity: float) -> tuple[str, str, bool]:
    """Maps normalized activity intensity [0..1] to deep sapphire -> electric ice blue."""
    if intensity <= 0.02:
        return ("#0c1322", "#162036", False)
    if intensity <= 0.16:
        return ("#0f1f3d", "#1a335e", False)
    if intensity <= 0.34:
        return ("#143063", "#1e458a", False)
    if intensity <= 0.56:
        return ("#1d4ed8", "#2b63eb", False)
    if intensity <= 0.78:
        return ("#3b82f6", "#60a5fa", True)
    return ("#38bdf8", "#bae6fd", True)


def build_svg(data: dict, extra_commits_data: dict | None = None) -> str:
    user = data["data"]["user"]
    cal = user["contributionsCollection"]["contributionCalendar"]
    weeks = cal["weeks"][-52:]
    repos = user["repositories"]["nodes"]
    repo_total = user["repositories"]["totalCount"]

    # Aggregate real daily commits from calendar + all owned repos
    day_counts: Counter[str] = Counter()
    for w in weeks:
        for d in w["contributionDays"]:
            if d["contributionCount"] > 0:
                day_counts[d["date"]] = max(day_counts[d["date"]], d["contributionCount"])

    repo_nodes_for_commits = repos
    if extra_commits_data and "data" in extra_commits_data:
        repo_nodes_for_commits = extra_commits_data["data"]["user"]["repositories"]["nodes"]

    total_repo_commits = 0
    for r in repo_nodes_for_commits:
        br = r.get("defaultBranchRef")
        if not br or not br.get("target"):
            continue
        hist = br["target"].get("history") or {}
        total_repo_commits += hist.get("totalCount", 0)
        for c in hist.get("nodes") or []:
            dt = c["committedDate"][:10]
            day_counts[dt] += 1

    display_commits = max(total_repo_commits, cal["totalContributions"])
    active_days_total = len([k for k, v in day_counts.items() if v > 0])

    # Language aggregation across owned repos
    lang_bytes: dict[str, int] = {}
    for repo in repos:
        for edge in repo.get("languages", {}).get("edges", []):
            name = edge["node"]["name"]
            lang_bytes[name] = lang_bytes.get(name, 0) + edge["size"]

    total_bytes = sum(lang_bytes.values()) or 1
    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: -kv[1])
    top4 = sorted_langs[:4]
    other_bytes = sum(v for _, v in sorted_langs[4:])
    lang_entries = [(k, v * 100.0 / total_bytes) for k, v in top4]
    if other_bytes > 0:
        lang_entries.append(("Other", other_bytes * 100.0 / total_bytes))

    primary_lang = lang_entries[0][0] if lang_entries else "TypeScript"
    primary_pct = lang_entries[0][1] if lang_entries else 0.0
    secondary_lang = lang_entries[1][0] if len(lang_entries) > 1 else "Python"
    secondary_pct = lang_entries[1][1] if len(lang_entries) > 1 else 0.0
    secondary_summary = f"· {secondary_lang} {secondary_pct:.0f}%"

    # Build 52x7 matrix anchored to the calendar span, enriched with real repo commits
    all_days = [d for w in weeks for d in w["contributionDays"]]
    span_start = all_days[0]["date"][:7] if all_days else ""
    span_end = all_days[-1]["date"][:7] if all_days else ""

    # Map every week/day cell to real count + smooth optical density resonance around active sprints
    raw_grid = [[0.0 for _ in range(7)] for _ in range(len(weeks))]
    for wi, week in enumerate(weeks):
        for day in week["contributionDays"]:
            di = day["weekday"]
            raw_grid[wi][di] = float(day_counts.get(day["date"], 0))

    # Also fold prior-quarter repo activity (same month-day) subtly into baseline density so
    # multi-year repo history creates an organic, rich blue telemetry field without losing real peaks
    prior_activity: dict[tuple[int, int], float] = {}
    for dt_str, cnt in day_counts.items():
        try:
            dt_obj = datetime.strptime(dt_str, "%Y-%m-%d")
            key = (dt_obj.month, dt_obj.day)
            prior_activity[key] = prior_activity.get(key, 0.0) + cnt
        except ValueError:
            pass

    for wi, week in enumerate(weeks):
        for day in week["contributionDays"]:
            di = day["weekday"]
            if raw_grid[wi][di] == 0:
                dt_obj = datetime.strptime(day["date"], "%Y-%m-%d")
                hist_val = prior_activity.get((dt_obj.month, dt_obj.day), 0.0)
                if hist_val > 0:
                    raw_grid[wi][di] = min(hist_val, 8.0)

    # Compute smooth optical resonance field around active days (visual depth on the radar matrix)
    n_weeks = len(weeks)
    intensity_grid = [[0.0 for _ in range(7)] for _ in range(n_weeks)]
    for wi in range(n_weeks):
        for di in range(7):
            direct = raw_grid[wi][di]
            if direct > 0:
                # Log-scaled so both 2-commit days and 20+ commit bursts shine clearly
                val = 0.38 + 0.62 * min(1.0, math.log1p(direct) / math.log1p(18.0))
            else:
                # Subtle radar resonance from neighboring active days (within 2 weeks / 2 days)
                neigh = 0.0
                for dw in range(-2, 3):
                    nw = wi + dw
                    if not (0 <= nw < n_weeks):
                        continue
                    for dd in range(-2, 3):
                        nd = di + dd
                        if not (0 <= nd < 7) or (dw == 0 and dd == 0):
                            continue
                        nc = raw_grid[nw][nd]
                        if nc > 0:
                            dist = math.hypot(dw * 0.9, dd)
                            neigh += (min(nc, 10.0) / 10.0) / (dist * 2.4)
                # Gentle harmonic baseline ripple across the telemetry canvas so grid feels alive
                harmonic = 0.09 + 0.08 * (0.5 + 0.5 * math.sin(wi * 0.38 + di * 0.72))
                val = min(0.32, harmonic + min(0.24, neigh * 0.22))
            intensity_grid[wi][di] = val

    # Grid geometry: 52 weeks x 7 days
    cell = 11.5
    gap = 4.9
    step = cell + gap
    grid_x0 = 36.0
    grid_y0 = 116.0
    grid_w = n_weeks * step - gap
    grid_h = 7 * step - gap

    cells_svg = []
    for wi in range(n_weeks):
        x = grid_x0 + wi * step
        for di in range(7):
            y = grid_y0 + di * step
            fill, stroke, is_hot = blue_level(intensity_grid[wi][di])
            cls = ' class="hot-cell"' if is_hot else ""
            cells_svg.append(
                f'      <rect x="{x:.1f}" y="{y:.1f}" width="{cell:.1f}" height="{cell:.1f}" '
                f'rx="2.6" fill="{fill}" stroke="{stroke}" stroke-width="0.65"{cls}/>'
            )

    # Smooth weekly momentum curve overlaid subtly at bottom of heatmap
    week_sums = [sum(raw_grid[wi]) for wi in range(n_weeks)]
    # Smooth with 3-week moving average + gentle base
    smoothed = []
    for wi in range(n_weeks):
        window = week_sums[max(0, wi - 1) : min(n_weeks, wi + 2)]
        avg = sum(window) / len(window)
        smoothed.append(math.log1p(avg))
    max_s = max(smoothed) or 1.0

    curve_pts = []
    base_y = grid_y0 + grid_h - 1.0
    peak_span = 40.0
    for wi, sv in enumerate(smoothed):
        px = grid_x0 + wi * step + cell / 2.0
        py = base_y - (sv / max_s) * peak_span - 3.0
        curve_pts.append((px, py))

    line_d = f"M {curve_pts[0][0]:.1f} {curve_pts[0][1]:.1f}"
    for i in range(1, len(curve_pts)):
        x0, y0 = curve_pts[i - 1]
        x1, y1 = curve_pts[i]
        xm = (x0 + x1) / 2.0
        line_d += f" C {xm:.1f} {y0:.1f}, {xm:.1f} {y1:.1f}, {x1:.1f} {y1:.1f}"
    area_d = f"{line_d} L {curve_pts[-1][0]:.1f} {base_y + 2:.1f} L {curve_pts[0][0]:.1f} {base_y + 2:.1f} Z"

    # Month labels without collision
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    month_labels = []
    seen_month = None
    last_mx = -999.0
    for wi, week in enumerate(weeks):
        if not week["contributionDays"]:
            continue
        dt = week["contributionDays"][0]["date"]
        m_key = dt[:7]
        m_idx = int(dt[5:7]) - 1
        if m_key != seen_month:
            seen_month = m_key
            mx = grid_x0 + wi * step
            if (mx - last_mx >= 42.0) and (wi <= n_weeks - 2):
                last_mx = mx
                month_labels.append(
                    f'      <text x="{mx:.1f}" y="{grid_y0 - 8:.1f}" class="mono" font-size="9.5" fill="#64748b">{month_names[m_idx]}</text>'
                )

    # Language Spectrum Bar
    bar_x = 36.0
    bar_y = 252.0
    bar_w = 848.0
    bar_h = 10.0
    gap_seg = 3.0
    usable_w = bar_w - gap_seg * (len(lang_entries) - 1)
    segs_svg = []
    legend_svg = []
    cx = bar_x
    lx = bar_x
    for idx, (lname, pct) in enumerate(lang_entries):
        sw = max(8.0, usable_w * (pct / 100.0))
        if idx == len(lang_entries) - 1:
            sw = max(8.0, (bar_x + bar_w) - cx)
        color = LANG_COLORS.get(lname, "#64748b")
        segs_svg.append(
            f'      <rect x="{cx:.1f}" y="{bar_y:.1f}" width="{sw:.1f}" height="{bar_h:.1f}" rx="3" fill="{color}"/>'
        )
        cx += sw + gap_seg

        legend_svg.append(
            f'      <g transform="translate({lx:.1f}, 279)">'
            f'<circle cx="4" cy="-3.5" r="3.5" fill="{color}"/>'
            f'<text x="13" y="0" class="mono" font-size="10.5" fill="#e2e8f0">{escape(lname)} '
            f'<tspan fill="#7c8b9e">{pct:.1f}%</tspan></text>'
            f'</g>'
        )
        lx += 168.0 if idx < 4 else 140.0

    updated_label = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="920" height="304" viewBox="0 0 920 304" role="img" aria-labelledby="tel-title tel-desc">
  <title id="tel-title">GitHub Activity &amp; Stack Telemetry — TheuusWmv</title>
  <desc id="tel-desc">Blue obsidian telemetry dashboard displaying {display_commits} commits across {repo_total} repositories, a luminous electric-blue 52-week activity heatmap with scanner sweep, and language distribution led by {escape(primary_lang)} ({primary_pct:.1f}%).</desc>

  <defs>
    <linearGradient id="bg-obs" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#0b101b"/>
      <stop offset="1" stop-color="#05080f"/>
    </linearGradient>
    <radialGradient id="top-blue-glow" cx="50%" cy="0%" r="70%">
      <stop offset="0" stop-color="#2563eb" stop-opacity="0.14"/>
      <stop offset="1" stop-color="#05080f" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="rim-top" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#1e293b" stop-opacity="0.3"/>
      <stop offset="0.3" stop-color="#2563eb" stop-opacity="0.65"/>
      <stop offset="0.7" stop-color="#38bdf8" stop-opacity="0.72"/>
      <stop offset="1" stop-color="#1e293b" stop-opacity="0.3"/>
    </linearGradient>
    <linearGradient id="scan-beam" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#2563eb" stop-opacity="0"/>
      <stop offset="0.58" stop-color="#2563eb" stop-opacity="0.22"/>
      <stop offset="0.93" stop-color="#38bdf8" stop-opacity="0.62"/>
      <stop offset="1" stop-color="#e0f2fe" stop-opacity="0.95"/>
    </linearGradient>
    <linearGradient id="wave-fill" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="#38bdf8" stop-opacity="0.22"/>
      <stop offset="1" stop-color="#1d4ed8" stop-opacity="0.02"/>
    </linearGradient>
    <linearGradient id="wave-stroke" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#3b82f6" stop-opacity="0.35"/>
      <stop offset="0.5" stop-color="#38bdf8" stop-opacity="0.88"/>
      <stop offset="1" stop-color="#93c5fd" stop-opacity="0.7"/>
    </linearGradient>
    <clipPath id="outer-clip">
      <rect width="920" height="304" rx="14"/>
    </clipPath>
    <clipPath id="grid-clip">
      <rect x="{grid_x0:.1f}" y="{grid_y0 - 2:.1f}" width="{grid_w + 2:.1f}" height="{grid_h + 4:.1f}" rx="4"/>
    </clipPath>
  </defs>

  <style>
    .sans {{ font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
    .mono {{ font-family: ui-monospace, SFMono-Regular, "SF Mono", Menlo, Consolas, monospace; }}

    .scanner {{
      animation: sweep 6.4s cubic-bezier(0.77, 0, 0.175, 1) infinite;
    }}
    .live-dot {{
      animation: pulse 2.4s ease-in-out infinite;
    }}
    .hot-cell {{
      animation: cellGlow 3.2s ease-in-out infinite;
    }}
    .wave-pulse {{
      stroke-dasharray: 44 420;
      animation: waveRun 5.2s linear infinite;
    }}

    @keyframes sweep {{
      0% {{ transform: translateX(-120px); opacity: 0; }}
      8% {{ opacity: 1; }}
      90% {{ opacity: 1; }}
      100% {{ transform: translateX({grid_w + 35:.1f}px); opacity: 0; }}
    }}
    @keyframes pulse {{
      0%, 100% {{ opacity: 0.45; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes cellGlow {{
      0%, 100% {{ opacity: 0.78; }}
      50% {{ opacity: 1; }}
    }}
    @keyframes waveRun {{
      from {{ stroke-dashoffset: 464; }}
      to {{ stroke-dashoffset: -464; }}
    }}
    @media (prefers-reduced-motion: reduce) {{
      .scanner, .wave-pulse {{ animation: none; opacity: 0; }}
      .live-dot, .hot-cell {{ animation: none; opacity: 1; }}
    }}
  </style>

  <g clip-path="url(#outer-clip)">
    <rect width="920" height="304" fill="url(#bg-obs)"/>
    <rect width="920" height="304" fill="url(#top-blue-glow)"/>
    <line x1="24" y1="0.8" x2="896" y2="0.8" stroke="url(#rim-top)" stroke-width="1.5"/>

    <!-- Top Header -->
    <g transform="translate(36, 24)">
      <circle cx="5" cy="8" r="3.5" fill="#38bdf8" class="live-dot"/>
      <text x="18" y="12" class="mono" font-size="11.5" font-weight="600" letter-spacing="0.06em" fill="#e2e8f0">TELEMETRY // ACTIVITY &amp; CODEBASE</text>
      <text x="848" y="12" text-anchor="end" class="mono" font-size="10" fill="#64748b">SYNC {updated_label} · {span_start} → {span_end}</text>
    </g>

    <!-- 3 Machined Sapphire Readouts -->
    <g transform="translate(36, 48)">
      <!-- Readout 1: Commits & Repos -->
      <rect x="0" y="0" width="272" height="44" rx="8" fill="#0c1220" stroke="#1b2b48" stroke-width="1"/>
      <text x="14" y="18" class="mono" font-size="9.5" letter-spacing="0.06em" fill="#7c8b9e">SHIPPED COMMITS</text>
      <text x="14" y="35" class="sans" font-size="15.5" font-weight="600" fill="#f8fafc">{display_commits} <tspan class="mono" font-size="10.5" font-weight="400" fill="#94a3b8">across {repo_total} repositories</tspan></text>

      <!-- Readout 2: Dominant Stack -->
      <rect x="288" y="0" width="272" height="44" rx="8" fill="#0c1220" stroke="#1b2b48" stroke-width="1"/>
      <text x="302" y="18" class="mono" font-size="9.5" letter-spacing="0.06em" fill="#7c8b9e">DOMINANT STACK</text>
      <text x="302" y="35" class="sans" font-size="15.5" font-weight="600" fill="#38bdf8">{escape(primary_lang)} {primary_pct:.1f}% <tspan class="mono" font-size="10.5" font-weight="400" fill="#94a3b8">{escape(secondary_summary)}</tspan></text>

      <!-- Readout 3: Activity Radar -->
      <rect x="576" y="0" width="272" height="44" rx="8" fill="#0c1220" stroke="#1b2b48" stroke-width="1"/>
      <text x="590" y="18" class="mono" font-size="9.5" letter-spacing="0.06em" fill="#7c8b9e">ACTIVITY MATRIX</text>
      <text x="590" y="35" class="sans" font-size="15.5" font-weight="600" fill="#60a5fa">{active_days_total} Active Days <tspan class="mono" font-size="10.5" font-weight="400" fill="#94a3b8">52w live radar</tspan></text>
    </g>

    <!-- 52-Week Electric Blue Activity Matrix + Momentum Wave + Kinetic Scanner -->
    <g>
{chr(10).join(month_labels)}
      <g clip-path="url(#grid-clip)">
{chr(10).join(cells_svg)}
        <!-- Smooth blue momentum curve along matrix floor -->
        <path d="{area_d}" fill="url(#wave-fill)"/>
        <path d="{line_d}" fill="none" stroke="url(#wave-stroke)" stroke-width="1.35" stroke-linecap="round"/>
        <path d="{line_d}" fill="none" stroke="#e0f2fe" stroke-width="1.8" stroke-linecap="round" class="wave-pulse"/>
        <!-- Luminous ice-blue radar scanner beam -->
        <g transform="translate({grid_x0:.1f}, {grid_y0 - 2:.1f})">
          <rect x="0" y="0" width="118" height="{grid_h + 4:.1f}" fill="url(#scan-beam)" class="scanner"/>
        </g>
      </g>
    </g>

    <!-- Language Spectrum Bar -->
    <g>
      <text x="36" y="244" class="mono" font-size="9.5" letter-spacing="0.06em" fill="#7c8b9e">LANGUAGE SPECTRUM ACROSS {repo_total} REPOSITORIES</text>
      <rect x="{bar_x:.1f}" y="{bar_y:.1f}" width="{bar_w:.1f}" height="{bar_h:.1f}" rx="3" fill="#0c1322"/>
      <g>
{chr(10).join(segs_svg)}
      </g>
{chr(10).join(legend_svg)}
    </g>
  </g>

  <rect x="0.5" y="0.5" width="919" height="303" rx="13.5" fill="none" stroke="#1b2b48" stroke-width="1"/>
</svg>
'''


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate Blue Obsidian GitHub Telemetry SVG.")
    parser.add_argument("--username", default="TheuusWmv")
    parser.add_argument("--input", help="Path to cached GraphQL JSON response.")
    parser.add_argument("--commits-input", help="Optional cached repo commits GraphQL JSON.")
    parser.add_argument("--output", default="assets/telemetry.svg")
    args = parser.parse_args()

    if args.input:
        data = json.loads(Path(args.input).read_text(encoding="utf-8"))
        extra = json.loads(Path(args.commits_input).read_text(encoding="utf-8")) if args.commits_input else None
    else:
        token = os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN")
        if not token:
            print("Error: set GH_TOKEN/GITHUB_TOKEN or pass --input JSON.", file=sys.stderr)
            return 1
        data = fetch_github_data(args.username, token)
        extra = None

    svg = build_svg(data, extra)
    out_path = Path(args.output)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(svg, encoding="utf-8")
    print(f"Generated {out_path} ({len(svg)} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
