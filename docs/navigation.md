---
layout: course
title: "Site map"
kicker: "Every page, by subject"
meta: "Use your browser's Find command, or the search page"
description: "For a guided sequence, start with Path A, the Scentience ODK, or with what you will build on Path B. To search every page by keyword, use search."
---

For a guided sequence, start with [Path A, the Scentience ODK](odk.md), or with [what you will build](the-device.md) on Path B. To search every page by keyword, use [search](search.md).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

[![A diagram of the site in four tiers: the start pages; Path A, the Scentience ODK, and Path B, the independent reference build; the twenty modules in five parts and the eleven labs that both paths share; and the projects, assessments and library.](assets/figures/site-map.svg)](assets/figures/site-map.svg)

*The whole site on one page.*

## Start

- [Course home](index.md)
- [Applications](applications.md): case studies that map an engineering problem to modules, labs and both paths
- [Milestones](milestones.md): track progress and share each part you finish
- [About the course](about.md): author, audience, citation and licence
- [What you will build](the-device.md): the reference build, its design values and parts
- [Prerequisite check](getting-started.md)
- [Course plan](curriculum.md): two practical paths with a data-only access mode
- [Teaching guide](teaching-guide.md)
- [Glossary](glossary.md) · [Mathematics reference](math-reference.md)
- [Olfactory Navigation Field Guide](olfactory-navigation-field-guide.md): a reference to scent navigation algorithms, each with an animation, its cost and what it does in a blank

## Practical paths

**Path A · Scentience ODK (recommended):** [start with the kit](odk.md), its app, API map and first models, with the same scientific progression.

- [ODK experiment track](odk-track.md): O0–O7, from the first recording to robotics and OVLM evaluation
- [Your first ODK dataset](odk-data.md): local notebook, field mapping and a synthetic practice export
- [ODK: Getting Started](odk-getting-started.md): a quick start apart from the course, with the API guide and ten applications to try

**Path B · Independent reference build:** [ten stages](build-ladder.md), each with an acceptance test and a synthetic dataset.

- [B0 · Model and parts](build/b0-model-and-parts.md): response model, sensitivity, parts list
- [B1 · Potentiostat on a dummy cell](build/b1-potentiostat-check.md): known resistor and capacitor, noise floor
- [B2 · Electrode and film](build/b2-electrode-and-film.md): cell constant, deposition, impedance fit, thickness series
- [B3 · Choose the potential](build/b3-choose-the-potential.md): blanks, oxygen wave, operating potential, calibration
- [B4 · Cartridge and contacts](build/b4-cartridge-and-contacts.md): spring contacts, leakage, film retention
- [B5 · Sampling path](build/b5-sampling-path.md): filter, dryer, bypass, recovery
- [B6 · Base electronics](build/b6-base-electronics.md): embedded readout, logging, fault flags
- [B7 · Calibration](build/b7-calibration.md): blanks, detection limit, second-day check
- [B8 · Four-element array](build/b8-four-element-array.md): redundancy, diversity, evaluation by day
- [B9 · Two units on a mobile base](build/b9-two-units-on-a-mobile-base.md): arrival times, lag matching, search

## Modules

[Module index](modules/index.md)

**Part 1 · Foundations**

- [01 · Molecules and measurement](modules/01-molecules-and-measurement.md): units, ppm, measurand, sensor technologies
- [02 · Thermodynamics and redox](modules/02-thermodynamics-and-redox.md): electrode potential, Nernst, reference, kinetics
- [03 · Transport and partitioning](modules/03-transport-and-partitioning.md): diffusion, Henry's law, response time

**Part 2 · The sensing element**

- [04 · Electrode interfaces](modules/04-electrode-interfaces.md): double layer, ion layering, electrode layouts, cell constant
- [05 · Ionic liquids for the sensing film](modules/05-ionic-liquids-and-materials.md): candidate liquids, water, film thickness
- [06 · Electrochemical methods](modules/06-electrochemical-methods.md): voltammetry, chronoamperometry, impedance

**Part 3 · The instrument**

- [07 · Sampling and fluidics](modules/07-sampling-and-fluidics.md): flow, Reynolds number, residence time, pressure drop
- [08 · Humidity, filtration and conditioning](modules/08-humidity-filtration-and-conditioning.md): dew point, filters, dryers, simulated breath
- [09 · Sample storage and the cartridge](modules/09-sample-storage-and-modularity.md): storage losses, contacts, leakage
- [10 · Electronics and embedded systems](modules/10-electronics-and-embedded-systems.md): potentiostat, noise, digitisation, timing
- [11 · Calibration and uncertainty](modules/11-calibration-and-uncertainty.md): blanks, detection limit, uncertainty budget

