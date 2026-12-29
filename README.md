# 🌊 riverwatch

[![collect](https://github.com/ashishkesari18/riverwatch/actions/workflows/collect.yml/badge.svg)](https://github.com/ashishkesari18/riverwatch/actions/workflows/collect.yml)
[![tests](https://github.com/ashishkesari18/riverwatch/actions/workflows/tests.yml/badge.svg)](https://github.com/ashishkesari18/riverwatch/actions/workflows/tests.yml)
![Python](https://img.shields.io/badge/python-3.11+-3776AB?logo=python&logoColor=white)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![Data](https://img.shields.io/badge/data-NOAA%20NWPS-0b5394)

**A self-running data pipeline that tracks US river levels and flooding, every 12 hours.**

Twice a day a GitHub Actions job pulls live readings from NOAA's
[National Water Prediction Service](https://water.noaa.gov), scans every river gauge
in the country for flooding, appends the results to a growing dataset in this repo,
and redraws the dashboard below. No servers, no API keys, no cost.

<!-- riverwatch:start -->
## 🌊 Live status

_Last updated **Dec 29, 2026 at 13:44 UTC** · snapshot #48 · updates every 12 hours_

### Across the US right now

**11** gauges in major flood · **16** moderate · **85** minor · **197** at action stage _(of 7,200 gauges reporting)_

<img src="charts/national_trend.svg" alt="US gauges at or above flood stage over time">

| | Gauge | Level | Observed |
|---|---|---|---|
| 🟣 Major flood | [St. Johns River above Lake Harney](https://water.noaa.gov/gauges/GENF1), FL | 10.73 ft | Dec 29, 12:30 UTC |
| 🟣 Major flood | [St. Johns River near Deland](https://water.noaa.gov/gauges/DLAF1), FL | 5.69 ft | Dec 29, 12:30 UTC |
| 🟣 Major flood | [Withlacoochee River near Pinetta - CR 150 (in NAVD88)](https://water.noaa.gov/gauges/PINF1), FL | 84.25 ft | Dec 29, 12:30 UTC |
| 🟣 Major flood | [Alapaha River at Statenville](https://water.noaa.gov/gauges/STNG1), GA | 103.33 ft | Dec 29, 12:45 UTC |
| 🟣 Major flood | [Satilla River at GA-158 above Millwood](https://water.noaa.gov/gauges/TMOG1), GA | 19.03 ft | Dec 29, 12:30 UTC |
| 🟣 Major flood | [Satilla River near Waycross](https://water.noaa.gov/gauges/AYSG1), GA | 20.95 ft | Dec 29, 13:00 UTC |
| 🟣 Major flood | [Withlacoochee River near Quitman (US 84)](https://water.noaa.gov/gauges/QUTG1), GA | 113 ft | Dec 29, 13:00 UTC |
| 🟣 Major flood | [Devils Lake near Devils Lake](https://water.noaa.gov/gauges/DCBN8), ND | 49.75 ft | Dec 29, 13:00 UTC |
| 🟣 Major flood | [Eastern Stump Lake near Lakota](https://water.noaa.gov/gauges/ESLN8), ND | 49.69 ft | Dec 29, 12:15 UTC |
| 🟣 Major flood | [Pawtuxet River at Cranston](https://water.noaa.gov/gauges/CRAR1), RI | 14.04 ft | Dec 29, 12:45 UTC |
| 🟣 Major flood | [Thalia Creek at Route 58 in Thalia](https://water.noaa.gov/gauges/THAV2), VA | 9.17 ft | Dec 29, 10:00 UTC |
| 🔴 Moderate flood | [Blue Spring at Blue Springs near Madison (in NAVD88)](https://water.noaa.gov/gauges/BLSF1), FL | 69 ft | Dec 29, 12:45 UTC |
| 🔴 Moderate flood | [Chipola River near Altha (CR 274)](https://water.noaa.gov/gauges/ALTF1), FL | 28.62 ft | Dec 29, 13:00 UTC |
| 🔴 Moderate flood | [Choctawhatchee River near Bruce-Ebro (SR 20)](https://water.noaa.gov/gauges/BRUF1), FL | 17.86 ft | Dec 29, 12:45 UTC |
| 🔴 Moderate flood | [St. Johns River at Astor](https://water.noaa.gov/gauges/ASTF1), FL | 3.85 ft | Dec 29, 12:30 UTC |

_…and 294 more in [`data/flooding_now.json`](data/flooding_now.json)._

### Watchlist

| | River gauge | Now | 24 h | Flood stage | Last 30 days | Forecast peak | What this level means |
|---|---|---|---|---|---|---|---|
| 🟡 | [Potomac River near Washington DC (Little Falls)](https://water.noaa.gov/gauges/BRKM2), MD<br><sub>Action stage</sub> | **7.25 ft** | ↑ 1.01 ft | 10 ft (72%) | <img src="charts/BRKM2.svg" width="160" height="36" alt="30-day trend"> | 8.5 ft<br><sub>Dec 30, 12:00 UTC</sub> | **At 7 ft:** Upper portions of the River Trail at Great Falls National Park begin to flood and will be closed. |
| 🟢 | [Potomac River at Point of Rocks](https://water.noaa.gov/gauges/PORM2), MD<br><sub>Normal</sub> | **9.54 ft** | ↑ 2.44 ft | 16 ft (60%) | <img src="charts/PORM2.svg" width="160" height="36" alt="30-day trend"> | 12.1 ft<br><sub>Dec 30, 12:00 UTC</sub> | **At 5.5 ft:** The river reaches danger level for boaters, as defined by the State of Maryland. Conditions are extremely hazardous. |
| 🟢 | [Susquehanna River at Harrisburg](https://water.noaa.gov/gauges/HARP1), PA<br><sub>Normal</sub> | **10.4 ft** | ↑ 2.21 ft | 17 ft (61%) | <img src="charts/HARP1.svg" width="160" height="36" alt="30-day trend"> | 11.9 ft<br><sub>Dec 30, 00:00 UTC</sub> | Next, at 11 ft: Recreational use of City Island begins to be curtailed. River interests are encouraged to monitor conditions. |
| 🟢 | [Hudson River at Albany](https://water.noaa.gov/gauges/ALBN6), NY<br><sub>Normal</sub> | **6.3 ft** | ↑ 0.79 ft | 11 ft (57%) | <img src="charts/ALBN6.svg" width="160" height="36" alt="30-day trend"> | 5.3 ft<br><sub>Dec 30, 14:00 UTC</sub> | Next, at 8 ft: Water reaches the Corning Preserve. |
| 🟠 | [Connecticut River at Hartford](https://water.noaa.gov/gauges/HFDC3), CT<br><sub>Minor flood</sub> | **16.73 ft** | ↓ 0.59 ft | 16 ft (105%) | <img src="charts/HFDC3.svg" width="160" height="36" alt="30-day trend"> | 19.3 ft<br><sub>Dec 30, 12:00 UTC</sub> | **At 16 ft:** Minor flooding is expected in several low lying areas outside levee protection in Hartford, as well as downstream through Wethersfield and… |
| 🟢 | [Ohio River at Pittsburgh](https://water.noaa.gov/gauges/PTTP1), PA<br><sub>Normal</sub> | **16.08 ft** | ↓ 0.36 ft | 22 ft (73%) | <img src="charts/PTTP1.svg" width="160" height="36" alt="30-day trend"> | 16.3 ft<br><sub>Dec 29, 12:00 UTC</sub> | Next, at 18 ft: Water begins to flow onto the Monongahela Parking Wharf. |
| 🟢 | [Ohio River at Cincinnati](https://water.noaa.gov/gauges/CCNO1), OH<br><sub>Normal</sub> | **30.01 ft** | ↓ 0.73 ft | 52 ft (58%) | <img src="charts/CCNO1.svg" width="160" height="36" alt="30-day trend"> | 29.9 ft<br><sub>Dec 29, 18:00 UTC</sub> | Next, at 42 ft: Flooding encroaches Riverbend Music Center. |
| 🟢 | [Mississippi River at St. Louis](https://water.noaa.gov/gauges/EADM7), MO<br><sub>Normal</sub> | **6.25 ft** | ↓ 0.12 ft | 30 ft (21%) | <img src="charts/EADM7.svg" width="160" height="36" alt="30-day trend"> | 5.8 ft<br><sub>Dec 29, 18:00 UTC</sub> | Next, at 32 ft: Flood panels at Carr Street and Poplar Street are installed. Water will reach the base of the floodgates at Carr Street at 35 feet, and at… |
| 🟢 | [Mississippi River at Memphis](https://water.noaa.gov/gauges/MEMT1), TN<br><sub>Normal</sub> | **7.86 ft** | ↓ 0.36 ft | 34 ft (23%) | <img src="charts/MEMT1.svg" width="160" height="36" alt="30-day trend"> | 9 ft<br><sub>Jan 1, 18:00 UTC</sub> | Next, at 23 ft: In Arkansas, fields begin to flood near Poker Point Landing. Hopefield Chute begins to spread over Robinson Crusoe Road. |
| 🟢 | [Mississippi River at Vicksburg](https://water.noaa.gov/gauges/VCKM6), MS<br><sub>Normal</sub> | **20.48 ft** | ↓ 0.71 ft | 43 ft (48%) | <img src="charts/VCKM6.svg" width="160" height="36" alt="30-day trend"> | 20.3 ft<br><sub>Dec 29, 18:00 UTC</sub> | Next, at 36.5 ft: Water begins to affect the Long Lake Community. The low road to Kings Island becomes impassable. |
| 🟢 | [Mississippi River at New Orleans](https://water.noaa.gov/gauges/NORL1), LA<br><sub>Normal</sub> | **4.07 ft** | ↓ 0.45 ft | 17 ft (24%) | <img src="charts/NORL1.svg" width="160" height="36" alt="30-day trend"> | 4.2 ft<br><sub>Dec 29, 18:00 UTC</sub> | Next, at 13 ft: Strong eddies will develop below the gage at Carrollton, with increased negative impacts on navigation. |
| 🟢 | [Missouri River at Kansas City](https://water.noaa.gov/gauges/KCDM7), MO<br><sub>Normal</sub> | **8.04 ft** | ↓ 0.47 ft | 32 ft (25%) | <img src="charts/KCDM7.svg" width="160" height="36" alt="30-day trend"> | 8.6 ft<br><sub>Jan 1, 00:00 UTC</sub> | Next, at 32 ft: Minor flooding outside of levees occurs. |
| 🟢 | [Red River of the North at Fargo](https://water.noaa.gov/gauges/FGON8), ND<br><sub>Normal</sub> | **14.17 ft** | ↑ 0.14 ft | 18 ft (79%) | <img src="charts/FGON8.svg" width="160" height="36" alt="30-day trend"> | — | Next, at 17 ft: ACTION STAGE/FORECAST SERVICE STAGE. Water rises to the edge of the bike path at El Zagal bowl along Elm St N between 14th and 15th Ave… |
| 🟢 | [Columbia River at Vancouver](https://water.noaa.gov/gauges/VAPW1), WA<br><sub>Normal</sub> | **4.51 ft** | ↓ 0.28 ft | 16 ft (28%) | <img src="charts/VAPW1.svg" width="160" height="36" alt="30-day trend"> | 7.56 ft<br><sub>Dec 30, 18:00 UTC</sub> | Next, at 16 ft: expect flooding of some islands and low areas, with minor impacts for parks and trails along the river. |
| 🟢 | [Russian River at Guerneville](https://water.noaa.gov/gauges/GUEC1), CA<br><sub>Normal</sub> | **11.96 ft** | ↓ 1.43 ft | 32 ft (37%) | <img src="charts/GUEC1.svg" width="160" height="36" alt="30-day trend"> | 28.2 ft<br><sub>Dec 31, 01:00 UTC</sub> | Next, at 29 ft: Action Stage. |

🟢 normal · 🟡 action stage · 🟠 minor flood · 🔴 moderate flood · 🟣 major flood · ⚪ no current data
<!-- riverwatch:end -->

---

## How it works

```mermaid
flowchart LR
    cron(["⏰ GitHub Actions<br/>every 12 h"]) --> collect["riverwatch.collect"]
    collect -->|15 watchlist gauges| g["/gauges/{lid}<br/>/gauges/{lid}/stageflow"]
    collect -->|22 map tiles| n["/gauges?bbox=…<br/>national scan"]
    g & n --> nwps[("NOAA NWPS API")]
    collect --> csv["data/readings/*.csv<br/>hourly history per gauge"]
    collect --> hist["data/national_history.csv<br/>data/flooding_now.json"]
    collect --> svg["charts/*.svg<br/>sparklines + trend"]
    collect --> readme["README.md<br/>live status block"]
    csv & hist & svg & readme --> commit["commit as<br/>github-actions[bot]"]
```

Every run:

1. **Watchlist.** For 15 major river gauges (Potomac, Susquehanna, Hudson, Ohio, Mississippi, Missouri, Columbia and more), it fetches the current stage, official flood thresholds, NOAA's impact statements ("at 4.5 ft the river reaches danger level for boaters…") and the past 30 days of observations, plus the river forecast where NOAA issues one.
2. **National scan.** It queries the whole country in 22 bounding-box tiles (one request for everything is too slow) and counts how many gauges are at action stage or in minor, moderate or major flood.
3. **Store.** Observations are downsampled to one reading per UTC hour and merged into `data/readings/<gauge>.csv`. National counts are appended to `data/national_history.csv`.
4. **Publish.** It redraws the SVG charts and the status block above, then commits the snapshot.

## Design notes

- **Idempotent, incremental loads.** Readings are keyed by gauge and UTC hour, so re-running a snapshot never duplicates rows, and a revised NOAA reading for an hour replaces the old one.
- **Fails soft.** One broken gauge or map tile is logged and skipped, and the README notes a partial scan. If the API is completely down, the run exits non-zero and changes nothing.
- **Handles NOAA's sentinels.** NWPS reports missing values as `-999` / `-9999` and missing times as `0001-01-01`, and these never reach the data or charts.
- **Zero dependencies.** Standard-library Python only (`urllib`, `csv`, `json`) and hand-written SVG charts, so the job starts in seconds.
- **Polite to the API.** Requests run one at a time, with retries and back-off, and send an identifying User-Agent.
- **Honest commits.** Snapshots are committed by `github-actions[bot]`, not by a person.
- **Stays alive.** GitHub pauses scheduled workflows in quiet public repos after 60 days, so each run also re-enables its own workflow through the API.

## Data

| File | What's in it |
|---|---|
| [`data/readings/<LID>.csv`](data/readings) | Hourly stage (and flow, where measured) per watchlist gauge |
| [`data/national_history.csv`](data/national_history.csv) | Per snapshot: gauges reporting, counts by flood category |
| [`data/flooding_now.json`](data/flooding_now.json) | Every US gauge at action stage or above in the latest snapshot |
| [`data/latest.json`](data/latest.json) | Latest watchlist summary, handy for other projects |

Source: NOAA / National Weather Service, [National Water Prediction Service](https://water.noaa.gov) ([API docs](https://api.water.noaa.gov/nwps/v1/docs/)). NOAA data is public domain. Observations are provisional and can be revised, and this project isn't affiliated with NOAA. **For flood safety decisions, use [water.noaa.gov](https://water.noaa.gov) and your local National Weather Service office.**

## Run it yourself

```bash
git clone https://github.com/ashishkesari18/riverwatch && cd riverwatch
python3 -m riverwatch.collect        # take a snapshot (Python 3.11+, no installs)
python3 -m unittest discover -s tests # offline tests against real, recorded API responses
```

To follow different rivers, edit `WATCHLIST` in [`riverwatch/config.py`](riverwatch/config.py). Gauge IDs are shown on each gauge's page at [water.noaa.gov](https://water.noaa.gov).

## Layout

```
riverwatch/
├── config.py    # watchlist gauges, national scan tiles, flood-category styling
├── nwps.py      # tiny NOAA NWPS client: retries, back-off, sentinel handling
├── store.py     # hourly downsampling + idempotent CSV merges
├── render.py    # gauge/national summaries, SVG charts, README status block
└── collect.py   # one snapshot, end to end
tests/           # unit + end-to-end tests with recorded API fixtures
.github/workflows/
├── collect.yml  # every 12 h: collect → commit as github-actions[bot]
└── tests.yml    # on every push / PR
```

---

Built by [Ashish Kesari](https://github.com/ashishkesari18) · MIT License
