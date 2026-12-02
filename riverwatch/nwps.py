"""Small client for NOAA's National Water Prediction Service API (no key needed)."""

from __future__ import annotations

import json
import time
import urllib.error
import urllib.parse
import urllib.request

BASE_URL = "https://api.water.noaa.gov/nwps/v1"
USER_AGENT = "riverwatch/1.0 (+https://github.com/ashishkesari18/riverwatch)"
MISSING = -900  # NWPS uses -999 / -9999 as "no value"


class NotFound(Exception):
    """The API answered 404 for this gauge."""


def get_json(path: str, params: dict | None = None, timeout: int = 120, retries: int = 3):
    url = BASE_URL + path
    if params:
        url += "?" + urllib.parse.urlencode(params)
    request = urllib.request.Request(
        url, headers={"User-Agent": USER_AGENT, "Accept": "application/json"}
    )
    for attempt in range(1, retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return json.load(response)
        except urllib.error.HTTPError as err:
            if err.code == 404:
                raise NotFound(path) from err
            if attempt == retries or err.code < 500:
                raise
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError):
            if attempt == retries:
                raise
        time.sleep(5 * attempt)  # back off: 5 s, 10 s, ...
    raise RuntimeError("unreachable")


def gauge(lid: str) -> dict:
    return get_json(f"/gauges/{lid}")


def stageflow(lid: str) -> dict:
    return get_json(f"/gauges/{lid}/stageflow")


def gauges_in_box(xmin: float, ymin: float, xmax: float, ymax: float) -> list[dict]:
    data = get_json(
        "/gauges",
        {
            "bbox.xmin": xmin,
            "bbox.ymin": ymin,
            "bbox.xmax": xmax,
            "bbox.ymax": ymax,
            "srid": "EPSG_4326",
        },
    )
    return data.get("gauges", [])


def value(x) -> float | None:
    """Return a measurement, or None for NWPS's missing-value sentinels."""
    if x is None:
        return None
    try:
        x = float(x)
    except (TypeError, ValueError):
        return None
    return None if x <= MISSING else x
