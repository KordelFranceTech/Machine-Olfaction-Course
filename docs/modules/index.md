---
layout: course
title: "Modules"
section: modules
kicker: "Five parts, each ending in a build stage"
meta: "Read a module, then do its stage on the bench, with a ready-made kit, or on the synthetic dataset"
description: "Each module opens with two practical paths: Path A · Scentience ODK (recommended) uses a ready-to-use instrument for the experiment; Path B · Independent reference build develops the…"
---

We will approach the same scientific questions with two different instruments. In each module **Path A · Scentience ODK (recommended)** uses a ready-to-use kit, while **Path B · Independent reference build** develops the teaching instrument over stages [B0–B9](../build-ladder.md). Begin with the [ODK setup](../odk.md) or [what you will build](../the-device.md). The [course plan](../curriculum.md) schedules one practical workload. If you have neither instrument, you can follow either path using public data, replay, and labelled synthetic datasets.

Ten modules carry a **case study** box that points to a worked application: leak localisation, emergency response, fixed networks, indoor air, food, breath, trace detection, the environment, scene understanding and scent for people. All ten are on the [applications page](../applications.md).

## ODK integration across the five parts

The ODK provides a ready-to-use instrument for practising the same measurement, uncertainty, learning and robotics methods. The reference build continues to teach electrochemistry from first principles; its design values describe that teaching instrument, not the ODK’s internal design. Keep each result labelled by its source: reference build, ODK, public recording or synthetic data.

