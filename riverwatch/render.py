"""Turn collected data into gauge summaries, SVG charts and the README status block."""

from __future__ import annotations

from datetime import datetime, timedelta

from .config import CATEGORY_STYLE, FLOOD_LEVELS, SPARKLINE_DAYS, UNKNOWN_STYLE
from .nwps import value

README_START = "<!-- riverwatch:start -->"
README_END = "<!-- riverwatch:end -->"
GAUGE_URL = "https://water.noaa.gov/gauges/{lid}"


def style(category: str) -> tuple[str, str, str]:
    return CATEGORY_STYLE.get(category, UNKNOWN_STYLE)


def parse_time(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00"))


def fmt_time(s: str | None) -> str:
    if not s or s.startswith("0001"):  # NWPS uses 0001-01-01 for "no time"
        return "—"
    t = parse_time(s)
    return f"{t:%b} {t.day}, {t:%H:%M} UTC"


def plural(n: int, word: str) -> str:
    return f"**{n:,}** {word}{'' if n == 1 else 's'}"


def fmt_num(x: float) -> str:
    return f"{x:,.2f}".rstrip("0").rstrip(".") if abs(x) < 1000 else f"{x:,.0f}"


def clean(text: str, limit: int = 140) -> str:
    text = " ".join((text or "").split()).replace("|", "/")
    if len(text) <= limit:
        return text
    return text[:limit].rsplit(" ", 1)[0].rstrip(",;:.") + "…"


# ---------------------------------------------------------------- summaries

def summarize_gauge(meta: dict, stageflow: dict | None, rows: list[dict]) -> dict:
    observed = (meta.get("status") or {}).get("observed") or {}
    flood = meta.get("flood") or {}
    categories = flood.get("categories") or {}
    thresholds = {
        level: value((categories.get(level) or {}).get("stage")) for level in FLOOD_LEVELS
    }
    stage = value(observed.get("primary"))
    unit = observed.get("primaryUnit") or flood.get("stageUnits") or "ft"
    flood_stage = thresholds.get("minor")

    impacts = sorted(
        (value(i.get("stage")), clean(i.get("statement", "")))
        for i in flood.get("impacts") or []
        if value(i.get("stage")) is not None and i.get("statement")
    )
    impact_now = impact_next = None
    if stage is not None:
        below = [i for i in impacts if i[0] <= stage]
        above = [i for i in impacts if i[0] > stage]
        impact_now = below[-1] if below else None
        impact_next = above[0] if above else None

    series = [(r["hour_utc"], float(r["stage"])) for r in rows if r.get("stage")]
    change_24h = None
    if series:
        last_time = parse_time(series[-1][0])
        earlier = [s for t, s in series if parse_time(t) <= last_time - timedelta(hours=24)]
        if earlier:
            change_24h = series[-1][1] - earlier[-1]
        cutoff = last_time - timedelta(days=SPARKLINE_DAYS)
        series = [(t, s) for t, s in series if parse_time(t) >= cutoff]

    # Forecast series start at issue time, which can be hours before the latest
    # observation; only points after "now" (the latest reading) are a forecast.
    forecast_peak = forecast_peak_time = None
    forecast = ((stageflow or {}).get("forecast") or {}).get("data") or []
    after = observed.get("validTime") if stage is not None else None
    if not after and series:
        after = series[-1][0]
    points = [(value(p.get("primary")), p.get("validTime")) for p in forecast]
    points = [p for p in points if p[0] is not None and p[1]
              and (not after or parse_time(p[1]) > parse_time(after))]
    if points:
        forecast_peak, forecast_peak_time = max(points, key=lambda p: p[0])

    return {
        "lid": meta.get("lid"),
        "name": meta.get("name", meta.get("lid")),
        "state": (meta.get("state") or {}).get("abbreviation", ""),
        "category": observed.get("floodCategory") or "unknown",
        "stage": stage,
        "unit": unit,
        "valid_time": observed.get("validTime") if stage is not None else None,
        "flood_stage": flood_stage,
        "thresholds": thresholds,
        "pct_of_flood": (stage / flood_stage) if stage is not None and flood_stage else None,
        "change_24h": change_24h,
        "forecast_peak": forecast_peak,
        "forecast_peak_time": forecast_peak_time,
        "impact_now": impact_now,
        "impact_next": impact_next,
        "series": series,
    }


def summarize_national(gauges: list[dict]) -> tuple[dict, list[dict]]:
    """Count gauges by flood category; list every gauge at action stage or above."""
    counts = {level: 0 for level in FLOOD_LEVELS}
    reporting = 0
    flooding = []
    for g in gauges:
        observed = (g.get("status") or {}).get("observed") or {}
        category = observed.get("floodCategory")
        if category in counts or category == "no_flooding":
            reporting += 1
        if category in counts:
            counts[category] += 1
            flooding.append({
                "lid": g.get("lid"),
                "name": g.get("name"),
                "state": (g.get("state") or {}).get("abbreviation", ""),
                "category": category,
                "stage": value(observed.get("primary")),
                "unit": observed.get("primaryUnit") or "",
                "valid_time": observed.get("validTime"),
            })
    rank = {level: i for i, level in enumerate(FLOOD_LEVELS)}
    flooding.sort(key=lambda f: (rank[f["category"]], f["state"], f["name"] or ""))
    summary = {
        "reporting": reporting,
        **counts,
        "in_flood": counts["minor"] + counts["moderate"] + counts["major"],
    }
    return summary, flooding


# ---------------------------------------------------------------- charts

def sparkline_svg(values: list[float], color: str, width: int = 160, height: int = 36) -> str:
    pad = 3
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">'
    )
    if not values:
        mid = height / 2
        return (head + f'<line x1="{pad}" y1="{mid}" x2="{width - pad}" y2="{mid}" '
                f'stroke="#8c959f" stroke-dasharray="3 3"/></svg>')
    lo, hi = min(values), max(values)
    span = max(hi - lo, 0.1)
    n = len(values)

    def xy(i: int, v: float) -> tuple[float, float]:
        x = pad + (width - 2 * pad) * (i / (n - 1) if n > 1 else 1)
        y = height - pad - (height - 2 * pad) * ((v - lo) / span)
        return round(x, 1), round(y, 1)

    pts = [xy(i, v) for i, v in enumerate(values)]
    line = " ".join(f"{x},{y}" for x, y in pts)
    area = f"{pts[0][0]},{height - pad} {line} {pts[-1][0]},{height - pad}"
    ex, ey = pts[-1]
    return (
        head
        + f'<polygon points="{area}" fill="{color}" fill-opacity="0.12"/>'
        + f'<polyline points="{line}" fill="none" stroke="{color}" stroke-width="1.6" '
          f'stroke-linejoin="round" stroke-linecap="round"/>'
        + f'<circle cx="{ex}" cy="{ey}" r="2.6" fill="{color}"/></svg>'
    )


