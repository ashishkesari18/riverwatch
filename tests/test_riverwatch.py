"""Offline tests. Fixtures are real NWPS responses (trimmed); no network needed."""

import copy
import json
import shutil
import tempfile
import unittest
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from pathlib import Path
from unittest import mock

from riverwatch import collect, nwps, render, store

FIX = Path(__file__).parent / "fixtures"
META = json.loads((FIX / "gauge_BRKM2.json").read_text())
STAGEFLOW = json.loads((FIX / "stageflow_BRKM2.json").read_text())
BBOX = json.loads((FIX / "gauges_bbox.json").read_text())["gauges"]


class TestParsing(unittest.TestCase):
    def test_missing_value_sentinels(self):
        self.assertIsNone(nwps.value(-999))
        self.assertIsNone(nwps.value(-9999))
        self.assertIsNone(nwps.value(None))
        self.assertIsNone(nwps.value("n/a"))
        self.assertEqual(nwps.value(-0.64), -0.64)

    def test_hourly_downsampling_keeps_latest_reading_per_hour(self):
        rows = store.hourly_rows(STAGEFLOW)
        times = [p["validTime"] for p in STAGEFLOW["observed"]["data"]]
        self.assertEqual(len(rows), len({t[:13] for t in times}))
        first_hour = times[0][:13]
        in_hour = sorted((p for p in STAGEFLOW["observed"]["data"] if p["validTime"][:13] == first_hour),
                         key=lambda p: p["validTime"])
        self.assertEqual(rows[first_hour + ":00Z"]["stage"], f"{in_hour[-1]['primary']:g}")

    def test_hourly_rows_skip_missing_values(self):
        sf = {"observed": {"primaryUnits": "ft", "secondaryUnits": "kcfs", "data": [
            {"validTime": "2026-12-01T10:05:00Z", "primary": -999, "secondary": -999},
            {"validTime": "2026-12-01T11:05:00Z", "primary": 3.2, "secondary": -999},
        ]}}
        rows = store.hourly_rows(sf)
        self.assertEqual(list(rows), ["2026-12-01T11:00Z"])
        self.assertEqual(rows["2026-12-01T11:00Z"]["flow"], "")
        self.assertEqual(store.hourly_rows(None), {})


class TestClient(unittest.TestCase):
    """The API client must ride out rate limits but give up on real errors."""

    @staticmethod
    def http_error(code, retry_after=None):
        import email.message
        import urllib.error
        headers = email.message.Message()
        if retry_after is not None:
            headers["Retry-After"] = str(retry_after)
        return urllib.error.HTTPError("https://x", code, "err", headers, None)

    @staticmethod
    def ok_response(payload):
        import io
        response = mock.MagicMock()
        response.__enter__.return_value = io.BytesIO(json.dumps(payload).encode())
        return response

    def test_rate_limit_is_retried_using_retry_after(self):
        responses = [self.http_error(429, retry_after=7), self.ok_response({"gauges": []})]
        with mock.patch("urllib.request.urlopen", side_effect=responses), \
             mock.patch("time.sleep") as sleep:
            self.assertEqual(nwps.get_json("/gauges"), {"gauges": []})
        sleep.assert_called_once_with(7)

    def test_404_is_not_retried(self):
        with mock.patch("urllib.request.urlopen", side_effect=[self.http_error(404)]), \
             mock.patch("time.sleep") as sleep:
            with self.assertRaises(nwps.NotFound):
                nwps.get_json("/gauges/NOPE1")
        sleep.assert_not_called()

    def test_gives_up_after_retries(self):
        import urllib.error
        with mock.patch("urllib.request.urlopen", side_effect=[self.http_error(503)] * 3), \
             mock.patch("time.sleep"):
            with self.assertRaises(urllib.error.HTTPError):
                nwps.get_json("/gauges", retries=3)


