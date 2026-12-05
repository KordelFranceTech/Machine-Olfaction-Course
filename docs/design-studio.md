---
layout: course
title: "Design dossier"
section: projects
kicker: "Projects · One page per project"
meta: "A fill-in template for a project built on the reference build"
---

Copy this page, delete the examples in italics, and fill in your own. Write sections 1 to 5 before you build or measure anything, and date them. [Module 20](modules/20-system-design-and-evidence.md) explains each part.

## 1 · Question

One sentence that the project answers, and the decision that the answer supports.

*Does a gel film keep its oxygen calibration after an hour of vibration? If so, stage B9 uses gel films.*

## 2 · Measurand

| Quantity | Unit | Range | Sample and conditions |
| --- | --- | --- | --- |
| *Oxygen fraction* | *% by volume* | *0–21* | *Dry and humid air, 20–30 °C* |

State what the reading is not: not a diagnosis, not a safety alarm.

## 3 · Requirements

Each names a quantity, a limit, the conditions and a test that can fail.

| ID | Requirement | Stage |
| --- | --- | --- |
| *R1* | *Calibration slope after vibration within 5 % of the slope before* | *B3* |

## 4 · Design values and their sources

A source is a paper, a datasheet, a derivation shown here, or "to confirm by measurement".

| Value | Number | Source | Checked at |
| --- | --- | --- | --- |
| *Film thickness* | *27 µm* | *1 µL over 37 mm²* | *B2* |
| *Diffusion coefficient of oxygen* | *7.3 × 10⁻¹⁰ m²/s in the neat liquid* | *[Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)* | *B3* |
| *Gel conductivity* | *Unknown* | *To confirm by measurement* | *B2* |

Add the error, time and power budgets if the project changes any share.

A project built on a ready-made kit ([ODK route](odk.md)) uses the same table. Its design values are the ones you measure: response time, noise, detection limit. Mark each "to confirm by measurement" until you have.

## 5 · Acceptance tests

Fix every limit before the test, and record the date you fixed it.

| Requirement | Test | Pass | Limit fixed on |
| --- | --- | --- | --- |
| *R1* | *Five oxygen levels before and after vibration, same day, same gas blend* | *Slopes within 5 %* | *date* |

Include one test of a refusal: a fault that must raise a flag instead of a number.

## 6 · Evidence collected

One row per test, pass or fail. Keep the failures.

| Test | Result | Rung | Devices and days | Data file |
| --- | --- | --- | --- | --- |
| *R1* | *Slope changed by 3 %: pass* | *2* | *One chip, one day* | *file name* |

Record film and electrode lot numbers, room temperature and humidity for every row.

## 7 · Open risks

| Risk | What would show it | Next test |
| --- | --- | --- |
| *One chip is not representative* | *A second chip disagrees* | *Repeat R1 on three chips: rung 4* |

## When it is finished

The dossier is complete when every requirement has a test, every design value has a source, every result has a rung, and the open risks say what you would do next. Check it against [Scope and safe use](responsible-innovation.md), then take it to the [capstone lab](labs/08-capstone-studio.md).
