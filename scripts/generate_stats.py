#!/usr/bin/env python3
"""Generate dark & light GitHub activity and language SVG cards for TengJoe.

Uses only Python 3 standard library. Prefers GITHUB_TOKEN / GH_TOKEN over the
GitHub GraphQL API and falls back to `gh api graphql` for local runs.
Never emits <script> or <foreignObject> so GitHub's SVG sanitizer preserves all
visuals and styles.
"""

from __future__ import annotations

import datetime as dt
import html
import json
import os
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

USERNAME = os.environ.get("PROFILE_USERNAME", "TengJoe")
REPO_ROOT = Path(__file__).resolve().parent.parent
ASSETS_DIR = REPO_ROOT / "assets"
DARK_OUT = ASSETS_DIR / "stats-dark.svg"
LIGHT_OUT = ASSETS_DIR / "stats-light.svg"

GRAPHQL_QUERY = """
query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      totalCommitContributions
      totalPullRequestContributions
      totalIssueContributions
      restrictedContributionsCount
      contributionCalendar {
        totalContributions
        weeks {
          contributionDays {
            contributionCount
            date
          }
        }
      }
    }
    repositories(first: 100, privacy: PUBLIC, ownerAffiliations: OWNER) {
      totalCount
      nodes {
        name
        isFork
        stargazerCount
        forkCount
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) {
          edges {
            size
            node {
              name
              color
            }
          }
        }
      }
    }
  }
}
""".strip()

THEMES = {
    "dark": {
        "bg": "#0d1117",
        "bg_alt": "#111722",
        "tile": "#161b22",
        "border": "#30363d",
        "track": "#21262d",
        "text": "#f0f6fc",
        "text_sec": "#c9d1d9",
        "muted": "#8b949e",
        "accent": "#58a6ff",
        "green": "#3fb950",
        "amber": "#f0883e",
        "purple": "#bc8cff",
        "bar_muted": "#263344",
    },
    "light": {
        "bg": "#ffffff",
        "bg_alt": "#f6f8fa",
        "tile": "#f6f8fa",
        "border": "#d0d7de",
        "track": "#eaeef2",
        "text": "#1f2328",
        "text_sec": "#32383f",
        "muted": "#57606a",
        "accent": "#0969da",
        "green": "#1a7f37",
        "amber": "#bc4c00",
        "purple": "#8250df",
        "bar_muted": "#d8e6f8",
    },
}


