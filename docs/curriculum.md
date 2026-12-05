---
layout: course
title: "Course plan"
kicker: "For students and instructors · What goes with what, and when"
meta: "Five parts · twenty modules · ten build stages · eleven labs · three routes"
---

**After this page you can** see which modules, stages and labs belong together, and fit them into fourteen weeks at a bench or ten weeks on data.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Five parts

| Part | Modules | Build stages | Labs | You finish able to |
| --- | --- | --- | --- | --- |
| 1 · Foundations | [01](modules/01-molecules-and-measurement.md)–[03](modules/03-transport-and-partitioning.md) | [B0](build/b0-model-and-parts.md), [B1](build/b1-potentiostat-check.md) | [01](labs/01-units-and-measurement.md) | Predict the oxygen current before buying anything |
| 2 · The sensing element | [04](modules/04-electrode-interfaces.md)–[06](modules/06-electrochemical-methods.md) | [B2](build/b2-electrode-and-film.md), [B3](build/b3-choose-the-potential.md) | [03](labs/03-impedance-and-identifiability.md) | Make a film of known thickness and choose its operating potential |
| 3 · The instrument | [07](modules/07-sampling-and-fluidics.md)–[11](modules/11-calibration-and-uncertainty.md) | [B4](build/b4-cartridge-and-contacts.md)–[B7](build/b7-calibration.md) | [02](labs/02-transport-and-storage.md), [04](labs/04-calibration-and-uncertainty.md) | Deliver a sample unchanged and report a detection limit that holds on a second day |
| 4 · Signals to meaning | [12](modules/12-breath-sensing-and-clinical-evidence.md)–[15](modules/15-machine-learning-and-domain-shift.md) | [B8](build/b8-four-element-array.md) | [05](labs/05-array-design.md), [06](labs/06-drift-and-validation.md) | Separate two vapours from humidity on a day the model has not seen |
| 5 · Olfaction for robots | [16](modules/16-olfaction-and-active-sampling.md)–[20](modules/20-system-design-and-evidence.md) | [B9](build/b9-two-units-on-a-mobile-base.md) | [07](labs/07-plume-and-timing.md)–[11](labs/11-fusing-vision-gas-and-wind.md) | Find a source by scent, compare the array with human ratings, fuse gas with wind and vision, and defend the evidence |

Read a module before the stage that uses it. Stage B1 is the one exception: it comes before Modules 06 and 10 in reading order, so read two sections ahead, [Three measurements](modules/06-electrochemical-methods.md#three-measurements) and [Two amplifiers around a cell](modules/10-electronics-and-embedded-systems.md#two-amplifiers-around-a-cell).

## Three routes

| Route | Needs | Stages done in hardware |
| --- | --- | --- |
| Bench build | A potentiostat, the [parts by class](the-device.md#parts-by-class), test gases, a ventilated room | B1 to B9 |
| [ODK](odk.md) | A ready-made kit (the Scentience Olfactory Development Kit), a computer with Bluetooth, a developer key, a closed box, a pipette | B5 to B9, on the kit's own channels |
| Data only | A laptop with Python 3, numpy, scipy, pandas and matplotlib | None |

Whatever a route does not do in hardware it does on the stage's synthetic dataset, under the same acceptance test. Every route reads all twenty modules and does all eleven labs.

## Fourteen weeks at the bench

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

## Ten weeks on data

For a seminar with no bench. Each stage is done from its **Without a bench** section.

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

## Mixing routes

A class rarely has one bench per group. The routes combine.

| The class has | Plan |
| --- | --- |
| One bench and several kits | One group builds B1 to B4 and shows each acceptance test to the class. Every group does B5 to B8 on a kit, and B9 on a pair |
| Two kits and no bench | The ten-week plan. The kits go round for B5 to B8 recordings, then work as a pair for B9 and Labs 07 and 09 |
| A bench for every group, two kits | The fourteen-week plan. Groups that fall behind at B8 take B9 on the kits |
| Laptops only | The ten-week plan as written |

Mark every result with its route: bench, kit or synthetic. The [teaching guide](teaching-guide.md) covers group size, preparation and marking. The [assessments](assessments/index.md) are the same on every route.