**Part 4 · Signals to meaning**

- [12 · Breath sensing and clinical evidence](modules/12-breath-sensing-and-clinical-evidence.md): confounders, predictive value, study design
- [13 · Arrays and selectivity](modules/13-arrays-and-selectivity.md): response matrix, rank, redundancy, shared error
- [14 · Signal processing and features](modules/14-signal-processing-and-features.md): baseline, filtering, delay, deconvolution
- [15 · Machine learning and domain shift](modules/15-machine-learning-and-domain-shift.md): grouped evaluation, drift, abstention

> **Did you know?**
>
> [![Two paths toward an odour source: with both nostrils open the path reaches it; with the left nostril blocked the path veers to the right and misses.](assets/figures/fact-mole-nostrils.svg){: .fact-art}](assets/figures/fact-mole-nostrils.svg)
>
> A blind mole combines sniff-by-sniff sampling with a comparison between its two nostrils to find an odour source; block one nostril and it errs toward the open side, most strongly within 4–5 cm of the source. Module 17 and stage B9 set a robot the same task, comparing two sensing units in place of two nostrils.
>
> Source: [Catania 2013](https://doi.org/10.1038/ncomms2444), *Nature Communications*.
> {: .fact-source}
{: .fact-box}

**Part 5 · Olfaction for robots**

- [16 · Plumes and fast sensing](modules/16-olfaction-and-active-sampling.md): intermittency, whiffs, sensor bandwidth, neuromorphic sensing
- [17 · Navigation by scent](modules/17-navigation-by-scent.md): surge–cast, infotaxis, gas distribution mapping, drones
  - [Scent navigation atlas](modules/17-navigation-by-scent.md#scent-navigation-atlas) · six animated examples and a Lab 09 experiment
- [18 · Human–machine alignment in scent](modules/18-human-machine-alignment.md): odour perception, descriptors, representational similarity
- [19 · Multimodal fusion](modules/19-multimodal-fusion.md): gas with wind, vision and semantics; Bayesian fusion
- [20 · System design and evidence](modules/20-system-design-and-evidence.md): requirements, budgets, verification, evidence ladder

## Labs

[Lab index](labs/index.md)

- [Lab 01 · Units and measurement](labs/01-units-and-measurement.md)
- [Lab 02 · Transport and storage](labs/02-transport-and-storage.md)
- [Lab 03 · Impedance and identifiability](labs/03-impedance-and-identifiability.md)
- [Lab 04 · Calibration and uncertainty](labs/04-calibration-and-uncertainty.md)
- [Lab 05 · Array design](labs/05-array-design.md)
- [Lab 06 · Drift and validation](labs/06-drift-and-validation.md)
- [Lab 07 · Plume and timing](labs/07-plume-and-timing.md)
- [Lab 08 · Capstone studio](labs/08-capstone-studio.md)
- [Lab 09 · Search strategies](labs/09-search-strategies.md)
- [Lab 10 · Aligning with human ratings](labs/10-aligning-with-human-ratings.md)
- [Lab 11 · Fusing vision, gas and wind](labs/11-fusing-vision-gas-and-wind.md)

## Projects

[Project hub](projects/index.md)

- [Design variants](derivative-projects.md): ways to change the reference build
- [Benchmark card](benchmark-card.md): task, reference, splits, uncertainty and reproducibility
- [Design dossier](design-studio.md): a one-page template for your own project
- [Integrated example](integrated-example.md): from a gas concentration to a reported number
- [Scope and safe use](responsible-innovation.md): chemical handling and what the build is not

## Assessments

- [Assessments](assessments/index.md) · [Problem set](assessments/problem-set.md) · [Solutions](assessments/solutions.md)

## Library

- [Library](references/index.md): reading routes by part and theme
- [Chemistry, electrochemistry and ionic liquids](references/fundamentals.md)
- [Instrument, calibration and evidence](references/systems-and-validation.md)
- [Machine olfaction and robotics](references/olfaction-and-data.md)
- [Datasets and reproducibility](references/data-and-reproducibility.md)

- [Citation and provenance](references/citing-the-course.md): credit the course revision, methods and datasets