def trend_svg(history: list[dict], width: int = 720, height: int = 150) -> str:
    """Line chart of how many gauges were at or above minor flood, per snapshot."""
    left, right, top, bottom = 44, 12, 26, 26
    font = 'font-family="-apple-system,Segoe UI,Helvetica,Arial,sans-serif"'
    # Partial scans (some tiles failed) undercount, so they're left off the trend.
    complete = [r for r in history if r.get("tiles_ok", "") == r.get("tiles_total", "")]
    pts = [(r["snapshot_utc"], int(r["in_flood"])) for r in complete if r.get("in_flood") not in (None, "")]
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
        f'<text x="{left}" y="15" font-size="12" fill="#8c959f" {font}>'
        f'US river gauges at or above flood stage, per snapshot</text>',
    ]
    if not pts:
        out.append("</svg>")
        return "".join(out)
    ymax = max(max(v for _, v in pts), 1)
    plot_w, plot_h = width - left - right, height - top - bottom
    n = len(pts)

    def xy(i: int, v: int) -> tuple[float, float]:
        x = left + plot_w * (i / (n - 1) if n > 1 else 0.5)
        y = top + plot_h * (1 - v / ymax)
        return round(x, 1), round(y, 1)

    coords = [xy(i, v) for i, (_, v) in enumerate(pts)]
    out.append(f'<line x1="{left}" y1="{top + plot_h}" x2="{width - right}" y2="{top + plot_h}" stroke="#d0d7de"/>')
    out.append(f'<text x="{left - 6}" y="{top + 4}" font-size="11" text-anchor="end" fill="#8c959f" {font}>{ymax}</text>')
    out.append(f'<text x="{left - 6}" y="{top + plot_h + 4}" font-size="11" text-anchor="end" fill="#8c959f" {font}>0</text>')
    if n > 1:
        out.append(
            f'<polyline points="{" ".join(f"{x},{y}" for x, y in coords)}" fill="none" '
            f'stroke="#cf222e" stroke-width="2" stroke-linejoin="round"/>'
        )
    x, y = coords[-1]
    out.append(f'<circle cx="{x}" cy="{y}" r="3.5" fill="#cf222e"/>')
    first, last = parse_time(pts[0][0]), parse_time(pts[-1][0])
    out.append(f'<text x="{left}" y="{height - 6}" font-size="11" fill="#8c959f" {font}>{first:%b} {first.day}, {first:%Y}</text>')
    if n > 1:
        out.append(f'<text x="{width - right}" y="{height - 6}" font-size="11" text-anchor="end" fill="#8c959f" {font}>{last:%b} {last.day}, {last:%Y}</text>')
    out.append("</svg>")
    return "".join(out)


