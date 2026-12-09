---
layout: course
title: "Labs"
section: labs
kicker: "Eleven questions, each answered in a notebook"
meta: "Every lab runs offline on labelled synthetic data; a bench log or a kit recording can take its place"
description: "Eleven computational labs in machine olfaction. Each asks one question about a sensing system and answers it with a notebook you can run again."
---

A lab asks one question about the device and answers it with a calculation you can run again. Each has a short page that sets the tasks and a notebook with a working baseline. The data are synthetic and say so. Each notebook generates its own from fixed seeds or reads a stage's synthetic dataset, so the numbers on the page are the numbers you get.

## The labs

| Lab | Goes with stage | Needs modules | Notebook |
| --- | --- | --- | --- |
| [01 · Units and measurement](01-units-and-measurement.md) | [B0](../build/b0-model-and-parts.md) | 01 to 03 | [lab01](../assets/notebooks/lab01-units-and-measurement.ipynb) {% include colab-badge.html notebook="lab01-units-and-measurement.ipynb" %} |
| [02 · Transport and storage](02-transport-and-storage.md) | [B0](../build/b0-model-and-parts.md), [B5](../build/b5-sampling-path.md) | 03, 07, 09 | [lab02](../assets/notebooks/lab02-transport-and-storage.ipynb) {% include colab-badge.html notebook="lab02-transport-and-storage.ipynb" %} |
| [03 · Impedance and identifiability](03-impedance-and-identifiability.md) | [B2](../build/b2-electrode-and-film.md) | 04 to 06 | [lab03](../assets/notebooks/lab03-impedance-and-identifiability.ipynb) {% include colab-badge.html notebook="lab03-impedance-and-identifiability.ipynb" %} |
| [04 · Calibration and uncertainty](04-calibration-and-uncertainty.md) | [B7](../build/b7-calibration.md) | 11 | [lab04](../assets/notebooks/lab04-calibration-and-uncertainty.ipynb) {% include colab-badge.html notebook="lab04-calibration-and-uncertainty.ipynb" %} |
| [05 · Array design](05-array-design.md) | [B8](../build/b8-four-element-array.md) | 13, 14 | [lab05](../assets/notebooks/lab05-array-design.ipynb) {% include colab-badge.html notebook="lab05-array-design.ipynb" %} |
| [06 · Drift and validation](06-drift-and-validation.md) | [B8](../build/b8-four-element-array.md) | 13, 15 | [lab06](../assets/notebooks/lab06-drift-and-validation.ipynb) {% include colab-badge.html notebook="lab06-drift-and-validation.ipynb" %} |
| [07 · Plume and timing](07-plume-and-timing.md) | [B9](../build/b9-two-units-on-a-mobile-base.md) | 14, 16 | [lab07](../assets/notebooks/lab07-plume-and-timing.ipynb) {% include colab-badge.html notebook="lab07-plume-and-timing.ipynb" %} |
| [08 · Capstone studio](08-capstone-studio.md) | All ten | 20 | [lab08](../assets/notebooks/lab08-capstone-studio.ipynb) {% include colab-badge.html notebook="lab08-capstone-studio.ipynb" %} |
| [09 · Search strategies](09-search-strategies.md) | [B9](../build/b9-two-units-on-a-mobile-base.md) | 16, 17 | [lab09](../assets/notebooks/lab09-search-strategies.ipynb) {% include colab-badge.html notebook="lab09-search-strategies.ipynb" %} |
| [10 · Aligning with human ratings](10-aligning-with-human-ratings.md) | [B8](../build/b8-four-element-array.md) | 13, 18 | [lab10](../assets/notebooks/lab10-aligning-with-human-ratings.ipynb) {% include colab-badge.html notebook="lab10-aligning-with-human-ratings.ipynb" %} |
| [11 · Fusing vision, gas and wind](11-fusing-vision-gas-and-wind.md) | [B9](../build/b9-two-units-on-a-mobile-base.md) | 17, 19 | [lab11](../assets/notebooks/lab11-fusing-vision-gas-and-wind.ipynb) {% include colab-badge.html notebook="lab11-fusing-vision-gas-and-wind.ipynb" %} |

Do a lab when you reach its stage on the [build track](../build-ladder.md). Lab 08 comes last: it defends the whole [design dossier](../design-studio.md).

[![A grid of the eleven labs against the twenty modules, the ten build stages B0 to B9 and the eight ODK checkpoints O0 to O7, with a filled cell where a lab needs a module, goes with a stage or applies at a checkpoint.](../assets/figures/labs-map.svg)](../assets/figures/labs-map.svg)

