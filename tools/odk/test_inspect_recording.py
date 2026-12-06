"""Regression checks for recording errors that can change experimental conclusions."""
import copy
from pathlib import Path
import tempfile
import unittest

import pandas as pd

from inspect_recording import inspect, read_recording


MAPPING = {"time": "t", "time_format": "milliseconds", "device": "id", "session": "run",
           "channel": "gas", "channel_unit": "ppm", "temperature": "temp", "temperature_unit": "C",
           "humidity": "rh", "humidity_unit": "percent", "expected_interval_seconds": 1}


class RecordingChecks(unittest.TestCase):
    def frame(self, times=("0", "1000", "2000")):
        return pd.DataFrame({"t": times, "id": ["a"] * len(times), "run": ["one"] * len(times),
                             "gas": ["1"] * len(times), "temp": ["22"] * len(times), "rh": ["40"] * len(times)})

    def test_interleaved_devices_and_session_reset_are_not_clock_errors(self):
        frame = self.frame(("0", "0", "1000", "1000", "0", "1000"))
        frame["id"] = ["a", "b", "a", "b", "a", "a"]
        frame["run"] = ["one"] * 4 + ["two"] * 2
        _, report = inspect(frame, MAPPING)
        self.assertEqual(len(report["groups"]), 3)
        for group in report["groups"]:
            self.assertEqual(group["backward_intervals"], 0)
            self.assertEqual(group["duplicate_times"], 0)
            self.assertEqual(group["median_positive_interval_seconds"], 1)

    def test_acquisition_order_is_kept_and_gaps_are_explicit(self):
        frame = self.frame(("0", "1000", "1000", "500", "5000"))
        data, report = inspect(frame, MAPPING)
        self.assertEqual(data.time_seconds.tolist(), [0, 1, 1, 0.5, 5])
        group = report["groups"][0]
        self.assertEqual(group["duplicate_times"], 1)
        self.assertEqual(group["backward_intervals"], 1)
        self.assertEqual(group["intervals_above_1_5_expected"], 1)
        mapping = dict(MAPPING, expected_interval_seconds=None)
        self.assertIsNone(inspect(frame, mapping)[1]["groups"][0]["intervals_above_1_5_expected"])

    def test_missing_invalid_and_infinite_values_never_become_zero(self):
        frame = self.frame(("0", "1000", "2000", "bad", "4000"))
        frame["gas"] = ["", "invalid", "inf", "-inf", "2"]
        original = frame.copy(deep=True)
        data, report = inspect(frame, MAPPING)
        pd.testing.assert_frame_equal(frame, original)
        self.assertEqual(data.channel.isna().sum(), 4)
        self.assertEqual(report["fields"]["channel"], {"column": "gas", "empty": 1, "invalid_nonempty": 3, "usable": 1})
        self.assertEqual(report["groups"][0]["observations"]["channel"]["mean"], 2)

    def test_datetime_requires_zone_and_converts_equivalent_offsets(self):
        frame = self.frame(("2026-01-01T00:00:00Z", "2025-12-31T18:00:01-06:00", "2026-01-01T00:00:02"))
        data, report = inspect(frame, dict(MAPPING, time_format="iso8601"))
        self.assertEqual(data.time_seconds.iloc[1] - data.time_seconds.iloc[0], 1)
        self.assertTrue(pd.isna(data.time_seconds.iloc[2]))
        self.assertEqual(report["fields"]["time"]["invalid_nonempty"], 1)

    def test_unit_and_schema_errors_fail_loudly(self):
        for override in ({"time_format": "auto"}, {"channel_unit": ""}, {"humidity_unit": "unknown"},
                         {"temperature_unit": "unknown"}, {"channel": "missing"},
                         {"humidity": "gas"}, {"expected_interval_seconds": 0}):
            with self.subTest(override=override), self.assertRaises(ValueError):
                inspect(self.frame(), dict(MAPPING, **override))

    def test_constant_identity_requires_an_explicit_label(self):
        mapping = copy.deepcopy(MAPPING)
        del mapping["device"]
        with self.assertRaises(ValueError):
            inspect(self.frame(), mapping)
        mapping["device_label"] = "my-odk"
        self.assertEqual(inspect(self.frame(), mapping)[1]["groups"][0]["device"], "my-odk")

    def test_blank_group_is_rejected_and_fraction_rh_range_is_checked(self):
        frame = self.frame()
        frame.loc[1, "id"] = " "
        with self.assertRaises(ValueError):
            inspect(frame, MAPPING)
        frame.loc[1, "id"] = "a"
        frame["rh"] = ["0.4", "1.2", "-0.1"]
        report = inspect(frame, dict(MAPPING, humidity_unit="fraction"))[1]
        self.assertEqual(report["groups"][0]["humidity_outside_unit_range"], 2)

    def test_csv_rejects_ambiguous_headers_and_preserves_hash_in_values(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "example.csv"
            path.write_text("# synthetic\nid,id\na,b\n")
            with self.assertRaises(ValueError):
                read_recording(path)
            path.write_text("# synthetic\nid,t\nunit#1,0\n")
            self.assertEqual(read_recording(path).iloc[0, 0], "unit#1")
            path.write_text("id,t\na,0,extra\n")
            with self.assertRaises(ValueError):
                read_recording(path)


if __name__ == "__main__":
    unittest.main()