class TestStorage(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())

    def tearDown(self):
        shutil.rmtree(self.tmp)

    def test_merge_is_idempotent(self):
        path = self.tmp / "readings" / "BRKM2.csv"
        new = store.hourly_rows(STAGEFLOW)
        rows1, added1 = store.merge_readings(path, new)
        rows2, added2 = store.merge_readings(path, new)
        self.assertEqual(added1, len(new))
        self.assertEqual(added2, 0)
        self.assertEqual(rows1, rows2)

    def test_national_history_replaces_same_snapshot(self):
        path = self.tmp / "national_history.csv"
        store.append_national(path, {"snapshot_utc": "2026-12-01T05:23Z", "in_flood": 3})
        store.append_national(path, {"snapshot_utc": "2026-12-01T05:23Z", "in_flood": 4})
        rows = store.append_national(path, {"snapshot_utc": "2026-12-01T17:23Z", "in_flood": 5})
        self.assertEqual([r["in_flood"] for r in rows], ["4", "5"])


class TestSummaries(unittest.TestCase):
    def test_gauge_summary_from_real_response(self):
        rows = list(store.hourly_rows(STAGEFLOW).values())
        g = render.summarize_gauge(META, STAGEFLOW, rows)
        self.assertEqual(g["lid"], "BRKM2")
        self.assertEqual(g["state"], "MD")
        self.assertEqual(g["category"], "no_flooding")
        self.assertEqual(g["stage"], 4.39)
        self.assertEqual(g["flood_stage"], 10)
        self.assertAlmostEqual(g["pct_of_flood"], 0.439)
        # 4.39 ft is past the 3.5 ft boater-caution level and below the 4.5 ft danger level
        self.assertEqual(g["impact_now"][0], 3.5)
        self.assertEqual(g["impact_next"][0], 4.5)
        self.assertIsNotNone(g["change_24h"])
        self.assertIsNone(g["forecast_peak"])

    def test_forecast_peak(self):
        sf = copy.deepcopy(STAGEFLOW)
        sf["forecast"] = {"data": [
            {"validTime": "2026-12-01T18:00:00Z", "primary": 9.9},  # before the latest reading: ignored
            {"validTime": "2026-12-02T00:00:00Z", "primary": 5.1},
            {"validTime": "2026-12-02T12:00:00Z", "primary": 6.4},
            {"validTime": "2026-12-03T00:00:00Z", "primary": -999},
        ]}
        g = render.summarize_gauge(META, sf, [])
        self.assertEqual((g["forecast_peak"], g["forecast_peak_time"]), (6.4, "2026-12-02T12:00:00Z"))

    def test_out_of_service_gauge(self):
        meta = copy.deepcopy(META)
        meta["status"]["observed"].update(primary=-999, floodCategory="out_of_service")
        g = render.summarize_gauge(meta, None, [])
        self.assertIsNone(g["stage"])
        self.assertIsNone(g["impact_now"])
        self.assertIn("⚪", render.render_status(datetime.now(timezone.utc), 1, None, [], [g]))

    def test_national_counts(self):
        summary, flooding = render.summarize_national(BBOX)
        cats = [g["status"]["observed"]["floodCategory"] for g in BBOX]
        self.assertEqual(summary["reporting"], sum(c in ("no_flooding", "action", "minor", "moderate", "major") for c in cats))
        self.assertEqual(len(flooding), sum(c in ("action", "minor", "moderate", "major") for c in cats))
        fake = copy.deepcopy(BBOX[:3])
        for g, c in zip(fake, ["action", "major", "minor"]):
            g["status"]["observed"]["floodCategory"] = c
        summary, flooding = render.summarize_national(fake)
        self.assertEqual([f["category"] for f in flooding], ["major", "minor", "action"])
        self.assertEqual(summary["in_flood"], 2)


