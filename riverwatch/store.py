"""Flat-file storage: one CSV per gauge plus a national history table.

Loads are incremental and idempotent: observations are bucketed by UTC hour and
merged by that key, so re-running a snapshot never duplicates rows, and a
revised reading for an hour replaces the old one.
"""

from __future__ import annotations

import csv
import json
from datetime import datetime, timezone
from pathlib import Path

from .nwps import value

READING_FIELDS = ["hour_utc", "stage", "stage_unit", "flow", "flow_unit"]
NATIONAL_FIELDS = [
    "snapshot_utc", "reporting", "action", "minor", "moderate", "major",
    "in_flood", "tiles_ok", "tiles_total",
]


def hour_key(valid_time: str) -> str:
    """'2026-12-01T20:50:00Z' -> '2026-12-01T20:00Z'"""
    return valid_time[:13] + ":00Z"


def hourly_rows(stageflow: dict) -> dict[str, dict]:
    """Downsample NWPS observations (every 5-15 min) to one row per UTC hour.

    The latest observation inside each hour wins.
    """
    observed = (stageflow or {}).get("observed") or {}
    stage_unit = observed.get("primaryUnits") or ""
    flow_unit = observed.get("secondaryUnits") or ""
    rows: dict[str, dict] = {}
    for point in sorted(observed.get("data") or [], key=lambda p: p.get("validTime", "")):
        stage = value(point.get("primary"))
        if stage is None or not point.get("validTime"):
            continue
        flow = value(point.get("secondary"))
        key = hour_key(point["validTime"])
        rows[key] = {
            "hour_utc": key,
            "stage": f"{stage:g}",
            "stage_unit": stage_unit,
            "flow": "" if flow is None else f"{flow:g}",
            "flow_unit": flow_unit if flow is not None else "",
        }
    return rows


def merge_readings(path: Path, new_rows: dict[str, dict]) -> tuple[list[dict], int]:
    """Merge new hourly rows into a gauge CSV. Returns (all rows, rows added)."""
    existing: dict[str, dict] = {}
    if path.exists():
        with path.open(newline="") as f:
            for row in csv.DictReader(f):
                existing[row["hour_utc"]] = row
    added = sum(1 for key in new_rows if key not in existing)
    existing.update(new_rows)
    rows = [existing[k] for k in sorted(existing)]
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=READING_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return rows, added


def read_rows(path: Path) -> list[dict]:
    if not path.exists():
        return []
    with path.open(newline="") as f:
        return list(csv.DictReader(f))


def append_national(path: Path, row: dict) -> list[dict]:
    rows = [r for r in read_rows(path) if r["snapshot_utc"] != row["snapshot_utc"]]
    rows.append({k: str(row.get(k, "")) for k in NATIONAL_FIELDS})
    rows.sort(key=lambda r: r["snapshot_utc"])
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=NATIONAL_FIELDS)
        writer.writeheader()
        writer.writerows(rows)
    return rows


def write_json(path: Path, data) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n")


def utc_now() -> datetime:
    return datetime.now(timezone.utc).replace(second=0, microsecond=0)
