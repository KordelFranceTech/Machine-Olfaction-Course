"""Inspect an ODK CSV export locally, using an explicit column and unit map.

This is course analysis code, not an ODK client or a native export specification.
It never changes the input file, fills missing values or contacts a service.
"""
import argparse
import csv
import io
import json
from pathlib import Path

import numpy as np
import pandas as pd


TIME_SCALES = {"seconds": 1.0, "milliseconds": 1e-3,
               "microseconds": 1e-6, "nanoseconds": 1e-9}


def read_recording(path):
    """Keep all source fields as text; only full comment lines are skipped."""
    text = Path(path).read_text(encoding="utf-8-sig")
    text = "\n".join(line for line in text.splitlines()
                     if not line.lstrip().startswith("#"))
    reader = csv.reader(io.StringIO(text))
    header = next(reader, [])
    if not header or any(not name.strip() for name in header):
        raise ValueError("The CSV needs a nonempty header for every column.")
    if len(header) != len(set(header)):
        raise ValueError("Duplicate CSV headers are ambiguous; fix the export mapping first.")
    for row in reader:
        if row and len(row) != len(header):
            raise ValueError("A CSV row has a different number of fields from its header.")
    frame = pd.read_csv(io.StringIO(text), dtype=str, keep_default_na=False)
    if frame.empty:
        raise ValueError("The CSV has no observations.")
    return frame


def validate_mapping(frame, mapping):
    required = ("time", "time_format", "channel", "channel_unit",
                "temperature", "temperature_unit", "humidity", "humidity_unit")
    for key in required:
        if not isinstance(mapping.get(key), str) or not mapping[key].strip():
            raise ValueError(f"Set {key!r} explicitly in the mapping.")
    if mapping["time_format"] not in (*TIME_SCALES, "iso8601"):
        raise ValueError("time_format must be seconds, milliseconds, microseconds, nanoseconds or iso8601.")
    if mapping["temperature_unit"] not in ("C", "K", "F"):
        raise ValueError("temperature_unit must be C, K or F; no temperature conversion is performed.")
    if mapping["humidity_unit"] not in ("percent", "fraction"):
        raise ValueError("humidity_unit must be percent or fraction.")
    columns = [mapping[key] for key in ("time", "channel", "temperature", "humidity")]
    for key in ("device", "session"):
        column, label = mapping.get(key), mapping.get(f"{key}_label")
        if bool(column) == bool(label):
            raise ValueError(f"Set exactly one of {key!r} (column) or {key + '_label'!r} (constant).")
        if column:
            columns.append(column)
    missing = sorted(set(columns) - set(frame.columns))
    if missing:
        raise ValueError(f"Mapped columns are missing: {missing}. Available: {list(frame.columns)}")
    if len(columns) != len(set(columns)):
        raise ValueError("Mapped roles must use distinct source columns.")
    interval = mapping.get("expected_interval_seconds")
    if interval is not None and (not isinstance(interval, (float, int))
                                 or not np.isfinite(interval) or interval <= 0):
        raise ValueError("expected_interval_seconds must be a positive finite number, or null.")


def numeric(series):
    values = pd.to_numeric(series, errors="coerce")
    return values.where(np.isfinite(values), np.nan)


def time_seconds(series, time_format):
    if time_format in TIME_SCALES:
        return numeric(series) * TIME_SCALES[time_format]
    # A timezone is required: silently assuming a timezone can misalign sensors.
    has_zone = series.str.strip().str.contains(r"(?:Z|[+-]\d{2}:?\d{2})$", regex=True)
    parsed = pd.to_datetime(series.where(has_zone), errors="coerce", utc=True, format="ISO8601")
    origin = pd.Timestamp("1970-01-01", tz="UTC")
    return (parsed - origin).dt.total_seconds()


def finite_number(value):
    return float(value) if pd.notna(value) and np.isfinite(value) else None


