---
layout: course
title: "Capstone studio"
section: labs
kicker: "Lab 08 · goes with all ten stages"
meta: "Three to five weeks · needs Module 20 and your earlier labs"
math: true
description: "Lab 8, the capstone studio: change one thing in a sensing system, name the requirements the change puts at risk, and build the evidence that it worked."
---

**Question.** You change one thing in a sensing system or its application. Which requirements does the change put at risk, what evidence would show that it worked, and can you defend that evidence in front of reviewers?

> **Path A · ODK application · O7 · an application you can defend**
>
> Build the capstone around a local recording workflow, a held-out condition classifier, a robot integration, or a comparison with the app's edge OVLM. Use the [design dossier](../design-studio.md) and [O7](../odk-track.md#o7). **Hand in:** versioned inputs, a simple baseline, held-out results, one tested failure path and your limits of interpretation. The calculator below models the reference build; its film dimensions, microamp values and detection limits are not ODK parameters. Use a separate budget in your actual units. A measured concentration detection limit remains unestablished without reference standards.
{: .odk-box}

[![Stacked bars of the time to 90 % of a step for the reference build and three variants, split into film, gas path, filter and processing, against the 6 s requirement.](../assets/figures/lab08-response-budget.svg)](../assets/figures/lab08-response-budget.svg)

*Model output, not a measurement. The budget shows where each design spends its response time: routing the sample through the dryer adds 3 s to the gas path and breaks the 6 s limit.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab08-capstone-studio.ipynb`](../assets/notebooks/lab08-capstone-studio.ipynb), a budget calculator. It uses numpy, scipy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab08_capstone_studio.py`.
- A copy of the [design dossier](../design-studio.md) and [benchmark card](../benchmark-card.md), the list of [design variants](../derivative-projects.md), and [Scope and safe use](../responsible-innovation.md).
- Your results from the earlier labs and stages.
- Three relations from [Module 20](../modules/20-system-design-and-evidence.md): the noise of a $$T$$-second average, the detection limit over a slope $$b$$, and the response time as a sum of delays.

$$ \sigma(T) = \sqrt{\sigma_s^2\,\frac{\Delta t}{T} + \frac{(rT)^2}{2}}, \qquad c_\mathrm{limit} = \frac{3.3\,\sigma(T)}{b}, \qquad t_{90} = t_\mathrm{film} + t_\mathrm{path} + t_\mathrm{filter} + t_\mathrm{processing} $$

The calculator reads a design as a table of values with sources. Every result it gives is a model. Lines marked `# TASK` are the ones you change.

## One capstone, two paths

Choose Path A to evaluate an ODK application, or Path B to evaluate the independent reference build or one of its design variants. Both paths must compare a declared change with a baseline under the same conditions. The evidence can be measured, replayed or simulated; state which, and do not claim that replay verifies physical hardware. Complete one capstone, not both.

Use the [benchmark card](../benchmark-card.md) to distinguish the task from the sensor. Detecting an event, quantifying a calibrated concentration, classifying a recorded condition, localising a source and describing a scene require different references and metrics. A successful result for one is not automatically evidence for the others.

[![Diagram: one declared change goes down Path A, an ODK application, or Path B, the reference build or a variant, and is compared with a baseline under the same conditions. Five tasks follow in order, each with what it hands in: choose and scope, write requirements, budget the variant, collect evidence, defend.](../assets/figures/lab08-capstone-path.svg)](../assets/figures/lab08-capstone-path.svg)

*The capstone at a glance. Both paths meet at the same comparison, and each of the tasks below hands in what is named under its box.*

## Tasks