def fetch_graphql() -> dict:
    token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if token:
        payload = json.dumps(
            {"query": GRAPHQL_QUERY, "variables": {"login": USERNAME}}
        ).encode("utf-8")
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=payload,
            headers={
                "Authorization": f"bearer {token}",
                "Content-Type": "application/json",
                "User-Agent": f"{USERNAME}-profile-stats",
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as exc:
            body = exc.read().decode("utf-8", errors="replace")[:300]
            raise RuntimeError(f"GraphQL HTTP {exc.code}: {body}") from exc

    proc = subprocess.run(
        [
            "gh",
            "api",
            "graphql",
            "-f",
            f"query={GRAPHQL_QUERY}",
            "-f",
            f"login={USERNAME}",
        ],
        capture_output=True,
        text=True,
        timeout=30,
    )
    if proc.returncode != 0:
        raise RuntimeError(f"gh api graphql failed: {proc.stderr.strip()}")
    return json.loads(proc.stdout)


def collect_metrics(raw: dict) -> dict:
    if raw.get("errors"):
        raise RuntimeError(f"GraphQL returned errors: {raw['errors']}")
    user = raw.get("data", {}).get("user")
    if not user:
        raise RuntimeError("GraphQL response missing data.user")

    cc = user["contributionsCollection"]
    cal = cc["contributionCalendar"]
    total_contributions = int(cal["totalContributions"])
    total_commits = int(cc["totalCommitContributions"])
    total_prs = int(cc["totalPullRequestContributions"])
    total_issues = int(cc["totalIssueContributions"])

    weeks = cal.get("weeks", [])
    recent_weeks = [
        sum(int(day["contributionCount"]) for day in week.get("contributionDays", []))
        for week in weeks[-16:]
    ]
    if len(recent_weeks) < 16:
        recent_weeks = [0] * (16 - len(recent_weeks)) + recent_weeks

    repos_conn = user["repositories"]
    public_repos = int(repos_conn["totalCount"])
    nodes = repos_conn.get("nodes", [])

    source_stars = 0
    project_count = 0
    lang_bytes: dict[str, int] = {}
    lang_colors: dict[str, str] = {}

    for node in nodes:
        if node.get("isFork"):
            continue
        source_stars += int(node.get("stargazerCount", 0))
        if node.get("name", "").lower() != USERNAME.lower():
            project_count += 1
        for edge in node.get("languages", {}).get("edges", []):
            size = int(edge.get("size", 0))
            if size <= 0:
                continue
            lname = edge["node"]["name"]
            color = edge["node"].get("color") or "#8b949e"
            lang_bytes[lname] = lang_bytes.get(lname, 0) + size
            lang_colors[lname] = color

    sorted_langs = sorted(lang_bytes.items(), key=lambda kv: (-kv[1], kv[0]))
    total_bytes = sum(lang_bytes.values())

    top_langs = []
    other_bytes = 0
    for idx, (lname, size) in enumerate(sorted_langs):
        if idx < 5:
            top_langs.append(
                {
                    "name": lname,
                    "bytes": size,
                    "pct": (size / total_bytes * 100.0) if total_bytes else 0.0,
                    "color": lang_colors[lname],
                }
            )
        else:
            other_bytes += size
    if other_bytes > 0:
        top_langs.append(
            {
                "name": "Other",
                "bytes": other_bytes,
                "pct": (other_bytes / total_bytes * 100.0) if total_bytes else 0.0,
                "color": "#8b949e",
            }
        )

    return {
        "total_contributions": total_contributions,
        "total_commits": total_commits,
        "total_prs": total_prs,
        "total_issues": total_issues,
        "source_stars": source_stars,
        "project_count": project_count,
        "public_repos": public_repos,
        "recent_weeks": recent_weeks,
        "languages": top_langs,
        "total_bytes": total_bytes,
        "updated_at": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"),
    }


def esc(value: str) -> str:
    return html.escape(str(value), quote=True)


def fmt_num(value: int) -> str:
    return f"{value:,}"


def render_svg(metrics: dict, mode: str) -> str:
    t = THEMES[mode]
    weeks = metrics["recent_weeks"]
    peak = max(weeks) if weeks else 0
    scale_max = max(peak, 1)

    # 16-week bar chart + sparkline inside left card (x=22..446, y=170..216)
    chart_x = 22.0
    chart_w = 424.0
    chart_top = 172.0
    chart_h = 44.0
    chart_base = chart_top + chart_h
    pitch = chart_w / 16.0
    bar_w = 15.0

    bars_svg = []
    for i, count in enumerate(weeks):
        cx = chart_x + pitch * i + pitch / 2.0
        bx = cx - bar_w / 2.0
        raw_h = (count / scale_max) * (chart_h - 4.0)
        bh = max(raw_h, 4.0 if count > 0 else 2.5)
        by = chart_base - bh
        if count <= 0:
            fill = t["track"]
            opacity = "0.75"
        else:
            ratio = count / scale_max
            fill = t["green"]
            if ratio >= 0.75:
                opacity = "0.98"
            elif ratio >= 0.40:
                opacity = "0.78"
            elif ratio >= 0.15:
                opacity = "0.58"
            else:
                opacity = "0.40"
        bars_svg.append(
            f'<rect x="{bx:.1f}" y="{by:.1f}" width="{bar_w:.1f}" height="{bh:.1f}" '
            f'rx="3" fill="{fill}" fill-opacity="{opacity}"/>'
        )

    def display_color(item: dict) -> str:
        # Boost light-mode legibility for GitHub's pale Rust peach swatch.
        if mode == "light" and item["name"] == "Rust":
            return "#c47d56"
        return item["color"]

    # Stacked language bar inside right card (local coords x=22..446, y=68..80)
    lang_x = 22.0
    lang_w = 424.0
    lang_y = 68.0
    lang_h = 12.0
    segs_svg = []
    cursor = lang_x
    langs = metrics["languages"]
    gap = 2.0 if len(langs) > 1 else 0.0
    usable_w = lang_w - gap * (len(langs) - 1)
    for idx, item in enumerate(langs):
        seg_w = (item["pct"] / 100.0) * usable_w
        if idx == len(langs) - 1:
            seg_w = max(0.0, (lang_x + lang_w) - cursor)
        if seg_w > 0:
            segs_svg.append(
                f'<rect x="{cursor:.2f}" y="{lang_y:.1f}" width="{seg_w:.2f}" '
                f'height="{lang_h:.1f}" fill="{esc(display_color(item))}"/>'
            )
            cursor += seg_w + gap

    # Two-column legend (max 6 items: 3 rows x 2 cols)
    legend_svg = []
    for idx, item in enumerate(langs[:6]):
        col = idx % 2
        row = idx // 2
        lx = 22.0 if col == 0 else 250.0
        ly = 104.0 + row * 31.0
        pct_text = f"{item['pct']:.1f}%"
        mini_w = 196.0
        fill_w = max(2.0, (item["pct"] / 100.0) * mini_w) if item["pct"] > 0 else 0.0
        col_hex = esc(display_color(item))
        legend_svg.append(
            f'<circle cx="{lx + 5:.1f}" cy="{ly - 4:.1f}" r="4.2" fill="{col_hex}"/>'
            f'<text x="{lx + 16:.1f}" y="{ly:.1f}" class="sans" font-size="12" font-weight="500" fill="{t["text_sec"]}">{esc(item["name"])}</text>'
            f'<text x="{lx + mini_w:.1f}" y="{ly:.1f}" text-anchor="end" class="mono" font-size="11.5" fill="{t["muted"]}">{esc(pct_text)}</text>'
            f'<rect x="{lx:.1f}" y="{ly + 7:.1f}" width="{mini_w:.1f}" height="3" rx="1.5" fill="{t["track"]}"/>'
            f'<rect x="{lx:.1f}" y="{ly + 7:.1f}" width="{fill_w:.1f}" height="3" rx="1.5" fill="{col_hex}" fill-opacity="0.88"/>'
        )

    total_kb = round(metrics["total_bytes"] / 1024)
    pr_issue_note = f"{metrics['total_prs']} PR · {metrics['total_issues']} iss"
    proj_note = f"{metrics['project_count']} projects"
    forks_count = max(0, metrics["public_repos"] - metrics["project_count"] - 1)
    repo_note = f"{forks_count} forks"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="960" height="236" viewBox="0 0 960 236" role="img" aria-label="GitHub Activity and Original Codebase Languages for {esc(USERNAME)}">
  <defs>
    <linearGradient id="card-bg-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t['bg']}"/>
      <stop offset="100%" stop-color="{t['bg_alt']}"/>
    </linearGradient>
    <clipPath id="lang-clip-{mode}">
      <rect x="22" y="68" width="424" height="12" rx="6" ry="6"/>
    </clipPath>
    <style>
      .sans {{ font-family: Inter, -apple-system, BlinkMacSystemFont, "Segoe UI", Helvetica, Arial, sans-serif; }}
      .mono {{ font-family: "JetBrains Mono", ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace; }}
    </style>
  </defs>

  <!-- Left Card: GitHub Activity -->
  <g transform="translate(0, 0)">
    <rect x="0.5" y="0.5" width="467" height="235" rx="16" fill="url(#card-bg-{mode})" stroke="{t['border']}" stroke-width="1"/>
    <text x="22" y="29" class="sans" font-size="14" font-weight="600" fill="{t['text']}">GitHub Activity</text>
    <text x="446" y="29" text-anchor="end" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="0.5">LAST 12 MONTHS</text>

    <!-- Metric tiles 2x2 -->
    <g>
      <rect x="22" y="42" width="206" height="46" rx="10" fill="{t['tile']}" stroke="{t['border']}" stroke-width="1"/>
      <text x="34" y="59" class="sans" font-size="10.5" fill="{t['muted']}">Contributions</text>
      <text x="216" y="59" text-anchor="end" class="mono" font-size="10" fill="{t['green']}">{esc(pr_issue_note)}</text>
      <text x="34" y="80" class="mono" font-size="19" font-weight="700" fill="{t['text']}">{esc(fmt_num(metrics['total_contributions']))}</text>

      <rect x="240" y="42" width="206" height="46" rx="10" fill="{t['tile']}" stroke="{t['border']}" stroke-width="1"/>
      <text x="252" y="59" class="sans" font-size="10.5" fill="{t['muted']}">Commits</text>
      <text x="434" y="59" text-anchor="end" class="mono" font-size="10" fill="{t['accent']}">1Y total</text>
      <text x="252" y="80" class="mono" font-size="19" font-weight="700" fill="{t['text']}">{esc(fmt_num(metrics['total_commits']))}</text>

      <rect x="22" y="96" width="206" height="46" rx="10" fill="{t['tile']}" stroke="{t['border']}" stroke-width="1"/>
      <text x="34" y="113" class="sans" font-size="10.5" fill="{t['muted']}">Source Stars</text>
      <text x="216" y="113" text-anchor="end" class="mono" font-size="10" fill="{t['amber']}">{esc(proj_note)}</text>
      <text x="34" y="134" class="mono" font-size="19" font-weight="700" fill="{t['text']}">{esc(fmt_num(metrics['source_stars']))}</text>

      <rect x="240" y="96" width="206" height="46" rx="10" fill="{t['tile']}" stroke="{t['border']}" stroke-width="1"/>
      <text x="252" y="113" class="sans" font-size="10.5" fill="{t['muted']}">Public Repos</text>
      <text x="434" y="113" text-anchor="end" class="mono" font-size="10" fill="{t['purple']}">{esc(repo_note)}</text>
      <text x="252" y="134" class="mono" font-size="19" font-weight="700" fill="{t['text']}">{esc(fmt_num(metrics['public_repos']))}</text>
    </g>

    <!-- 16-week trend -->
    <text x="22" y="162" class="sans" font-size="10.5" fill="{t['muted']}">16-week activity</text>
    <text x="446" y="162" text-anchor="end" class="mono" font-size="10" fill="{t['muted']}">peak {esc(str(peak))}/wk</text>
    <line x1="22" y1="{chart_base:.1f}" x2="446" y2="{chart_base:.1f}" stroke="{t['border']}" stroke-width="1"/>
    {"".join(bars_svg)}
  </g>

  <!-- Right Card: Original Codebase Languages -->
  <g transform="translate(492, 0)">
    <rect x="0.5" y="0.5" width="467" height="235" rx="16" fill="url(#card-bg-{mode})" stroke="{t['border']}" stroke-width="1"/>
    <text x="22" y="29" class="sans" font-size="14" font-weight="600" fill="{t['text']}">Original Codebase Languages</text>
    <text x="446" y="29" text-anchor="end" class="mono" font-size="10.5" fill="{t['muted']}" letter-spacing="0.5">{esc(fmt_num(total_kb))} KB</text>

    <text x="22" y="54" class="sans" font-size="11.5" fill="{t['muted']}">Byte share across non-fork source repositories</text>

    <!-- Segmented bar -->
    <rect x="22" y="68" width="424" height="12" rx="6" fill="{t['track']}"/>
    <g clip-path="url(#lang-clip-{mode})">
      {"".join(segs_svg)}
    </g>

    <!-- Legend -->
    {"".join(legend_svg)}

    <line x1="22" y1="196" x2="446" y2="196" stroke="{t['border']}" stroke-width="1"/>
    <text x="22" y="216" class="sans" font-size="10.5" fill="{t['muted']}">Source repos only &#183; excludes forks</text>
    <text x="446" y="216" text-anchor="end" class="mono" font-size="10.5" fill="{t['muted']}">Updated {esc(metrics['updated_at'])}</text>
  </g>
</svg>
"""


def main() -> int:
    try:
        raw = fetch_graphql()
        metrics = collect_metrics(raw)
    except Exception as exc:
        print(f"ERROR: failed to fetch GitHub stats: {exc}", file=sys.stderr)
        return 1

    # Guard against overwriting valid cards with blank zero data (e.g. token scope issue).
    if (
        metrics["total_contributions"] == 0
        and metrics["public_repos"] > 0
        and DARK_OUT.exists()
        and LIGHT_OUT.exists()
    ):
        print(
            "WARNING: API returned 0 contributions for an account with public repos; "
            "keeping existing stats SVGs unchanged.",
            file=sys.stderr,
        )
        return 1

    ASSETS_DIR.mkdir(parents=True, exist_ok=True)
    DARK_OUT.write_text(render_svg(metrics, "dark"), encoding="utf-8")
    LIGHT_OUT.write_text(render_svg(metrics, "light"), encoding="utf-8")

    print(
        f"Generated stats cards for {USERNAME}: "
        f"contributions={metrics['total_contributions']}, "
        f"commits={metrics['total_commits']}, "
        f"source_stars={metrics['source_stars']}, "
        f"projects={metrics['project_count']}, "
        f"public_repos={metrics['public_repos']}, "
        f"languages={[l['name'] for l in metrics['languages']]}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