def inspect(frame, mapping):
    """Return a derived analysis table and a report; leave source values intact."""
    validate_mapping(frame, mapping)
    frame = frame.reset_index(drop=True)
    data = pd.DataFrame({"source_row": np.arange(len(frame)) + 1})
    for key in ("device", "session"):
        column = mapping.get(key)
        data[key] = frame[column].str.strip() if column else mapping[f"{key}_label"]
        if data[key].eq("").any():
            raise ValueError(f"Blank {key} labels cannot be grouped reliably; annotate them explicitly.")
    data["time_seconds"] = time_seconds(frame[mapping["time"]], mapping["time_format"])
    for key in ("channel", "temperature", "humidity"):
        data[key] = numeric(frame[mapping[key]])
    fields = {}
    for role in ("time", "channel", "temperature", "humidity"):
        raw = frame[mapping[role]]
        values = data["time_seconds" if role == "time" else role]
        empty = raw.str.strip().eq("")
        fields[role] = {"column": mapping[role], "empty": int(empty.sum()),
                        "invalid_nonempty": int((~empty & values.isna()).sum()),
                        "usable": int(values.notna().sum())}
    groups = []
    for (device, session), part in data.groupby(["device", "session"], sort=False):
        times = part["time_seconds"].dropna()
        delta = times.diff().dropna()  # Original acquisition order, never silently sorted.
        positive = delta[delta > 0]
        expected = mapping.get("expected_interval_seconds")
        units = {"channel": mapping["channel_unit"], "temperature": mapping["temperature_unit"],
                 "humidity": mapping["humidity_unit"]}
        observations = {}
        for role in units:
            values = part[role].dropna()
            observations[role] = {"unit": units[role], "count": int(len(values)),
                                  "missing_or_invalid": int(part[role].isna().sum()),
                                  "mean": finite_number(values.mean()),
                                  "sample_sd": finite_number(values.std(ddof=1)),
                                  "min": finite_number(values.min()), "max": finite_number(values.max())}
        rh_max = 100 if mapping["humidity_unit"] == "percent" else 1
        groups.append({"device": str(device), "session": str(session), "rows": len(part),
                       "invalid_or_missing_times": int(part["time_seconds"].isna().sum()),
                       "duplicate_times": int(times.duplicated().sum()),
                       "backward_intervals": int((delta < 0).sum()),
                       "median_positive_interval_seconds": finite_number(positive.median()),
                       "largest_positive_interval_seconds": finite_number(positive.max()),
                       "expected_interval_seconds": expected,
                       "intervals_above_1_5_expected": int((positive > 1.5 * expected).sum()) if expected else None,
                       "humidity_outside_unit_range": int(((part.humidity < 0) | (part.humidity > rh_max)).sum()),
                       "observations": observations})
    report = {"source_rows": len(frame), "mapping": mapping, "fields": fields, "groups": groups,
              "interpretation": "Descriptive recording checks only. Missing values remain missing. "
              "Session means and SDs are not calibration, detection limits or noise-floor estimates. "
              "A long interval is not by itself proof of a dropped device sample."}
    return data, report


def plot_recording(data, mapping):
    """Separate axes for each device/session; dots avoid joining across gaps."""
    import matplotlib.pyplot as plt
    groups = list(data.groupby(["device", "session"], sort=False))
    fig, axes = plt.subplots(len(groups), 3, squeeze=False, figsize=(13, 3.2 * len(groups)))
    units = {"channel": mapping["channel_unit"], "temperature": mapping["temperature_unit"],
             "humidity": mapping["humidity_unit"]}
    for row, ((device, session), part) in enumerate(groups):
        valid = part["time_seconds"].dropna()
        origin = valid.iloc[0] if len(valid) else 0
        elapsed = part["time_seconds"] - origin
        for col, role in enumerate(units):
            ax = axes[row, col]
            ax.scatter(elapsed, part[role], s=14, color=("#147d83", "#ad7222", "#526d82")[col])
            ax.set(xlabel="Seconds from first valid time in this group",
                   ylabel=f"{mapping[role]}\n({units[role]})", title=f"{device} / {session}")
            ax.grid(alpha=0.2)
    fig.tight_layout()
    return fig


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path)
    parser.add_argument("--mapping", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True, help="New output directory; must not already exist.")
    args = parser.parse_args()
    mapping = json.loads(args.mapping.read_text())
    data, report = inspect(read_recording(args.csv), mapping)
    # Refuse overwrites, including an accidental output path containing source files.
    args.output.mkdir(parents=True, exist_ok=False)
    (args.output / "report.json").write_text(json.dumps(report, indent=2, allow_nan=False) + "\n")
    figure = plot_recording(data, mapping)
    figure.savefig(args.output / "recording.png", dpi=150)
    print(f"Inspected {len(data)} rows in {len(report['groups'])} device/session groups.")
    print(f"Saved report.json and recording.png in {args.output}")


if __name__ == "__main__":
    main()
