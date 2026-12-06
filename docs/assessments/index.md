---
layout: course
title: "Assessments"
kicker: "Assessments · What is marked, and how"
meta: "Four kinds of evidence · one standard on every route"
description: "After this page you can see what is marked, how much each piece counts, and what earns the marks on the bench, with a kit or on data alone."
---

**After this page you can** see what is marked, how much each piece counts, and what earns the marks on the bench, with a kit or on data alone.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What is marked

| Evidence | Weight | Where it comes from |
| --- | --- | --- |
| Acceptance tests | 30 % | The build log of stages [B0 to B9](../build-ladder.md), or the agreed [ODK integration evidence](#odk-evidence) |
| Labs 01 to 07 and 09 to 11 | 25 % | The items each [lab](../labs/index.md) asks you to hand in |
| [Problem set](problem-set.md) | 20 % | Twenty-four problems across the five parts, with [solutions](solutions.md) |
| [Design dossier](../design-studio.md) and its defence | 25 % | [Lab 08](../labs/08-capstone-studio.md), the capstone |

The weights are a starting point; an instructor may move them. Choose **Path A · Scentience ODK (recommended)** or **Path B · Independent reference build** for the practical component. Dataset and simulation access use the same rubric while naming the physical checks that remain untested. The [teaching guide](../teaching-guide.md) says how to run each piece.

[![A grid of the four kinds of marked evidence against the five parts of the course: the ODK checkpoints or build stages, the labs and the problems that belong to each part, with the design dossier and its defence in Part 5.](../assets/figures/assess-evidence-by-part.svg)](../assets/figures/assess-evidence-by-part.svg)

*Every part of the course feeds three kinds of evidence at once: a practical checkpoint, a lab and a run of problems. The dossier comes last and draws on all of them.*

## Path B · Reference-build acceptance tests

Each selected B stage counts equally. A stage earns its marks when the log shows four things.

- **The session record:** date, electrode and liquid lot numbers, room temperature and humidity.
- **Every acceptance number,** with units, beside the stage's pass value.
- **The data file,** so that someone else can repeat the analysis.
- **For a failure,** the symptom, the cause from the stage's "When it fails" table, and the repeat.

A failed test that is diagnosed and repeated earns full marks. A pass with no log earns none.

## Path A · ODK evidence portfolio
{: #odk-evidence}

For groups using ODK integrations in place of the corresponding bench measurements, the following is one way to assess the existing 30 % practical component. Agree the selected activities and weights before recording; this is not a second set of required marks on top of the build log. The full O0–O7 example below totals 30 marks. Use the [ODK checks](../odk-track.md) for kit work; the reference build's electrical and film limits apply to that build.

| Evidence | Full marks when | Marks |
| --- | --- | --- |
| O0–O1 · reproducible recording | An unmodified export, device/session identity, versions where available, a field-and-unit map, timestamp meaning and a gap audit are present | 6 |
| O2–O3 · repeatability and context | Baselines and repeats include temperature and humidity; variation and unresolved causes are reported; calibration claims have independent reference support | 6 |
| O4 · held-out evaluation | Whole sessions or days are held out, preprocessing is fitted only on training data, a simple baseline is scored, and failures are retained | 6 |
| O5 · integration | The documented interface and package version are recorded; a disconnect, missing field or stale record produces an explicit failure state | 4 |
| O6 · robot evidence | Measured and simulated results are distinguished; timing, pose alignment, delay and repeated outcomes bound the navigation claim | 4 |
| O7 · model comparison | Inputs, mode, outputs, baseline, held-out cases and failures support a bounded claim; model text is not used as chemical ground truth | 4 |

A group can use a replay for an unavailable robot or SDK interface, but must state exactly what it verifies. O7 can compare the app's edge OVLM with a simple baseline; cloud access is optional. A well-supported negative result or a demonstrated interface limitation can earn full marks. Missing equipment does not justify invented measurements.

## Labs

Each lab counts equally and is marked on its hand-in items, against its own "What good work shows" section. Each coded result needs one hand calculation beside it. A figure needs axes with units, and a caption that says whether the data are measured or synthetic.

## Problem set

Each problem is marked out of four: two for the method, one for units and stated assumptions, one for the result. A correct number with no working earns one mark. Open questions, such as Problem 10, are marked on the alternatives considered and on whether each control could fail.

[![Five bars showing how the marks divide inside each piece: the ODK portfolio by checkpoint, the build stages and the labs in equal shares, the four marks of one problem, and the seven headings of the dossier rubric.](../assets/figures/assess-marks-inside.svg)](../assets/figures/assess-marks-inside.svg)

*How each piece divides. Build stages and labs count equally; half of each problem's marks are for the method; the dossier's largest shares are for requirements and evidence, under the rubric below.*

## Design dossier and defence
{: #dossier}

The dossier is one page with seven sections, supported by a [benchmark card](../benchmark-card.md), the data and the analysis. You defend it to two reviewers: ten minutes to present and ten of questions. The card is supporting evidence within the existing marks, not a new graded component.

| Marked on | Full marks when | Marks |
| --- | --- | --- |
| Requirements | Each names a quantity, a limit, the conditions and a test that can fail; every limit is dated before the data | 5 |
| Design values | Each has a source, or says "to confirm by measurement"; academic methods, datasets and software have [citations and provenance](../references/citing-the-course.md) | 4 |
| Budgets | They add up in consistent units, and the binding requirement is named with its margin | 4 |
| Evidence | The benchmark card fixes the task, reference, split, baseline, metric and failure policy; every result has a rung in [Module 20](../modules/20-system-design-and-evidence.md), with simulated and measured values separate | 5 |
| Refusal | One fault has been shown to raise a flag instead of a number | 2 |
| Open risks | Each names what would show it and the next test | 2 |
| Defence | Answers stay within the evidence; the three strongest objections are recorded with what changed | 3 |

A negative result from a sound test earns full marks. A dossier outside [Scope and safe use](../responsible-innovation.md) is returned unmarked: no recording on a person, no hazardous analyte, no diagnostic claim.

**Questions reviewers ask**

- Which number, under which definition, over what averaging time?
- How many independent devices and days?
- What was held out, and when were the limits fixed?
- Which blank or interferent could have given the same result?
- Which requirement binds, and which input behind it is least certain?
- What result would have made you drop the design?
- What does the reading not mean?

## One standard of evidence on every route

The standard is the same: a claim must be bounded by a reproducible test. The measurements, acceptance checks and eligible claims differ by route.

| Path or access mode | Label | What bounds the claim |
| --- | --- | --- |
| Path A · [ODK](../odk.md) | ODK measurement | The actual devices, days, environments and independent references tested |
| Path B · Independent reference build | Bench measurement | The actual reference-build components and validation conditions |
| Dataset/replay access for either path | Synthetic or public dataset, as appropriate | Synthetic results establish model behaviour; public measurements support only the conditions and instruments in that dataset |

Assign each result its rung using [Module 20](../modules/20-system-design-and-evidence.md), rather than assigning a rung to the route itself. An ODK result describes the tested kit and workflow. It does not confirm the reference build's numbers, and a purchased sensor moves no claim up a rung. A report that presents synthetic data as a measurement is returned.
