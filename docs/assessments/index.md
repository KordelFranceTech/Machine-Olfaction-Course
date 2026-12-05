---
layout: course
title: "Assessments"
kicker: "Assessments · What is marked, and how"
meta: "Four kinds of evidence · one standard on every route"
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
| Acceptance tests | 30 % | The build log of stages [B0 to B9](../build-ladder.md) |
| Labs 01 to 07 and 09 to 11 | 25 % | The items each [lab](../labs/index.md) asks you to hand in |
| [Problem set](problem-set.md) | 20 % | Twenty-four problems across the five parts, with [solutions](solutions.md) |
| [Design dossier](../design-studio.md) and its defence | 25 % | [Lab 08](../labs/08-capstone-studio.md), the capstone |

The weights are a starting point; an instructor may move them. The [teaching guide](../teaching-guide.md) says how to run each piece.

## Acceptance tests

Each stage counts equally. A stage earns its marks when the log shows four things.

- **The session record:** date, electrode and liquid lot numbers, room temperature and humidity.
- **Every acceptance number,** with units, beside the stage's pass value.
- **The data file,** so that someone else can repeat the analysis.
- **For a failure,** the symptom, the cause from the stage's "When it fails" table, and the repeat.

A failed test that is diagnosed and repeated earns full marks. A pass with no log earns none.

## Labs

Each lab counts equally and is marked on its hand-in items, against its own "What good work shows" section. Each coded result needs one hand calculation beside it. A figure needs axes with units, and a caption that says whether the data are measured or synthetic.

## Problem set

Each problem is marked out of four: two for the method, one for units and stated assumptions, one for the result. A correct number with no working earns one mark. Open questions, such as Problem 10, are marked on the alternatives considered and on whether each control could fail.

## Design dossier and defence
{: #dossier}

The dossier is one page with seven sections. You defend it to two reviewers: ten minutes to present and ten of questions.

| Marked on | Full marks when | Marks |
| --- | --- | --- |
| Requirements | Each names a quantity, a limit, the conditions and a test that can fail; every limit is dated before the data | 5 |
| Design values | Each has a source, or says "to confirm by measurement" | 4 |
| Budgets | They add up in consistent units, and the binding requirement is named with its margin | 4 |
| Evidence | Every result has a rung on the evidence ladder of [Module 20](../modules/20-system-design-and-evidence.md); predicted and measured values sit in separate columns; failures are kept | 5 |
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

## One standard on every route

The tests, the labs and the rubric are the same on the bench, with a kit and on data alone. Only the label changes.

| Route | Label | Highest rung it can reach |
| --- | --- | --- |
| Bench build | Bench | Rung 4 at best, at stage B9 |
| [ODK](../odk.md) | Kit | Rung 4 at best, with held-out days and a second kit |
| Data only | Synthetic | Rung 1, whatever the size of the effect |

A kit result describes the kit. It does not confirm the reference build's numbers, and a purchased sensor moves no claim up a rung. A report that presents synthetic data as a measurement is returned.
