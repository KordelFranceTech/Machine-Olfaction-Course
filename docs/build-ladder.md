---
layout: course
title: "Build track"
section: build
kicker: "Ten stages from a model to two sensors on a robot"
meta: "Path B · Independent reference build · synthetic data support every stage"
math: true
description: "The Path B build track: ten stages from a model to two sensors on a robot, each adding one part to the reference build and ending with an acceptance test."
---

**Path B** teaches the independent reference instrument. For the recommended **Path A**, follow the [Scentience ODK experiments](odk-track.md) alongside the same modules.

Each stage adds one part to the [reference build](the-device.md) and ends with an acceptance test. Do not start a stage until the one before it passes: a fault found at B2 costs an afternoon, and the same fault found at B8 costs a month.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## How a stage works

Every stage page has the same seven parts.

| Part | What it gives you |
| --- | --- |
| Parts | The specification that matters, by class of component |
| Steps | The order of work |
| Acceptance test | Numbers the result must meet before you move on |
| When it fails | Symptoms, likely causes, fixes |
| Without a bench | A synthetic dataset and the same analysis |
| ODK route | A related kit experiment or synthetic exercise; use the kit's own evidence checkpoints |
| Safety | Hazards specific to the stage |

Keep a build log. For each session record the date, electrode and liquid lot numbers, room temperature and humidity, and every acceptance number. Module 11 turns that log into an uncertainty budget.

## The ten stages

| Stage | You make | Acceptance test | Reasoning |
| --- | --- | --- | --- |
| [B0](build/b0-model-and-parts.md) | A response model and a parts list | Predicted oxygen current within a factor of two of the B3 result | [01](modules/01-molecules-and-measurement.md)–[03](modules/03-transport-and-partitioning.md) |
| [B1](build/b1-potentiostat-check.md) | A working potentiostat | Known resistor and capacitor recovered within 2 %; noise floor recorded | [06](modules/06-electrochemical-methods.md), [10](modules/10-electronics-and-embedded-systems.md) |
| [B2](build/b2-electrode-and-film.md) | An electrode with a film of known thickness | Film resistance within 15 % of prediction; response time scales as thickness squared | [04](modules/04-electrode-interfaces.md), [05](modules/05-ionic-liquids-and-materials.md) |
| [B3](build/b3-choose-the-potential.md) | An operating potential and an oxygen calibration | Three blanks; potential on a plateau and clear of water; linear calibration | [02](modules/02-thermodynamics-and-redox.md), [06](modules/06-electrochemical-methods.md) |
| [B4](build/b4-cartridge-and-contacts.md) | A removable cartridge and flow cell | Twenty insertions: contact resistance steady, no leak | [09](modules/09-sample-storage-and-modularity.md) |
| [B5](build/b5-sampling-path.md) | A sampling path | Recovery of each vapour through filter and dryer measured, with and without bypass | [07](modules/07-sampling-and-fluidics.md), [08](modules/08-humidity-filtration-and-conditioning.md) |
| [B6](build/b6-base-electronics.md) | Base electronics and firmware | Eight-hour unattended log, timestamps and fault flags intact | [10](modules/10-electronics-and-embedded-systems.md) |
| [B7](build/b7-calibration.md) | A calibrated instrument | Detection limit from blanks, confirmed on a different day | [11](modules/11-calibration-and-uncertainty.md) |
| [B8](build/b8-four-element-array.md) | A four-element array | Two vapours separated from humidity on a day the model has not seen | [13](modules/13-arrays-and-selectivity.md)–[15](modules/15-machine-learning-and-domain-shift.md) |
| [B9](build/b9-two-units-on-a-mobile-base.md) | Two units on a mobile base | Source reached in a fan-driven plume in repeated trials | [16](modules/16-olfaction-and-active-sampling.md)–[19](modules/19-multimodal-fusion.md) |

[![The ten build stages B0 to B9 in order, each with what is made and its acceptance test, joined by arrows; dashed links show that the B3 result checks the B0 prediction and that the B1 noise floor bounds the detection limit at B7.](assets/figures/build-dependency.svg)](assets/figures/build-dependency.svg)

*Each stage must pass before the next starts. Two results reach across the ladder: B3 checks the prediction made at B0, and the noise floor recorded at B1 bounds the detection limit at B7.*