1. **Choose and scope.** Pick one design variant, or an ODK application from the [projects](../projects/index.md). Write sections 1 and 2 of the dossier: the question, the decision its answer supports, the measurand, and what the reading is not. *Hand in* both sections, checked against Scope and safe use.
2. **Write requirements.** Write three to five. Each names a quantity, a limit, the conditions and a test that can fail. One must be a refusal: a fault that raises a flag instead of a number. Enter them in the notebook's `REQUIREMENTS` table. *Hand in* sections 3 and 5, with the date on which each limit was fixed.
3. **Budget the variant.** Enter your variant in `VARIANTS` as changed rows. Give each a source: a paper, a datasheet, a derivation, an earlier lab, or "to confirm by measurement". Run the calculator. *Hand in* section 4; the signal, detection limit, response time, error and running time beside the reference; the verdict on each requirement; and the tolerance on the input behind your narrowest margin. For an ODK application, use a separate table of measured sampling intervals, gaps, response or processing delays, runtime and validation errors in their actual units; mark unknowns explicitly. Use the calculator only for quantities its model represents, and claim a concentration detection limit only with reference-based calibration.
4. **Collect evidence.** Complete the benchmark card before evaluating: task and context, reference independent of predictions, session split, simple and environmental baselines, metric, uncertainty and failure policy. Fill section 6 from your labs and stages: one row per test, pass or fail, with its rung on the evidence ladder, the devices and days, and the data file. Keep predicted and measured values in separate columns. *Hand in* sections 6 and 7 and the benchmark card, with the next test for each open risk and [citations](../references/citing-the-course.md) for the methods, data and software used.
5. **Defend.** Present the dossier to two reviewers in ten minutes and answer questions for ten more. Reviewers ask the questions in Module 20's box "How to read a claim". *Hand in* their three strongest objections and what you changed.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 3.** The notebook ships with the reference build and three example variants. The numbers below belong to that model. For an ODK application, good work instead shows relevant measured timings and validation errors beside dated requirements, and keeps unknown calibration quantities unknown.

| Quantity | Reference | Through the dryer | Gel film, 6 µm | Warm film, 50 °C |
| --- | --- | --- | --- | --- |
| Current in air | 26.9 µA | 26.9 µA | 121 µA | 61.9 µA |
| Detection limit at 1 s | 0.12 % | 0.12 % | 0.026 % | 0.050 % |
| Response time | 4.3 s | 7.3 s | 1.9 s | 2.9 s |
| Running time | 14.8 h | 14.8 h | 14.8 h | 11.8 h |
| Fails | None | 6 s limit | Input range | None |
| Values still to confirm | 1 | 1 | 2 | 4 |

The dryer path breaks the 6 s limit, so that requirement decides the path. The gel film is faster and more sensitive, and then overloads the 100 µA input in air: on that range a film may be no thinner than 7.7 µm. Stages that pass alone can fail together. The warm film passes every check with four inputs unconfirmed, and one of them, the solubility, can only move against it. A pass that rests on unknowns is a list of tests.

For the reference build, the 6 s limit leaves 4.2 s for the film. That allows a film of at most 35 µm, a dose of 1.29 µL, or a vapour diffusivity of at least $$1.8\times10^{-10}$$ m²/s. Eight hours of running allows an average load of 370 mW.

[![A grid of five requirements against four designs, each cell giving the computed value and its margin; two cells fail. A last row counts the inputs each design still has to confirm by measurement.](../assets/figures/lab08-verdicts.svg)](../assets/figures/lab08-verdicts.svg)

*Model output, not a measurement. The dryer route fails on response time and the gel film on input range. The warm film passes every check but rests on four values still to confirm.*

**Task 2.** "The gel film is stable" is a wish. "The calibration slope after an hour of vibration is within 5 % of the slope before, from five oxygen levels measured on the same day with the same gas blend" is a requirement. Fix the 5 % before the test.

**Task 4.** A result from this notebook, or from a stage's synthetic file, is rung 1 whatever its size. One chip on one day is rung 2. State the definition with each number: stage B7's detection limit uses a factor of 3.54 on the blank scatter and Module 20's uses 3.3, and both give 0.12 % oxygen here.

**Task 5.** Reviewers look for six things.

- Every requirement has a test that could fail, with a limit dated before the data.
- Every design value has a source, or says "to confirm by measurement".
- The budgets add up, in consistent units, and the binding requirement is named.
- Every result has a rung, and no simulated number sits in a measured column.
- A refusal has been tested, and failures, missing records and abstentions have a declared scoring policy.
- Each open risk names its next test.

A negative result from a sound test earns full marks. Marking follows the [assessment rubrics](../assessments/index.md).

</details>

> **Path B · Independent reference build**
>
> Write the requirement table and the budgets before [stage B0](../build/b0-model-and-parts.md). After [stage B7](../build/b7-calibration.md), replace each design value with the measured one and run the calculator again. A pass at [stage B9](../build/b9-two-units-on-a-mobile-base.md) is rung 4 at best, so report it as that.
{: .build-box}

## Going further

- **Correlated shares.** If one temperature reading feeds two corrections, their errors add before squaring: Module 20 gets 11.4 % where independence gave 9.0 %. Propagate your own budget by simulation and compare.
- **Swap dossiers.** Give your dossier to another group and ask them to repeat one test from it alone. Agreement is the first step toward rung 5.
