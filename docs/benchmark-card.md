---
layout: course
title: "Benchmark card"
section: projects
kicker: "One experiment, one comparison, a reproducible claim"
meta: "Use with either practical path · complete the plan before opening the test results"
description: "A benchmark card for machine olfaction: one experiment, one comparison and a plan dated before evaluation, so another group can repeat the claim."
---

A benchmark card lets another group understand and repeat your comparison. Attach it to the [design dossier](design-studio.md); it supports the existing [capstone](labs/08-capstone-studio.md), rather than adding another project. Date the plan before evaluation and retain later amendments.

**Path A · Scentience ODK (recommended)** uses the kit through documented interfaces. **Path B · Independent reference build** uses the course's separate teaching instrument. Either path can use public data, replay or simulation when hardware is unavailable; identify that access mode beside every result.

## Define the task

Choose one primary question. Event detection needs event annotations; concentration estimation needs independently known reference levels; condition classification needs labels defined independently of the sensor; source localisation needs an independently recorded source position; scene interpretation needs a declared annotation or scoring procedure. An output label or model description is not its own ground truth.

## Fill in the card

| Field | Record before evaluation |
| --- | --- |
| Question and decision | The task, the change being compared, intended use and the conclusion a successful test would support |
| Context | Environment, sampling path, airflow if known, temperature, humidity, stimulus protocol and operating conditions |
| Instrument and sessions | Path, device identifiers, dates, independent trial/session unit, repeats and relevant firmware/app/SDK or model versions |
| Reference | Who or what establishes the target, its uncertainty, alignment with the observation and any ambiguous labels |
| Data | Original file identifiers or hashes, field names and units, clocks, event notes, provenance and measured/public/synthetic status |
| Split manifest | Explicit training, validation and test session IDs; what is new in the test set: day, device, room, stimulus or start location |
| Leakage controls | Keep each trial and its neighbouring samples within one split. Fit preprocessing on training data; tune on validation data; freeze choices before testing |
| Comparators | One simple task baseline, and a temperature/humidity-only baseline when those variables could explain the result. For fusion, compare available single-input and combined variants on the same cases |
| Metric and uncertainty | Primary score, units, denominator and interval method. Report independent trial counts, variation between sessions and per-condition results |
| Timing and resources | End-to-end latency, clock uncertainty and response delay where relevant. State the measurement boundaries; report power only if measured, otherwise mark it unknown |
| Failures and missingness | Predefined treatment of disconnections, stale/missing records, invalid references, abstentions, timeouts and unsuccessful trials; retain their counts |
| Reproduction | Exact code revision, environment/package versions, configuration, seeds, commands and expected outputs |
| Sources and reuse | Citations for methods and datasets; data/software licences and permissions; any data that cannot be shared and how others can inspect the analysis |

A classifier can report a confusion matrix and a declared summary such as balanced accuracy. A concentration estimator reports errors in the reference unit and uncertainty. A robot experiment reports success across all starts, timeouts, path length and time under a fixed budget. Declare the primary metric before selecting the best-looking result. Use an interval or resampling unit appropriate to independent trials or sessions, not a row count inflated by repeated sampling.

For a fixed test set, archive the predictions and exclusions before interpreting them. If a test result prompts a new model choice, mark that iteration as development and obtain a new held-out test before making a confirmatory claim. When there is too little independent data, report an exploratory comparison with that limitation.

[![Left: a benchmark card drawn as one page with its thirteen fields, from question and decision to sources and reuse. Right: the order of work in five steps, with a dashed line between freezing every choice and running the sealed test.](assets/figures/benchmark-card-layout.svg)](assets/figures/benchmark-card-layout.svg)

*The card and the order of work. Everything above the dashed line is done before the test results are opened; later amendments are retained.*

## Example: a comparison plan on synthetic data

**This is an invented teaching design, not an experiment performed with either instrument. No performance is asserted.** The question is whether sensor features help distinguish two labelled conditions on a new day beyond environmental information alone.

| Item | Planned comparison |
| --- | --- |
| Data | Six synthetic days, each containing repeated trials of both conditions; one feature vector per trial |
| Reference | The generator's condition labels, kept separate from features; these labels are available because the data are simulated |
| Split | Days 1–3 train; day 4 validates; days 5–6 are sealed test days. All samples from a trial stay together |
| Simple baseline | Predict the most frequent training condition |
| Environmental baseline | The same classifier family using only temperature and humidity |
| Candidate | The classifier with environmental and selected sensor features; scaling and fitting use training trials only |
| Score | Balanced accuracy, confusion matrix, number of independent trials and a separate score for each test day |
| Failures | Keep rejected trials and abstentions in the report; give both their rate and the score under the predeclared rule |
| Claim boundary | A result would describe these synthetic conditions and generator assumptions. Two test days cannot establish transfer across real devices or sites |

Leave the result cells blank until you run the comparison:

| Method | Test-day scores | Failures / total trials | Latency on the named computer | Evidence source |
| --- | --- | --- | --- | --- |
| Majority baseline | To compute | To count | To measure | Synthetic |
| Environment only | To compute | To count | To measure | Synthetic |
| Environment + sensor features | To compute | To count | To measure | Synthetic |

[![Left: balanced accuracy on two sealed test days for a majority baseline, an environment-only classifier and a classifier with environment and sensor features, with intervals from resampling trials and the count of rejected trials. Right: for the last method, counts of trials called A, called B or rejected on each test day.](assets/figures/benchmark-example.svg)](assets/figures/benchmark-example.svg)

*Synthetic data from an invented generator ([`benchmark-example-trials.csv`](assets/data/learning/benchmark-example-trials.csv)); no instrument was measured and no performance is asserted. A result in the form the card asks for: one score per test day, an interval over independent trials, rejected trials counted. Environment alone scores 81 % on day 5 and about chance on day 6, which a pooled score would hide.*

For a physical version, replace the generator with independently documented trial conditions and actual device/session records. If the task is chemical quantification, it additionally needs reference concentrations; relabelling recorded settings does not provide them.

## Submit with the result

Keep planned and observed conditions side by side. Give the comparison, interval or stated uncertainty limitation, all failure counts, one representative failure and the next experiment that could overturn the conclusion. Label simulation, replay, stationary hardware and moving-robot evidence separately.

Use [citation and provenance](references/citing-the-course.md) to credit the academic work, code and data the experiment depends on. The [assessment rubric](assessments/index.md#dossier) rewards reproducible evidence and honest limits, including negative results.