## B0 · Model and parts
{: #b0}

Write the steady-current model $$i_\mathrm{ss} = nFADKc_g/L$$ and the response-time estimate $$L^2/D$$ as code, with every input traceable to a datasheet or a paper. Use it to choose the film volume and the current range of the potentiostat before ordering. The [integrated example](integrated-example.md) is a starting point. [Full stage page](build/b0-model-and-parts.md).

## B1 · Potentiostat on a dummy cell
{: #b1}

Replace the electrode with a resistor in series with a parallel resistor and capacitor. Chronoamperometry and impedance must return the known values within 2 %. Record the noise floor with the input open and with the dummy cell; that number bounds every detection limit that follows. Measure contact resistance with a shorting chip in place of the cartridge. [Full stage page](build/b1-potentiostat-check.md).

## B2 · Electrode and film
{: #b2}

Deposit the ionic-liquid film, check the dose by mass, and confirm resistance and response time. [Full stage page](build/b2-electrode-and-film.md).

## B3 · Choose the potential
{: #b3}

Run blanks in nitrogen, dry air and humid air, pick the operating potential, and calibrate on oxygen. [Full stage page](build/b3-choose-the-potential.md).

## B4 · Cartridge and contacts
{: #b4}

Mount the chip in a carrier that seats on spring-loaded pins under a lid with one straight flow channel. Insert and remove it twenty times; contact resistance must stay within 0.5 Ω of its first value, and the leakage between adjacent pins must stay above 1 GΩ. [Full stage page](build/b4-cartridge-and-contacts.md).

## B5 · Sampling path
{: #b5}

Add inlet, particle filter, dryer and bypass. For each test vapour, compare the response with and without each element. A dryer that removes water also removes polar vapours, so recovery is a measured number, never an assumption. [Full stage page](build/b5-sampling-path.md).

## B6 · Base electronics
{: #b6}

Move from the bench potentiostat to an embedded board with timing, logging, radio and fault flags. The test is an eight-hour unattended run with no missed samples. [Full stage page](build/b6-base-electronics.md).

## B7 · Calibration
{: #b7}

Calibrate against prepared concentrations, estimate the detection limit from the blank distribution, and repeat on a different day with a freshly prepared standard. [Full stage page](build/b7-calibration.md).

## B8 · Four-element array
{: #b8}

Run four films in one flow cell: two identical and two different. Show which vapours the array can separate, and test the classifier on data from a day it was not trained on. [Full stage page](build/b8-four-element-array.md).

## B9 · Two units on a mobile base
{: #b9}

Mount two calibrated units on a slow ground robot in a fan-driven plume of a benign vapour. Compare arrival times, then run the surge-and-cast search from [Module 17](modules/17-navigation-by-scent.md). [Full stage page](build/b9-two-units-on-a-mobile-base.md).

[![Ten cards, one for each build stage, each with one number from its acceptance test: a factor of two at B0, 2 percent at B1, 15 percent at B2, three blanks at B3, twenty insertions at B4, two paths at B5, eight hours at B6, two days at B7, four films at B8 and two units at B9.](assets/figures/build-pass-marks.svg)](assets/figures/build-pass-marks.svg)

*One number from each stage's test, taken from the summaries above. The stage pages give the full tests.*

## ODK route

The [ODK route](odk.md) connects the same scientific questions to a ready-made instrument. Its [eight experiment stages](odk-track.md) begin with app recording, then cover data quality, environmental effects, repeatability, held-out validation, programming, robotics and OVLM evaluation. The [course plan](curriculum.md#odk-alongside-the-course) maps them alongside B0–B9 and the modules.

Use the B0–B4 teaching datasets to study the underlying electrochemistry without fabricating a sensor. ODK experiments extend the later sampling, validation and robotics themes with their own checkpoints. Keep the kit's documented units: an ODK output is not automatically a current, an independent electrode or a calibrated reference concentration, and the build's numerical limits are not ODK specifications.

## Data-only route

Each stage's synthetic files live in `docs/assets/data/build/`. They are generated by simple models plus noise and are labelled as synthetic in their first line. Load them with any tool that skips comment lines, for example `pandas.read_csv(path, comment="#")`. The scripts that made them, and reference solutions for the figures, are in the repository's `tools/` folder.

> **Safety**
>
> Wear gloves and eye protection when handling ionic liquids. Never heat a wet tetrafluoroborate liquid. Use compressed nitrogen only in a ventilated room. The build is not tested on people at any stage. See [scope and safe use](responsible-innovation.md).
{: .safety-box}
