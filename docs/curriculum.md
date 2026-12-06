---
layout: course
title: "Course plan"
kicker: "For students and instructors · What goes with what, and when"
meta: "Five parts · twenty modules · eleven labs · two practical paths"
description: "Syllabus for Foundations of Machine Olfaction: two practical paths, twenty modules each tied to a testable skill, and a fourteen-week or ten-week plan."
---

**After this page you can** choose a practical path, connect each module to a testable skill, and plan fourteen weeks with hardware or ten weeks using datasets and simulation.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you will be able to do

By the end of the course, you can:

1. Define a chemical measurand, convert its units and distinguish a sensor response from a chemical or semantic interpretation.
2. Derive a transport or electrochemical model, state its assumptions and design a measurement that could contradict it.
3. Record an auditable experiment: units, clocks, environmental context, repeats, missing data and provenance.
4. Estimate response, repeatability and uncertainty, and state which concentration or selectivity claims still need an independent reference.
5. Fit a causal signal-processing and learning pipeline, test it on held-out sessions and compare it with simple baselines.
6. Use chemical measurements in a robot or multimodal task, accounting for delay, pose, other sensors and failure cases.
7. Defend a bounded conclusion with a reproducible [benchmark card](benchmark-card.md), a design dossier and relevant academic sources.

## Five parts

