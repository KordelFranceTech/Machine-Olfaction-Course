---
layout: default
title: 'Foundations of Machine Olfaction'
---

<a id="page-top"></a>

# Foundations of Machine Olfaction

**Build a chemical sensor from first principles, then teach a robot to use it.**

![A ripple across a liquid surface becomes an electrical signal.](assets/scenes/hero.webp){: width="1600" height="901"}

A camera receives light and a microphone receives pressure. A chemical sensor has to bring molecules to a material, let them react, and measure the change. This course follows that chain by building one instrument, an ionic-liquid electrochemical vapour sensor, and then putting it on a robot. It is written for first-year graduate students in mathematics, computer science, engineering and the physical sciences.

| Start here | What you will find |
| --- | --- |
| [What you will build](the-device.md) | The instrument, its design values and its parts |
| [Build track](build-ladder.md) | Ten stages, each with an acceptance test and a synthetic dataset |
| [ODK route](odk.md) | The same experiments on a ready-made kit, with no sensor to build |
| [Modules](modules/index.md) | The reasoning behind every stage, in five parts |
| [Labs](labs/index.md) | Eleven notebooks, one for each stage and theme |
| [Prerequisite check](getting-started.md) | A short diagnostic and a bridge for your background |

## The instrument

[![Block diagram of the reference build from sample inlet to calibrated reading, each block labelled with its build stage.](assets/figures/device-signal-chain.svg)](assets/figures/device-signal-chain.svg)

A thin film of ionic liquid on a gold electrode absorbs vapour. A potentiostat reads the film by current and by impedance. Everything else in the instrument exists to deliver an unaltered sample to that film and to turn its response into a number with an uncertainty.

## Five parts

| Part | Question it answers | Modules | Build stages |
| --- | --- | --- | --- |
| 1 · Foundations | What is being measured, and how fast can it arrive? | [01](modules/01-molecules-and-measurement.md)–[03](modules/03-transport-and-partitioning.md) | [B0](build/b0-model-and-parts.md)–[B1](build/b1-potentiostat-check.md) |
| 2 · The sensing element | What happens in the film and at the electrode? | [04](modules/04-electrode-interfaces.md)–[06](modules/06-electrochemical-methods.md) | [B2](build/b2-electrode-and-film.md)–[B3](build/b3-choose-the-potential.md) |
| 3 · The instrument | How does a sample reach the film unchanged? | [07](modules/07-sampling-and-fluidics.md)–[11](modules/11-calibration-and-uncertainty.md) | [B4](build/b4-cartridge-and-contacts.md)–[B7](build/b7-calibration.md) |
| 4 · Signals to meaning | What can an array and a model legitimately claim? | [12](modules/12-breath-sensing-and-clinical-evidence.md)–[15](modules/15-machine-learning-and-domain-shift.md) | [B8](build/b8-four-element-array.md) |
| 5 · Olfaction for robots | How does a machine find a smell, agree with people about it, and combine it with other senses? | [16](modules/16-olfaction-and-active-sampling.md)–[20](modules/20-system-design-and-evidence.md) | [B9](build/b9-two-units-on-a-mobile-base.md) |

![A walking robot follows a trail of vapour across a forest floor.](assets/scenes/robot-field-explorer.webp){: loading="lazy" decoding="async" width="1600" height="901"}

## Three ways through

| You have | Route |
| --- | --- |
| A bench, a potentiostat and about a semester | Follow the [build track](build-ladder.md), reading each module before its stage |
| A Scentience Olfactory Development Kit | Skip the sensor build. Follow the [ODK route](odk.md): record with the kit from stage B5 on, and in the labs |
| A laptop | Read the modules and do each stage's analysis on its synthetic dataset; add the [labs](labs/index.md) |
| A seminar to run | Use the [teaching guide](teaching-guide.md) and the [course plan](curriculum.md) |

## How the course treats evidence

Every design value is traced to a paper, a datasheet or a derivation on the page. Where no independent source exists, the value is marked as one to confirm by measurement. Synthetic data are labelled as synthetic. The build is not a medical device and is never tested on people.

Every stage, module and lab carries a green **With the ODK** note that says what to do with a kit at that point.

Sources checked: 4 December 2026.

---

[Back to top](#page-top) · [Site map](navigation.md)