*The modules and checkpoints each lab draws on.*

## ODK integration

The [ODK start](../odk.md), [integration track](../odk-track.md) and [data guide](../odk-data.md) add a ready-made instrument to the same scientific questions. Each lab includes an ODK application and a hand-in. Choose the applications relevant to your route with your instructor; they are not an additional requirement to complete every bench activity as well.

| Existing lab | ODK integration |
| --- | --- |
| 01 · Units and measurement | [O1](../odk-track.md#o1): export fields, units and timing |
| 02 · Transport and storage | [O3](../odk-track.md#o3): response and recovery, with causes kept distinct |
| 03 · Impedance and identifiability | Keep the synthetic exercise; apply its limits-of-inference lesson to [O2](../odk-track.md#o2) |
| 04 · Calibration and uncertainty | [O2–O3](../odk-track.md#o2): baseline and repeatability; concentration calibration needs independent standards |
| 05–06 · Arrays, drift and validation | [O4](../odk-track.md#o4): channel information and held-out sessions |
| 07 and 09 · Timing and search | [O6](../odk-track.md#o6): measured clocks and delays, simulation or robot trials |
| 08 · Capstone | [O7](../odk-track.md#o7): an ODK application in the same dossier |
| 10–11 · Alignment and fusion | [O6–O7](../odk-track.md#o6): representations, multimodal comparison and OVLM evaluation |

Keep the synthetic notebook baseline and the ODK analysis distinguishable. Map exported fields explicitly and retain their units; an ODK compound output is not a film current or conductance. Some applications need a separate analysis rather than substituting columns into a notebook. The impedance and internal-material exercises remain synthetic unless a suitable independent bench experiment supports them.

## Two practical paths, with dataset access

| Path | Practical evidence |
| --- | --- |
| **A · Scentience ODK (recommended)** | A ready-made kit's recordings, with the lab's ODK application and [O0–O7](../odk-track.md) checkpoints |
| **B · Independent reference build** | Your own log from the B stage. The build box connects the instrument to the same scientific question |

The shipped synthetic notebooks, public data and replay provide an access mode for either path. Keep their provenance explicit. Path B constructs a separate teaching instrument, not a Scentience device.

All eleven baseline notebooks run without hardware, a test vapour or a person. Their ODK applications state which additional measurements would be needed; a kit does not expose every quantity in the reference-build model.

## Run a notebook

You need Python 3 with numpy, scipy, pandas and matplotlib, and a copy of the repository. Several notebooks read the stage datasets in `docs/assets/data/build/`, so leave each notebook in its folder.

1. Open the notebook from `docs/assets/notebooks/` in Jupyter and run every cell from the top. Each finishes in under a minute.
2. Read the output of the baseline before you change anything. It already works.
3. Find the lines marked `# TASK`. Each is one task from the lab's page.

Each baseline ends in a plot of its own.

[![Eleven thumbnail sketches, one for each lab, from bars of four rates in Lab 01 to a belief on a grid in Lab 11.](../assets/figures/labs-plot-gallery.svg)](../assets/figures/labs-plot-gallery.svg)

*The main plot of each lab, sketched.*

No Jupyter? The same code is a plain script in `tools/labs/`. From the top folder of the repository:

```bash
python3 tools/labs/lab09_search_strategies.py
```

Each plot opens in a window; close it to go on. If you edit a script, `python3 tools/labs/make_notebooks.py lab09_search_strategies` rebuilds its notebook.

## What to hand in

Each task ends with a *Hand in* line. For each lab, give:

- **The items asked for.** A number with its unit and uncertainty, a table or a plot. Label each one as synthetic, bench or kit data.
- **The notebook as you ran it.** Keep the seeds, so that a marker gets your numbers. If a task changes a seed, say which.
- **One decision for each task.** Say what the result changes in the build or your ODK application, in a sentence.
- **One check by hand.** Work one number without the code and show that the two agree.
- **For a comparison:** use the [benchmark card](../benchmark-card.md) to record the independent trial unit, split, reference, baseline, metric and failure policy. Retain [citations and provenance](../references/citing-the-course.md) for methods, data and software.

Each page ends with **What good work shows**, folded shut. Open it after you have your own answer. If your numbers differ, find out why before you copy the page's. Marking follows the [assessment rubrics](../assessments/index.md).
