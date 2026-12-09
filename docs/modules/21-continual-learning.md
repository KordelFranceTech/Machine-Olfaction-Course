---
layout: course
title: "Continual learning"
section: modules
kicker: "Module 21 · Part 5: olfaction for robots · Coming soon"
meta: "Coming soon · will build on Modules 15 and 20"
description: "Coming soon: how a deployed olfactory model can keep learning as sensors age and environments change, without forgetting what it already knows."
---

**Coming soon.** This module is in preparation and will be added in a later release of the course.
{: .soon-box}

A chemical sensor never stops changing. Films age, baselines drift, new rooms bring new backgrounds, and a robot meets smells its model was never shown. Retraining from scratch each time is slow and needs every old recording. Updating on new data alone tends to overwrite what the model already knew, a failure known as catastrophic forgetting ([Kirkpatrick et al. 2017](https://doi.org/10.1073/pnas.1611835114)). This module will treat learning on a deployed instrument as an ongoing process with its own evidence rules.

## What it will cover

- Drift and new environments as a stream of changing input distributions, following on from [Module 15](15-machine-learning-and-domain-shift.md).
- Catastrophic forgetting, and the main families of remedy: replay of stored examples, regularisation that protects important weights, and models that grow ([Parisi et al. 2019](https://doi.org/10.1016/j.neunet.2019.01.012)).
- Recalibration with a few transfer samples, compared with updating the classifier itself.
- Adding a new odour class without losing the old ones.
- Evaluation over time: backward and forward transfer, and why a benchmark must keep its time order ([Vergara et al. 2012](https://doi.org/10.1016/j.snb.2012.01.074); [Dennler et al. 2022](https://doi.org/10.1016/j.snb.2022.131668)).
- What a model may update on the robot, what must wait for review, and how to keep a record of every change, following [Module 20](20-system-design-and-evidence.md).

## Until then

Read the sections on drift and calibration transfer in [Module 15](15-machine-learning-and-domain-shift.md), and work through [Lab 06](../labs/06-drift-and-validation.md), which splits recordings by day.
