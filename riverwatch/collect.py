"""Take one snapshot: watchlist gauges + national flood scan -> data/, charts/, README.

Run with:  python -m riverwatch.collect
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

from . import nwps, render, store
from .config import CATEGORY_STYLE, TILES, UNKNOWN_STYLE, WATCHLIST

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"
CHARTS = ROOT / "charts"


def log(msg: str) -> None:
    print(msg, flush=True)


def collect_watchlist() -> list[dict]:
    summaries = []
    for lid in WATCHLIST:
        nwps.pause()
        try:
            meta = nwps.gauge(lid)
        except Exception as err:  # keep going: one bad gauge shouldn't sink the run
            log(f"  ! {lid}: gauge lookup failed: {err}")
            continue
        try:
            sf = nwps.stageflow(lid)
        except Exception as err:
            log(f"  ! {lid}: no stage/flow series: {err}")
            sf = None
        rows, added = store.merge_readings(DATA / "readings" / f"{lid}.csv", store.hourly_rows(sf))
        summary = render.summarize_gauge(meta, sf, rows)
        color = CATEGORY_STYLE.get(summary["category"], UNKNOWN_STYLE)[2]
        (CHARTS / f"{lid}.svg").write_text(
            render.sparkline_svg([s for _, s in summary["series"]], color) + "\n"
        )
        log(f"  {lid}: {summary['name']}: {summary['stage']} {summary['unit']} "
            f"({summary['category']}), +{added} new hourly rows")
        summaries.append(summary)
    return summaries


def collect_national() -> tuple[dict, list[dict]]:
    seen: dict[str, dict] = {}
    ok = 0

    def scan(boxes: list[tuple]) -> list[tuple]:
        nonlocal ok
        failed = []
        for box in boxes:
            nwps.pause()
            try:
                for g in nwps.gauges_in_box(*box):
                    if g.get("lid"):
                        seen[g["lid"]] = g
                ok += 1
            except Exception as err:
                log(f"  ! tile {TILES.index(box) + 1}/{len(TILES)} {box} failed: {err}")
                failed.append(box)
        return failed

    failed = scan(list(TILES))
    if failed:  # usually rate limiting: rest, then give those tiles one more chance
        log(f"  retrying {len(failed)} tile(s) after a cool-down")
        nwps.cooldown()
        scan(failed)
    summary, flooding = render.summarize_national(list(seen.values()))
    summary.update(tiles_ok=ok, tiles_total=len(TILES))
    log(f"  national: {len(seen)} gauges, {ok}/{len(TILES)} tiles, "
        f"{summary['in_flood']} in flood, {summary['action']} at action stage")
    return summary, flooding


def main() -> int:
    now = store.utc_now()
    stamp = f"{now:%Y-%m-%dT%H:%MZ}"
    CHARTS.mkdir(parents=True, exist_ok=True)

    log("Watchlist:")
    gauges = collect_watchlist()
    log("National scan:")
    national, flooding = collect_national()

    if not gauges and not national["tiles_ok"]:
        log("Nothing could be fetched; the NWPS API may be down. Leaving files untouched.")
        return 1

    history = store.read_rows(DATA / "national_history.csv")
    if national["tiles_ok"]:
        history = store.append_national(DATA / "national_history.csv", {"snapshot_utc": stamp, **national})
        store.write_json(DATA / "flooding_now.json", {"snapshot_utc": stamp, "gauges": flooding})
    (CHARTS / "national_trend.svg").write_text(render.trend_svg(history) + "\n")

    store.write_json(DATA / "latest.json", {
        "snapshot_utc": stamp,
        "watchlist": [
            {k: g[k] for k in ("lid", "name", "state", "category", "stage", "unit",
                               "valid_time", "flood_stage", "change_24h",
                               "forecast_peak", "forecast_peak_time")}
            for g in gauges
        ],
    })

    readme_path = ROOT / "README.md"
    block = render.render_status(now, len(history), national, flooding, gauges)
    readme_path.write_text(render.update_readme(readme_path.read_text(), block))

    if national["tiles_ok"]:
        msg = (f"📈 Snapshot {now:%Y-%m-%d %H:%M} UTC · {national['in_flood']} US gauges in flood, "
               f"{national['action']} at action stage")
    else:
        msg = f"📈 Snapshot {now:%Y-%m-%d %H:%M} UTC · watchlist only"
    log(msg)
    if os.environ.get("GITHUB_OUTPUT"):
        with open(os.environ["GITHUB_OUTPUT"], "a") as f:
            f.write(f"message={msg}\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