# ---------------------------------------------------------------- README

def _change(c: float | None, unit: str) -> str:
    if c is None:
        return "—"
    if abs(c) < 0.05:
        return "→ steady"
    return f"{'↑' if c > 0 else '↓'} {fmt_num(abs(c))} {unit}"


def _meaning(g: dict) -> str:
    if g["impact_now"]:
        stage, text = g["impact_now"]
        return f"**At {fmt_num(stage)} {g['unit']}:** {text}"
    if g["impact_next"]:
        stage, text = g["impact_next"]
        return f"Next, at {fmt_num(stage)} {g['unit']}: {text}"
    return "—"


def render_status(now: datetime, snapshot_no: int, national: dict | None,
                  flooding: list[dict], gauges: list[dict]) -> str:
    lines = [
        README_START,
        "## 🌊 Live status",
        "",
        f"_Last updated **{now:%b} {now.day}, {now:%Y} at {now:%H:%M} UTC** · "
        f"snapshot #{snapshot_no} · updates every 12 hours_",
        "",
        "### Across the US right now",
        "",
    ]
    if national and national.get("tiles_ok"):
        partial = national["tiles_ok"] < national["tiles_total"]
        lines.append(
            f"{plural(national['major'], 'gauge')} in major flood · **{national['moderate']}** moderate · "
            f"**{national['minor']}** minor · **{national['action']}** at action stage "
            f"_(of {national['reporting']:,} gauges reporting"
            + (", partial scan" if partial else "") + ")_"
        )
        lines += ["", '<img src="charts/national_trend.svg" alt="US gauges at or above flood stage over time">', ""]
        if flooding:
            shown = flooding[:15]
            lines += ["| | Gauge | Level | Observed |", "|---|---|---|---|"]
            for f in shown:
                emoji, label, _ = style(f["category"])
                level = f"{fmt_num(f['stage'])} {f['unit']}" if f["stage"] is not None else "—"
                lines.append(
                    f"| {emoji} {label} | [{f['name']}]({GAUGE_URL.format(lid=f['lid'])}), {f['state']} "
                    f"| {level} | {fmt_time(f['valid_time'])} |"
                )
            if len(flooding) > len(shown):
                lines.append(f"\n_…and {len(flooding) - len(shown)} more in [`data/flooding_now.json`](data/flooding_now.json)._")
        else:
            lines.append("No gauges are at action stage or above right now. 🎉")
    else:
        lines.append("_The national scan didn't complete this run; it will retry in 12 hours._")

    lines += [
        "",
        "### Watchlist",
        "",
        "| | River gauge | Now | 24 h | Flood stage | Last 30 days | Forecast peak | What this level means |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for g in gauges:
        emoji, label, _ = style(g["category"])
        now_txt = f"**{fmt_num(g['stage'])} {g['unit']}**" if g["stage"] is not None else "—"
        if g["flood_stage"]:
            flood_txt = f"{fmt_num(g['flood_stage'])} {g['unit']}"
            if g["pct_of_flood"] is not None:
                flood_txt += f" ({g['pct_of_flood']:.0%})"
        else:
            flood_txt = "—"
        if g["forecast_peak"] is not None:
            fc = f"{fmt_num(g['forecast_peak'])} {g['unit']}<br><sub>{fmt_time(g['forecast_peak_time'])}</sub>"
        else:
            fc = "—"
        lines.append(
            f"| {emoji} | [{g['name']}]({GAUGE_URL.format(lid=g['lid'])}), {g['state']}<br><sub>{label}</sub> "
            f"| {now_txt} | {_change(g['change_24h'], g['unit'])} | {flood_txt} "
            f'| <img src="charts/{g["lid"]}.svg" width="160" height="36" alt="30-day trend"> '
            f"| {fc} | {_meaning(g)} |"
        )
    lines += [
        "",
        "🟢 normal · 🟡 action stage · 🟠 minor flood · 🔴 moderate flood · 🟣 major flood · ⚪ no current data",
        README_END,
    ]
    return "\n".join(lines)


def update_readme(readme: str, block: str) -> str:
    start, end = readme.find(README_START), readme.find(README_END)
    if start == -1 or end == -1:
        return readme.rstrip() + "\n\n" + block + "\n"
    return readme[:start] + block + readme[end + len(README_END):]