| Part | Modules and labs | Shared outcome | Path A · ODK checkpoint | Path B · self-build checkpoint |
| --- | --- | --- | --- | --- |
| 1 · Foundations | Modules [01–03](modules/index.md); Lab [01](labs/01-units-and-measurement.md) | Define quantities and predict how transport affects a measurement | [O0–O1](odk-track.md#o0): inspect a local recording and its units | [B0–B1](build-ladder.md#b0): predict a response and check the readout |
| 2 · The sensing element | Modules [04–06](modules/index.md); Lab [03](labs/03-impedance-and-identifiability.md) | Explain current and impedance, fit a model and identify what its data cannot establish | [O2–O3](odk-track.md#o2): measure repeatability; use synthetic electrochemical data for internal-mechanism exercises | [B2–B3](build-ladder.md#b2): test film geometry and choose an operating potential |
| 3 · The instrument | Modules [07–11](modules/index.md); Labs [02](labs/02-transport-and-storage.md), [04](labs/04-calibration-and-uncertainty.md) | Separate sample delivery, instrument response and logging; quantify uncertainty | [O1–O3](odk-track.md#o1), [O5](odk-track.md#o5): audit timing and context, repeat trials, implement a documented interface | [B4–B7](build-ladder.md#b4): verify contacts, sampling, logging and reference-based calibration |
| 4 · Signals to meaning | Modules [12–15](modules/index.md); Labs [05](labs/05-array-design.md), [06](labs/06-drift-and-validation.md) | Assess identifiability and distinguish a held-out result from a confounded score | [O4](odk-track.md#o4): compare channel and environmental baselines across sessions | [B8](build-ladder.md#b8): test a four-element array on an unseen day |
| 5 · Olfaction for robots | Modules [16–20](modules/index.md); Labs [07–11](labs/index.md) | Compare search, representation and fusion methods, then defend the evidence | [O6–O7](odk-track.md#o6): robot or OVLM comparison with measured or explicitly simulated inputs | [B9](build-ladder.md#b9): evaluate two units on a mobile base and defend the dossier |

Read a module before the stage that uses it. Stage B1 is the one exception: it comes before Modules 06 and 10 in reading order, so read two sections ahead, [Three measurements](modules/06-electrochemical-methods.md#three-measurements) and [Two amplifiers around a cell](modules/10-electronics-and-embedded-systems.md#two-amplifiers-around-a-cell).

[![A fourteen-week timeline of the course: the five parts, the modules read and the labs done each week in the middle, the ODK checkpoints O0 to O7 of Path A above, and the build stages B0 to B9 of Path B below.](assets/figures/course-map.svg)](assets/figures/course-map.svg)

*Both paths share the reading and the labs week by week; only the practical row differs. Part 5 and the capstone take the last four weeks on either path.*

## Two practical paths

Both paths follow the same twenty modules and eleven labs. **Path A is encouraged** for students who want to concentrate on experimental data, AI and robotics using a ready-made instrument. Path B develops the underlying electrochemical hardware skills.

| Path | You need | Practical work |
| --- | --- | --- |
| **A · Scentience ODK (recommended)** | A ready-made kit and the mobile app; a laptop for analysis | [O0–O7](odk-track.md): recording, experiments, validation, programming, robotics and model evaluation |
| **B · Independent reference build** | A potentiostat, the [parts by class](the-device.md#parts-by-class), suitable laboratory facilities and supervision | [B0–B9](build-ladder.md): model, fabricate, characterise and integrate the teaching instrument |

Path B builds an independent educational instrument. It is not a Scentience device, and its recipes and design values do not describe ODK internals. Path A uses the ODK through its documented interfaces; its concentration claims need their own supporting measurements.

**Working without hardware is an access mode for either path.** Use labelled synthetic data, suitable public recordings, replay and simulation to practise the same analysis. State which physical experiments remain unperformed. A replay can verify software behaviour without establishing the performance of a real sensor.

Choose one path's practical checkpoints with the instructor; selected comparisons are welcome, but completing both full hardware paths is not required. Use the build's synthetic datasets for electrochemical exercises that your chosen path does not implement physically. The standard of evidence is shared; the measured quantities and tests differ.

## Fourteen weeks at the bench

**Path B · Independent reference build.**

One three-hour bench session a week, except where the table says otherwise. The stage pages set the session counts.

| Week | Read | Bench | Lab |
| --- | --- | --- | --- |
| 1 | 01, 02, 03 | None | 01 |
| 2 | 04, 05 | B0 at a desk; B1 | |
| 3 | 06 | B2, with an overnight check | 03 |
| 4 | 07, 08 | B3 | |
| 5 | 09 | B4 | 02 |
| 6 | 10 | B5, first session | |
| 7 | 11 | B5, second session | 04 |
| 8 | 12 | B6: two sessions, then the eight-hour run | |
| 9 | 13 | B7: two sessions on different days | |
| 10 | 14, 15 | B8, days 1 to 3 | 05 |
| 11 | 16, 20 | B8, days 4 to 6 | 06; 08 begins |
| 12 | 17 | B9: lag match and parked tests | 07, 09 |
| 13 | 18, 19 | B9: search and control trials | 10, 11 |
| 14 | | Dossier defence | 08 ends |

- **Up to nineteen bench sessions in fourteen weeks.** Weeks 8 to 11 and 13 need more than one. A B8 day is a run of two and a half hours, so a group can share the six days by rota.
- **Lab 08 is the capstone.** It runs for three to five weeks and ends with a defence of the [design dossier](design-studio.md). It needs Module 20, so that module is read early.
- **Workload.** The modules total about 83 hours of reading, the labs about 30 before the capstone, the bench about 60. Plan on 12 hours a week, more in weeks 10 and 11.

[![Left: bench sessions in each of the fourteen weeks on Path B: one a week from week 2 to week 7, two in weeks 8, 9 and 13 and three in weeks 10 and 11, nineteen in all. Right: about 83 hours of reading, 30 of labs and 60 at the bench.](assets/figures/curriculum-bench-load.svg)](assets/figures/curriculum-bench-load.svg)

*The bench load is uneven: ten of the nineteen sessions fall in weeks 8 to 11. Reading still takes more hours than the bench.*

## ODK alongside the course

**Path A · Scentience ODK, recommended.**

Keep the five-part progression and the fourteen-week reading/lab schedule above. Substitute the following kit activities for the bench sessions, or choose selected activities to complement a build. O0–O7 are practical checkpoints, not eight extra modules or an additional required hardware course.

| Weeks | ODK activity | Connection to the existing course |
| --- | --- | --- |
| 1 | [O0](odk-track.md#o0): first app recording and local export | Module 01 and Lab 01: define the quantity and its units |
| 2 | [O1](odk-track.md#o1): inspect fields, timing and missingness | Use the [ODK notebook](odk-data.md); keep B0–B1 model/dummy-cell work synthetic |
| 3–4 | [O2](odk-track.md#o2): repeated baselines, temperature and humidity | Modules 04–08 explain response mechanisms; B2–B3 and Lab 03 remain electrochemical teaching datasets |
| 5–7 | [O3](odk-track.md#o3): repeated response and recovery | Sampling and uncertainty in Modules 07–11, Labs 02 and 04; concentration calibration requires an independent reference |
| 8 | [O5](odk-track.md#o5): an SDK logger or local replay application | Module 10's timing, logging and fault handling; review Module 12's evidence limits |
| 9–11 | [O4](odk-track.md#o4): features and a held-out day | Modules 13–15, Labs 05–06; begin the dossier and reserve the test sessions early |
| 12–13 | [O6](odk-track.md#o6): simulation and, where available, robot trials | Modules 16–19, Labs 07 and 09–11; measure timing before fusing streams |
| 11–14 | [O7](odk-track.md#o7): OVLM comparison and dossier | Module 20 and Lab 08; compare with a baseline, report limitations and defend one supported claim |

App recording and the first data analysis need no cloud-model key. Choose one programming interface for O5; when SDK access or a kit is unavailable, use replay and mark live acquisition untested. Robot hardware and cloud inference are extensions: simulation and the app's edge model support the course without them. Use the synthetic model exercises if no model interface is available.

Plan repeat sessions across days rather than treating thousands of neighbouring samples as independent evidence. Ordinary ambient observations are sufficient for the early stages. Any controlled exposure needs a suitable supervised protocol; no stage requires generating the compounds listed in the onboarding email.

## Ten weeks on data

For a seminar using the data-only access mode. Work reference-build stages from their **Without a bench** sections, and use the [ODK recording example](odk-data.md) and replay for the corresponding Path A methods.

| Week | Read | Stage datasets | Lab |
| --- | --- | --- | --- |
| 1 | 01, 02, 03 | B0 | 01 |
| 2 | 04, 05, 06 | B1, B2, B3 | 03 |
| 3 | 07, 08, 09 | B4, B5 | 02 |
| 4 | 10, 11 | B6, B7 | 04 |
| 5 | 12, 13 | B8: response matrix and rank | 05 |
| 6 | 14, 15 | B8: the unseen day | 06 |
| 7 | 16, 17 | B9 | 07, 09 |
| 8 | 18, 20 | | 10; 08 begins |
| 9 | 19 | | 11 |
| 10 | | Dossier defence | 08 ends |

Part 5 takes four of the ten weeks. That is deliberate: search, alignment and fusion are where a reader with no bench can do original work. Plan on 13 hours a week; weeks 2 and 3 are the heaviest.

[![A ten-week timeline for the data-only plan: the five parts, the modules read, the stage datasets B0 to B9 and the labs in each week, with the capstone lab across weeks 8 to 10.](assets/figures/curriculum-ten-weeks.svg)](assets/figures/curriculum-ten-weeks.svg)

*The ten-week plan in the same layout as the course map above. Weeks 2 and 3 each carry three modules and two or three stage datasets; Part 5 has four weeks.*

## Mixing routes

A class rarely has one bench per group. The routes combine.

| The class has | Plan |
| --- | --- |
| One bench and several kits | One group builds B1 to B4 and shows each acceptance test to the class. Groups use O0–O7 for kit experiments, with independently checked timing for any two-kit robot trial |
| Two kits and no bench | The reading plan with shared ODK sessions; use O0–O4 recordings, then O6 alongside Labs 07 and 09 |
| A bench for every group, two kits | The fourteen-week plan. Groups can compare the build with the ODK or use O6 for robotics, measuring the kit's delay independently |
| Laptops only | The ten-week plan as written |

Mark every result by its source: Path A ODK measurement, Path B reference-build measurement, public recording or synthetic data. The [teaching guide](teaching-guide.md) covers group size, preparation and marking. The [assessments](assessments/index.md) share grading weights, with tests matched to the selected path.
