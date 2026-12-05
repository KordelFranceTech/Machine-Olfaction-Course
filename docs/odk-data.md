---
layout: course
title: "Inspect an ODK recording"
section: odk
kicker: "Path A · ODK practical · From an export to evidence you can inspect"
meta: "About 60–90 minutes · local analysis · a synthetic example or your own recording"
description: "Learn to read a Scentience ODK export: identify its fields and units, check the recording's timing, and compare one gas channel with temperature and humidity."
---

**After this exercise you can** identify the fields and units in an export, check the recording's timing, and compare one reported gas channel with temperature and humidity. This is the first analysis in [O1](odk-track.md#o1) and the preparation for the baseline work in [O2](odk-track.md#o2).

Start with a short recording made in the [Scentience app](odk.md). Keep the original export unchanged. The app is enough to start recording; this analysis does not require a cloud model, an SDK connection or an API key.

## Start with the example

Download the [notebook](assets/notebooks/odk-first-recording.ipynb) and [synthetic CSV](assets/data/odk/synthetic-recording.csv) into the same folder. Run the notebook locally with Python 3, pandas 2 or later, NumPy and Matplotlib. It contains its analysis code and makes no network requests.

The CSV contains **invented teaching data**, with deliberate missing values and timing faults. Its column names and arbitrary channel units are an example schema, not a specification for an ODK app export. It provides no evidence of device performance.

The notebook checks each device and session separately, then plots the selected channel, temperature and humidity. First find the deliberate faults. Then change the file path and mapping to use your own export.

## Map your export explicitly

App and SDK exports may differ by version. Read the header of the file you actually exported and record the meaning of each field before analysis.

| Mapping | What to enter |
| --- | --- |
| `time` | The timestamp column name |
| `time_format` | `seconds`, `milliseconds`, `microseconds`, `nanoseconds`, or `iso8601`; ISO timestamps must include their timezone |
| `device` and `session` | Columns that identify the device and recording session; use `device_label` or `session_label` instead when a file has one known device or session but no matching column |
| `channel` and `channel_unit` | One reported gas channel and its documented unit, copied without conversion |
| `temperature` and `temperature_unit` | Temperature column and `C`, `K` or `F` |
| `humidity` and `humidity_unit` | Relative humidity column and `percent` or `fraction` |
| `expected_interval_seconds` | The expected export interval if known; otherwise `None` in the notebook or `null` in JSON |

The [example mapping](assets/data/odk/example-columns.json) matches only the synthetic CSV. Do not assign ppm to an unknown field or assume a timestamp is in seconds because it is a number. If an export omits temperature or humidity, obtain a recording that includes them for this exercise, or document their absence and use an explicitly aligned external measurement; do not invent values. Pressure is not required here.

For a file with several devices or restarted clocks, annotate device and session identity before combining records. The tool does not synchronize clocks. Even identical timestamp formats do not establish a common clock.

## Inspect before interpreting

1. **Check the fields.** The report separates empty fields from nonempty values that cannot be parsed. Both remain missing. It also flags relative humidity outside the range implied by the chosen unit.
2. **Check the timing.** Read the duplicate timestamps, backward intervals and largest interval for each device/session. The code uses acquisition order; it does not sort away clock problems. Intervals longer than 1.5 times your stated expected interval are inspection flags, not a count of proven dropped samples.
3. **Read all three traces together.** A reported gas channel changing with humidity is a reason to investigate the conditions. The channel label alone does not establish which molecule caused the change.
4. **Mark a baseline.** Keep a separate event log with the stationary baseline's start and end, conditions and handling events. Whole-session scatter includes every environmental change in that session; it is not automatically a sensor noise floor. Analyse the marked window separately and repeat it on another day.

[![Small plots of the synthetic example recording: one reported channel, temperature and relative humidity against time for three device and session groups, with an empty cell, a value that is not a number and a repeated time marked.](assets/figures/odk-data-timeseries.svg)](assets/figures/odk-data-timeseries.svg)

*Synthetic data: the shipped example file, not kit performance. Two channel values are missing while temperature and humidity are present, and each group carries its own timing flags. Nothing is joined across a gap or filled in.*

Do not fill missing readings with zero. Some software versions may suppress certain fields in individual records; establish that contract from the exact version before interpreting an omitted field. A missing record is a different problem. Keep any later transformation in a derived file so the original export remains available.

[![Left: intervals between successive rows for each device and session group, against the expected 1 second; one is zero, one is negative and three are 2 seconds. Right: a map of fifteen rows by four fields showing one empty and one invalid channel value.](assets/figures/odk-data-checks.svg)](assets/figures/odk-data-checks.svg)

*Synthetic data: the shipped example file, not kit performance. The timing check works in the order the rows arrived, so a repeated time and a backward step stay visible. The two unusable cells stay missing.*

The expected recording interval and a chemical response time answer different questions. Timing between exported rows says when observations arrived; measuring rise and recovery requires the repeat-response protocol in [O3](odk-track.md#o3).

## Run the same checks from the repository

The notebook is generated from `tools/odk/inspect_recording.py`, so the command-line exercise uses the same analysis. From the repository root:

```bash
python3 tools/odk/inspect_recording.py \
  docs/assets/data/odk/synthetic-recording.csv \
  --mapping docs/assets/data/odk/example-columns.json \
  --output /tmp/odk-example-review
```

Choose an output directory that does not already exist. The command writes `report.json` and `recording.png`; it does not modify the source CSV. For your own recording, copy and edit the mapping file and point the command to your export. The report contains your device/session labels, so review it before sharing.

## Hand in

Keep the original recording, the mapping, an event log and a short interpretation together. Include the app or SDK version, firmware version when available, power arrangement, recording conditions, timestamp clock and units, and any unavailable metadata. Show the three traces and explain every flagged timing or missing-data issue.

A complete submission distinguishes **measured ODK data**, **synthetic teaching data** and **derived analysis**. It states whether the recording is usable for the next stage and what must be repeated. It does not turn descriptive averages into calibration, a detection limit or proof of chemical specificity.