class TestRendering(unittest.TestCase):
    def test_svgs_are_valid_xml(self):
        for values in ([], [4.4], [4.4, 4.5, 4.1, 4.39]):
            ET.fromstring(render.sparkline_svg(values, "#1a7f37"))
        for hist in ([], [{"snapshot_utc": "2026-12-01T05:23Z", "in_flood": "3"}],
                     [{"snapshot_utc": "2026-12-01T05:23Z", "in_flood": "3"},
                      {"snapshot_utc": "2026-12-01T17:23Z", "in_flood": "0"}]):
            ET.fromstring(render.trend_svg(hist))

    def test_readme_block_is_replaced_in_place(self):
        readme = f"# Title\n\nintro\n\n{render.README_START}\nold\n{render.README_END}\n\n## Footer\n"
        out = render.update_readme(readme, f"{render.README_START}\nnew\n{render.README_END}")
        self.assertIn("intro", out)
        self.assertIn("## Footer", out)
        self.assertIn("new", out)
        self.assertNotIn("old", out)

    def test_pipes_in_impact_text_do_not_break_the_table(self):
        self.assertNotIn("|", render.clean("a | b"))
        self.assertTrue(render.clean("word " * 100).endswith("…"))


class TestEndToEnd(unittest.TestCase):
    """Run a full snapshot against the fixtures in a temporary checkout."""

    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        (self.tmp / "README.md").write_text(f"# riverwatch\n\n{render.README_START}\n{render.README_END}\n")
        self.patches = [
            mock.patch.object(collect, "ROOT", self.tmp),
            mock.patch.object(collect, "DATA", self.tmp / "data"),
            mock.patch.object(collect, "CHARTS", self.tmp / "charts"),
            mock.patch.object(collect, "WATCHLIST", ["BRKM2", "NOPE1"]),
            mock.patch.object(collect, "TILES", [(0, 0, 1, 1), (1, 1, 2, 2)]),
            mock.patch.object(nwps, "gauge", side_effect=self.fake_gauge),
            mock.patch.object(nwps, "stageflow", return_value=STAGEFLOW),
            mock.patch.object(nwps, "gauges_in_box", side_effect=[BBOX, BBOX[:5], BBOX, BBOX[:5]]),
            mock.patch.object(nwps, "pause"),
            mock.patch.object(nwps, "cooldown"),
        ]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        shutil.rmtree(self.tmp)

    @staticmethod
    def fake_gauge(lid):
        if lid == "NOPE1":
            raise nwps.NotFound(lid)
        return META

    def test_snapshot_writes_everything_and_reruns_cleanly(self):
        self.assertEqual(collect.main(), 0)
        for rel in ("data/readings/BRKM2.csv", "data/national_history.csv", "data/flooding_now.json",
                    "data/latest.json", "charts/BRKM2.svg", "charts/national_trend.svg"):
            self.assertTrue((self.tmp / rel).exists(), rel)
        readme = (self.tmp / "README.md").read_text()
        self.assertIn("Potomac River near Washington DC", readme)
        self.assertIn("of 26 gauges reporting", readme)
        rows_before = (self.tmp / "data/readings/BRKM2.csv").read_text()
        self.assertEqual(collect.main(), 0)  # same minute, same data: nothing duplicated
        self.assertEqual((self.tmp / "data/readings/BRKM2.csv").read_text(), rows_before)
        self.assertEqual(len(store.read_rows(self.tmp / "data/national_history.csv")), 1)

    def test_failed_tile_gets_a_second_chance(self):
        import urllib.error
        limited = urllib.error.HTTPError("https://x", 429, "Too Many Requests", None, None)
        with mock.patch.object(nwps, "gauges_in_box", side_effect=[limited, BBOX[:5], BBOX]):
            national, _ = collect.collect_national()
        self.assertEqual((national["tiles_ok"], national["tiles_total"]), (2, 2))
        nwps.cooldown.assert_called_once()

    def test_total_outage_changes_nothing(self):
        with mock.patch.object(nwps, "gauge", side_effect=OSError("down")), \
             mock.patch.object(nwps, "gauges_in_box", side_effect=OSError("down")):
            self.assertEqual(collect.main(), 1)
        self.assertFalse((self.tmp / "data").exists())


if __name__ == "__main__":
    unittest.main()