| Course part | ODK application | Experiment stages |
| --- | --- | --- |
| Foundations | Define the measurand and inspect an exported recording | [O0](../odk-track.md#o0), [O1](../odk-track.md#o1) |
| The sensing element | Connect the public material and readout examples to observed baseline, response and recovery | [O2](../odk-track.md#o2), [O3](../odk-track.md#o3) |
| The instrument | Record environmental conditions, examine sampling effects and audit timing through a documented interface | [O1–O3](../odk-track.md#o1), [O5](../odk-track.md#o5) |
| Signals to meaning | Build features from documented channels and evaluate on whole held-out sessions | [O4](../odk-track.md#o4) |
| Olfaction for robots | Integrate measured channels with pose or images and compare a bounded robotics or OVLM task with a baseline | [O6](../odk-track.md#o6), [O7](../odk-track.md#o7) |

## Part 1 · Foundations

![Oranges, coffee beans and rosemary beside a steaming cup.](../assets/scenes/aroma-origins.webp){: .part-banner loading="lazy" decoding="async" width="1600" height="901"}

What is being measured, and how fast can it arrive?

1. [Molecules and measurement](01-molecules-and-measurement.md): quantities, concentration units, a defined measurand.
2. [Thermodynamics and redox](02-thermodynamics-and-redox.md): electrode potential, reference conventions, kinetics.
3. [Transport and partitioning](03-transport-and-partitioning.md): diffusion, convection, uptake, characteristic times.

**Build:** [B0 model and parts](../build/b0-model-and-parts.md) · [B1 potentiostat on a dummy cell](../build/b1-potentiostat-check.md). **Labs:** [01 units](../labs/01-units-and-measurement.md), [02 transport](../labs/02-transport-and-storage.md).

## Part 2 · The sensing element

![Droplets of liquid merging on a curved surface.](../assets/scenes/water-and-surfaces.webp){: .part-banner loading="lazy" decoding="async" width="1600" height="901"}

What happens in the film and at the electrode?

4. [Electrode interfaces](04-electrode-interfaces.md): charging, adsorption, electrode roles.
5. [Ionic liquids for the sensing film](05-ionic-liquids-and-materials.md): four candidate liquids, water, film thickness and response time.
6. [Electrochemical methods](06-electrochemical-methods.md): voltammetry, current transients, impedance.
{: start="4"}

**Build:** [B2 electrode and film](../build/b2-electrode-and-film.md) · [B3 choose the potential](../build/b3-choose-the-potential.md). **Lab:** [03 impedance](../labs/03-impedance-and-identifiability.md).

## Part 3 · The instrument

![A dropper above a row of laboratory glassware.](../assets/scenes/careful-measurement.webp){: .part-banner loading="lazy" decoding="async" width="1600" height="901"}

How does a sample reach the film unchanged, and how does a response become a number?

7. [Sampling and fluidics](07-sampling-and-fluidics.md): flow, residence time, pressure drop.
8. [Humidity, filtration and conditioning](08-humidity-filtration-and-conditioning.md): water balance, particles, recovery.
9. [Sample storage and the cartridge](09-sample-storage-and-modularity.md): storage losses, contacts, leakage, the removable cartridge.
10. [Electronics and embedded systems](10-electronics-and-embedded-systems.md): readout, noise, digitisation, timing.
11. [Calibration and uncertainty](11-calibration-and-uncertainty.md): reference values, detection limits, uncertainty budgets.
{: start="7"}

**Build:** [B4 cartridge and contacts](../build/b4-cartridge-and-contacts.md) · [B5 sampling path](../build/b5-sampling-path.md) · [B6 base electronics](../build/b6-base-electronics.md) · [B7 calibration](../build/b7-calibration.md). **Lab:** [04 calibration](../labs/04-calibration-and-uncertainty.md).

## Part 4 · Signals to meaning

![An open notebook with a magnifying glass, a leaf and a pencil.](../assets/scenes/evidence-workbench.webp){: .part-banner loading="lazy" decoding="async" width="1600" height="901"}

What can an array and a model legitimately claim?

12. [Breath sensing and clinical evidence](12-breath-sensing-and-clinical-evidence.md): confounders and what a study must show.
13. [Arrays and selectivity](13-arrays-and-selectivity.md): diversity, redundancy, identifiable mixtures.
14. [Signal processing and features](14-signal-processing-and-features.md): baselines, filtering, delay.
15. [Machine learning and domain shift](15-machine-learning-and-domain-shift.md): grouped evaluation, drift, unknown inputs.
{: start="12"}

**Build:** [B8 four-element array](../build/b8-four-element-array.md). **Labs:** [05 arrays](../labs/05-array-design.md), [06 drift](../labs/06-drift-and-validation.md).

## Part 5 · Olfaction for robots

![A moth with feathered antennae on a leaf.](../assets/scenes/natural-sensing.webp){: .part-banner loading="lazy" decoding="async" width="1600" height="901"}

How does a machine find a smell, agree with people about it, and combine it with its other senses?

16. [Plumes and fast sensing](16-olfaction-and-active-sampling.md): what a plume delivers in time, and how fast a sensor must be to read it.
17. [Navigation by scent](17-navigation-by-scent.md) covers search strategies, gas distribution mapping and platforms. Explore the [scent navigation atlas](17-navigation-by-scent.md#scent-navigation-atlas).
18. [Human–machine alignment in scent](18-human-machine-alignment.md): does a machine's description of a smell agree with what people perceive?
19. [Multimodal fusion](19-multimodal-fusion.md): combining smell with wind, vision and position.
20. [System design and evidence](20-system-design-and-evidence.md): requirements, budgets, verification, and how to weigh published claims.
21. [Continual learning](21-continual-learning.md) · *Coming soon*: keeping a deployed model accurate as sensors age and environments change, without forgetting what it already knows.
{: start="16"}

**Build:** [B9 two units on a mobile base](../build/b9-two-units-on-a-mobile-base.md). **Labs:** [07 timing](../labs/07-plume-and-timing.md), [09 search](../labs/09-search-strategies.md), [10 alignment](../labs/10-aligning-with-human-ratings.md), [11 fusion](../labs/11-fusing-vision-gas-and-wind.md), [08 capstone](../labs/08-capstone-studio.md).

## Study tools

The [glossary](../glossary.md) defines terms across disciplines. The [mathematics reference](../math-reference.md) lists equations with their assumptions and units. The [site map](../navigation.md) finds a page by subject.
