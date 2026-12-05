---
layout: course
title: "Design dossier"
section: projects
kicker: "Projects · One page per project"
meta: "A fill-in template for a reference-build project or ODK application"
description: "A one-page design dossier for a machine-olfaction project: question, measurand, requirements, design values and acceptance tests, written before you measure."
---

Copy this page, delete the examples in italics, and fill in your own. State **Path A · Scentience ODK (recommended)** or **Path B · Independent reference build**, and whether each result is a physical measurement, public recording, replay or simulation. Write sections 1 to 5 before you build or measure anything, and date them. [Module 20](modules/20-system-design-and-evidence.md) explains each part.

[![The seven sections of the dossier in a row: question, measurand, requirements, design values and their sources, and acceptance tests are written and dated before the first build or measurement; evidence collected and open risks are filled in afterwards. A benchmark card is attached before evaluating, and the finished dossier goes to the capstone lab.](assets/figures/dossier-sequence.svg)](assets/figures/dossier-sequence.svg)

*Sections 1 to 5 are fixed and dated before any data exist. Sections 6 and 7 record what the tests then showed, failures included.*

## 1 · Question

One sentence that the project answers, and the decision that the answer supports.

*Does a gel film keep its oxygen calibration after an hour of vibration? If so, stage B9 uses gel films.*

*ODK example: can recordings distinguish two permitted conditions on a day not used for training? If so, use the classifier to label that bounded workflow for review.*

## 2 · Measurand

| Quantity | Unit | Range | Sample and conditions |
| --- | --- | --- | --- |
| *Oxygen fraction* | *% by volume* | *0–21* | *Dry and humid air, 20–30 °C* |
| *ODK example: condition-classification accuracy* | *Fraction of independent trials correct* | *0–1* | *Predefined conditions, device and days; temperature and humidity logged* |

State what the reading is not: not a diagnosis, not a safety alarm.

## 3 · Requirements

Each names a quantity, a limit, the conditions and a test that can fail.

| ID | Requirement | Stage |
| --- | --- | --- |
| *R1* | *Calibration slope after vibration within 5 % of the slope before* | *B3* |
| *ODK example: R1* | *Held-out accuracy at least 0.80 and above a temperature-and-humidity-only baseline, on predefined independent trials* | *O4* |

## 4 · Design values and their sources

A source is a paper, a datasheet, a derivation shown here, or "to confirm by measurement". Use [citation and provenance guidance](references/citing-the-course.md) for academic methods, datasets, software versions and reuse permissions.

| Value | Number | Source | Checked at |
| --- | --- | --- | --- |
| *Film thickness* | *27 µm* | *1 µL over 37 mm²* | *B2* |
| *Diffusion coefficient of oxygen* | *7.3 × 10⁻¹⁰ m²/s in the neat liquid* | *[Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)* | *B3* |
| *Gel conductivity* | *Unknown* | *To confirm by measurement* | *B2* |

Add the error, time and power budgets if the project changes any share.

An [ODK application](odk.md) uses the same table with its own measured quantities: sample interval, baseline variability, response and recovery delay, and model error in documented units. Record device identity, firmware/app/SDK versions where available, the field map and data provenance. A sample interval is not a response time. A concentration detection limit needs independent reference standards; leave it unestablished when those are unavailable.

## 5 · Acceptance tests

Fix every limit before the test, and record the date you fixed it.

| Requirement | Test | Pass | Limit fixed on |
| --- | --- | --- | --- |
| *R1* | *Five oxygen levels before and after vibration, same day, same gas blend* | *Slopes within 5 %* | *date* |
| *ODK example: R1* | *Freeze preprocessing and model on training days; score the held-out day and environmental baseline on the same trials* | *Accuracy ≥ 0.80 and above baseline; report interval and trial count* | *date* |

Include one test of a refusal: a fault that must raise a flag instead of a number. Attach a [benchmark card](benchmark-card.md) defining the task, independent reference, train/validation/test sessions, baseline, metric, uncertainty and failure policy before evaluating.

## 6 · Evidence collected

One row per test, pass or fail. Keep the failures.

| Test | Result | Rung | Devices and days | Data file |
| --- | --- | --- | --- | --- |
| *R1* | *Slope changed by 3 %: pass* | *2* | *One chip, one day* | *file name* |

Record film and electrode lot numbers, room temperature and humidity for every row. For ODK work, record device/session identity and versions where available, and retain the unmodified export. For OVLM, also record the inputs, prompt, output, edge or cloud mode, latency and model version when available.

## 7 · Open risks

| Risk | What would show it | Next test |
| --- | --- | --- |
| *One chip is not representative* | *A second chip disagrees* | *Repeat R1 on three chips: rung 4* |
| *ODK example: one kit or room is not representative* | *Performance changes on another device or setting* | *Repeat the frozen R1 test on a second kit or setting, reporting each separately* |

## When it is finished

The dossier is complete when every requirement has a test, every design value has a source, every result has a rung, and the open risks say what you would do next. Check it against [Scope and safe use](responsible-innovation.md), then take it to the [capstone lab](labs/08-capstone-studio.md).
