"""Build the standalone, unexecuted ODK recording notebook from the checked analysis code."""
import json
from pathlib import Path

import nbformat as nbf


ROOT = Path(__file__).resolve().parents[2]
source = (ROOT / "tools/odk/inspect_recording.py").read_text().split("\ndef main():")[0]
mapping = json.loads((ROOT / "docs/assets/data/odk/example-columns.json").read_text())
cells = [
    nbf.v4.new_markdown_cell("""# Your first ODK recording: inspect before interpreting

Run this notebook locally with Python 3, pandas (2 or later), NumPy and Matplotlib. It makes no network requests. The first run uses **synthetic teaching data**, not ODK measurements. Download `synthetic-recording.csv` from the course's ODK recording page and place it beside this notebook, or use the repository copy.

The code below is the same analysis used by `tools/odk/inspect_recording.py`. It preserves missing values, reports timing separately for each device and session, and leaves your source CSV unchanged. The example column names are a teaching schema, not an app export specification."""),
    nbf.v4.new_code_cell(source),
    nbf.v4.new_markdown_cell("""## 1. Select the file and describe its schema

For a real export, change `CSV_FILE` and every applicable mapping value below. Inspect its header and the documentation for your app/firmware version before choosing units or timestamp format. The numeric time formats are `seconds`, `milliseconds`, `microseconds` and `nanoseconds`; `iso8601` requires an explicit timezone on every timestamp.

If a file has no device or session column and contains only one device or session, replace `device` with `device_label`, or `session` with `session_label`, using your own explicit label. Separate or annotate combined recordings before analysis. A session label must change when its clock resets. Set `expected_interval_seconds` to `None` if the recording interval is unknown. It is not a chemical response time."""),
    nbf.v4.new_code_cell("""# TASK: point to your own export after completing the synthetic exercise.
candidates = [Path("synthetic-recording.csv"), Path("../data/odk/synthetic-recording.csv"),
              Path("docs/assets/data/odk/synthetic-recording.csv")]
CSV_FILE = next((p for p in candidates if p.exists()), candidates[0])
MAPPING = """ + repr(mapping) + """
raw = read_recording(CSV_FILE)
print("Source:", CSV_FILE)
print("Columns:", list(raw.columns))
raw.head()
"""),
    nbf.v4.new_markdown_cell("""## 2. Inspect missing fields and timing

Empty, nonnumeric and nonfinite measurements stay missing; they are never replaced with zero. Some SDK versions omit certain fields in some records: interpret this using the documented contract for that version, not a guess. A missing packet and a suppressed field are different events.

The report counts duplicate timestamps and backward intervals in original acquisition order. Interleaved devices and new sessions are handled separately. A long interval is a reason to inspect the raw log, not proof of the device's internal sampling behaviour."""),
    nbf.v4.new_code_cell("data, report = inspect(raw, MAPPING)\nprint(json.dumps(report, indent=2, allow_nan=False))"),
    nbf.v4.new_markdown_cell("""## 3. Plot each device and session

Points retain their recorded values and units. Each group's horizontal axis starts at its first valid timestamp, so these panels do **not** establish clock synchronization between devices. Missing values have no plotted point. A channel's name does not establish independent chemical specificity; humidity and temperature are context for interpreting its changes."""),
    nbf.v4.new_code_cell("figure = plot_recording(data, MAPPING)\nfigure"),
    nbf.v4.new_markdown_cell("""## 4. Write the recording record

1. On the synthetic example, find the one empty channel value, one invalid channel value, one repeated timestamp and one backward interval. Explain why `example-b` has no timestamp error even though its rows are interleaved with `example-a`. The long intervals in `example-a` are deliberate too.
2. On your own export, record app/SDK and firmware versions where available, device/session identity, power arrangement, timestamp clock/units, channel units, and the raw file's location. Note unavailable metadata as unavailable.
3. Keep an event log identifying a stationary baseline window. Re-run the analysis on that explicitly annotated window before describing baseline scatter; whole-session SD can include real environmental changes. Repeat the baseline on a different day.
4. Describe changes in the observed channel alongside temperature and humidity. List missing observations and any ambiguous units. Decide whether the recording supports the next ODK stage, needs a repeated recording, or requires an export/schema clarification.

This exercise does not produce calibration, a detection limit, species identification or a measured chemical response time. Those require a suitable reference, controlled protocol and the evidence specified in the course."""),
]
for index, cell in enumerate(cells):
    cell["id"] = f"odk-first-recording-{index:02d}"
notebook = nbf.v4.new_notebook(cells=cells, metadata={
    "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
    "language_info": {"name": "python"}})
target = ROOT / "docs/assets/notebooks/odk-first-recording.ipynb"
nbf.write(notebook, target)
print(target.relative_to(ROOT))
