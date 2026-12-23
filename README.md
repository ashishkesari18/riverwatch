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

_Last updated **Dec 23, 2026 at 21:59 UTC** · snapshot #37 · updates every 12 hours_

### Across the US right now

**8** gauges in major flood · **4** moderate · **16** minor · **73** at action stage _(of 7,201 gauges reporting)_

<img src="charts/national_trend.svg" alt="US gauges at or above flood stage over time">

| | Gauge | Level | Observed |
|---|---|---|---|
| 🟣 Major flood | [Conejo Creek above Highway 101](https://water.noaa.gov/gauges/CNJC1), CA | 22.8 ft | Dec 23, 21:30 UTC |
| 🟣 Major flood | [Indian River near Indian River Inlet (IN MLLW)](https://water.noaa.gov/gauges/INRD1), DE | 7.04 ft | Dec 23, 21:30 UTC |
| 🟣 Major flood | [St. Johns River above Lake Harney](https://water.noaa.gov/gauges/GENF1), FL | 11.07 ft | Dec 23, 20:30 UTC |
| 🟣 Major flood | [St. Johns River at Astor](https://water.noaa.gov/gauges/ASTF1), FL | 4.01 ft | Dec 23, 20:30 UTC |
| 🟣 Major flood | [St. Johns River near Deland](https://water.noaa.gov/gauges/DLAF1), FL | 5.95 ft | Dec 23, 21:30 UTC |
| 🟣 Major flood | [St. Johns River near Sanford](https://water.noaa.gov/gauges/SNFF1), FL | 8.18 ft | Dec 23, 20:30 UTC |
| 🟣 Major flood | [Devils Lake near Devils Lake](https://water.noaa.gov/gauges/DCBN8), ND | 49.73 ft | Dec 23, 21:00 UTC |
| 🟣 Major flood | [Eastern Stump Lake near Lakota](https://water.noaa.gov/gauges/ESLN8), ND | 49.8 ft | Dec 23, 21:15 UTC |
| 🔴 Moderate flood | [Fish River (AL) near Silverhill](https://water.noaa.gov/gauges/FSHA1), AL | 13.23 ft | Dec 23, 21:30 UTC |
| 🔴 Moderate flood | [Styx River near Elsanor](https://water.noaa.gov/gauges/STXA1), AL | 15.18 ft | Dec 23, 21:00 UTC |
| 🔴 Moderate flood | [St. Johns River near Cocoa](https://water.noaa.gov/gauges/COCF1), FL | 16.54 ft | Dec 23, 21:15 UTC |
| 🔴 Moderate flood | [Snapfinger Creek at Redan Road near Glen Haven](https://water.noaa.gov/gauges/SFCG1), GA | 17.6 ft | Dec 23, 21:30 UTC |
| 🟠 Minor flood | [Port Alexander Tide Gauge at Port Alexander (MLLW datum)](https://water.noaa.gov/gauges/PLXA2), AK | 13.73 ft | Dec 23, 21:24 UTC |
| 🟠 Minor flood | [Styx River near Loxley at Smith's Landing](https://water.noaa.gov/gauges/SXLA1), AL | 19.24 ft | Dec 23, 21:15 UTC |
| 🟠 Minor flood | [Blackwater River (AL) near Baker](https://water.noaa.gov/gauges/BAKF1), FL | 11.85 ft | Dec 23, 21:00 UTC |

_…and 86 more in [`data/flooding_now.json`](data/flooding_now.json)._

### Watchlist

| | River gauge | Now | 24 h | Flood stage | Last 30 days | Forecast peak | What this level means |
|---|---|---|---|---|---|---|---|
| 🟢 | [Potomac River near Washington DC (Little Falls)](https://water.noaa.gov/gauges/BRKM2), MD<br><sub>Normal</sub> | **3.83 ft** | ↓ 0.13 ft | 10 ft (38%) | <img src="charts/BRKM2.svg" width="160" height="36" alt="30-day trend"> | 6.3 ft<br><sub>Dec 26, 12:00 UTC</sub> | **At 3.5 ft:** The river reaches caution level for boaters, as defined by the State of Maryland. Fast moving water and changing currents will be… |
| 🟢 | [Potomac River at Point of Rocks](https://water.noaa.gov/gauges/PORM2), MD<br><sub>Normal</sub> | **2.95 ft** | ↓ 0.24 ft | 16 ft (18%) | <img src="charts/PORM2.svg" width="160" height="36" alt="30-day trend"> | 10.5 ft<br><sub>Dec 26, 12:00 UTC</sub> | **At 2 ft:** The river reaches caution level for boaters, as defined by the State of Maryland. Fast moving water and changing currents can be expected. |
| 🟢 | [Susquehanna River at Harrisburg](https://water.noaa.gov/gauges/HARP1), PA<br><sub>Normal</sub> | **4.91 ft** | ↓ 0.16 ft | 17 ft (29%) | <img src="charts/HARP1.svg" width="160" height="36" alt="30-day trend"> | 11.1 ft<br><sub>Dec 26, 06:00 UTC</sub> | Next, at 11 ft: Recreational use of City Island begins to be curtailed. River interests are encouraged to monitor conditions. |
| 🟢 | [Hudson River at Albany](https://water.noaa.gov/gauges/ALBN6), NY<br><sub>Normal</sub> | **5.66 ft** | ↑ 2.08 ft | 11 ft (51%) | <img src="charts/ALBN6.svg" width="160" height="36" alt="30-day trend"> | 7.1 ft<br><sub>Dec 24, 21:00 UTC</sub> | Next, at 8 ft: Water reaches the Corning Preserve. |
| 🟢 | [Connecticut River at Hartford](https://water.noaa.gov/gauges/HFDC3), CT<br><sub>Normal</sub> | **6.61 ft** | ↑ 1.54 ft | 16 ft (41%) | <img src="charts/HFDC3.svg" width="160" height="36" alt="30-day trend"> | 18.5 ft<br><sub>Dec 26, 12:00 UTC</sub> | Next, at 14 ft: Recreational boaters may need to secure their boats as the river elevation exceeds some docks. Swift river flows will also cause… |
| 🟢 | [Ohio River at Pittsburgh](https://water.noaa.gov/gauges/PTTP1), PA<br><sub>Normal</sub> | **16.3 ft** | ↓ 0.63 ft | 22 ft (74%) | <img src="charts/PTTP1.svg" width="160" height="36" alt="30-day trend"> | 17 ft<br><sub>Dec 24, 00:00 UTC</sub> | Next, at 18 ft: Water begins to flow onto the Monongahela Parking Wharf. |
| 🟢 | [Ohio River at Cincinnati](https://water.noaa.gov/gauges/CCNO1), OH<br><sub>Normal</sub> | **28.54 ft** | ↓ 0.82 ft | 52 ft (55%) | <img src="charts/CCNO1.svg" width="160" height="36" alt="30-day trend"> | 33.3 ft<br><sub>Dec 28, 06:00 UTC</sub> | Next, at 42 ft: Flooding encroaches Riverbend Music Center. |
| 🟢 | [Mississippi River at St. Louis](https://water.noaa.gov/gauges/EADM7), MO<br><sub>Normal</sub> | **2.65 ft** | ↓ 0.68 ft | 30 ft (9%) | <img src="charts/EADM7.svg" width="160" height="36" alt="30-day trend"> | 5.4 ft<br><sub>Dec 30, 00:00 UTC</sub> | Next, at 32 ft: Flood panels at Carr Street and Poplar Street are installed. Water will reach the base of the floodgates at Carr Street at 35 feet, and at… |
| 🟢 | [Mississippi River at Memphis](https://water.noaa.gov/gauges/MEMT1), TN<br><sub>Normal</sub> | **11.27 ft** | ↓ 0.49 ft | 34 ft (33%) | <img src="charts/MEMT1.svg" width="160" height="36" alt="30-day trend"> | 11.2 ft<br><sub>Dec 24, 00:00 UTC</sub> | Next, at 23 ft: In Arkansas, fields begin to flood near Poker Point Landing. Hopefield Chute begins to spread over Robinson Crusoe Road. |
| 🟢 | [Mississippi River at Vicksburg](https://water.noaa.gov/gauges/VCKM6), MS<br><sub>Normal</sub> | **23.49 ft** | ↓ 0.32 ft | 43 ft (55%) | <img src="charts/VCKM6.svg" width="160" height="36" alt="30-day trend"> | 23.5 ft<br><sub>Dec 24, 00:00 UTC</sub> | Next, at 36.5 ft: Water begins to affect the Long Lake Community. The low road to Kings Island becomes impassable. |
| 🟢 | [Mississippi River at New Orleans](https://water.noaa.gov/gauges/NORL1), LA<br><sub>Normal</sub> | **4.85 ft** | ↑ 0.19 ft | 17 ft (29%) | <img src="charts/NORL1.svg" width="160" height="36" alt="30-day trend"> | 5.7 ft<br><sub>Dec 24, 00:00 UTC</sub> | Next, at 13 ft: Strong eddies will develop below the gage at Carrollton, with increased negative impacts on navigation. |
| 🟢 | [Missouri River at Kansas City](https://water.noaa.gov/gauges/KCDM7), MO<br><sub>Normal</sub> | **9.34 ft** | ↑ 1.19 ft | 32 ft (29%) | <img src="charts/KCDM7.svg" width="160" height="36" alt="30-day trend"> | 10.5 ft<br><sub>Dec 25, 00:00 UTC</sub> | Next, at 32 ft: Minor flooding outside of levees occurs. |
| 🟢 | [Red River of the North at Fargo](https://water.noaa.gov/gauges/FGON8), ND<br><sub>Normal</sub> | **14.32 ft** | → steady | 18 ft (80%) | <img src="charts/FGON8.svg" width="160" height="36" alt="30-day trend"> | — | Next, at 17 ft: ACTION STAGE/FORECAST SERVICE STAGE. Water rises to the edge of the bike path at El Zagal bowl along Elm St N between 14th and 15th Ave… |
| 🟢 | [Columbia River at Vancouver](https://water.noaa.gov/gauges/VAPW1), WA<br><sub>Normal</sub> | **5.72 ft** | ↓ 1.02 ft | 16 ft (36%) | <img src="charts/VAPW1.svg" width="160" height="36" alt="30-day trend"> | 8.4 ft<br><sub>Dec 25, 01:00 UTC</sub> | Next, at 16 ft: expect flooding of some islands and low areas, with minor impacts for parks and trails along the river. |
| 🟢 | [Russian River at Guerneville](https://water.noaa.gov/gauges/GUEC1), CA<br><sub>Normal</sub> | **4.58 ft** | → steady | 32 ft (14%) | <img src="charts/GUEC1.svg" width="160" height="36" alt="30-day trend"> | 14.7 ft<br><sub>Dec 27, 14:00 UTC</sub> | Next, at 29 ft: Action Stage. |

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
