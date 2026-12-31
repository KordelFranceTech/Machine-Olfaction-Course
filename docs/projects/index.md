---
layout: course
title: "Projects"
section: projects
kicker: "After the modules and the build"
meta: "Build the reference instrument, change one thing, document it, defend it"
description: "A project starts from a working instrument on either path, changes one thing, and ends with evidence that the change did what you claimed. Seven pages take you through it."
---

Begin with a working instrument, either an [ODK](../odk.md) you have characterised on Path A or the [reference build](../the-device.md) on Path B. If you change one aspect of it, how will you know whether the change had the effect you anticipated? The following seven pages take you through that experiment.

| Step | Page | You leave with |
| --- | --- | --- |
| 0 | [Applications](../applications.md) | A problem worth solving: ten case studies, each with a requirement and a first experiment |
| 1 | [Scope and safe use](../responsible-innovation.md) | The limits every project keeps: benign vapours, no tests on people, safe handling |
| 2 | [Build track](../build-ladder.md) or [ODK route](../odk.md) | A working instrument, a ready-made kit you have characterised, or the synthetic datasets, with the acceptance tests passed |
| 3 | [Integrated example](../integrated-example.md) | One reading carried from gas concentration to a reported number with uncertainty |
| 4 | [Design variants](../derivative-projects.md) | One change to make, why it might help, and its first test |
| 5 | [Design dossier](../design-studio.md) | Question, requirements, design values with sources, tests, evidence and open risks on one page |
| 6 | [Capstone lab](../labs/08-capstone-studio.md) | A defence of the dossier in front of reviewers |

[![Left, four steps: a working instrument, change one thing, run the same test on both, report the difference with its spread. Right, six repeated response times for a baseline near 8 seconds and for a changed design near 5.7 seconds, each with its mean and standard deviation.](../assets/figures/projects-one-change.svg)](../assets/figures/projects-one-change.svg)

*Synthetic data. A project is one controlled comparison: the same test, repeated on the baseline and on the changed design, with the difference reported beside its spread.*

An ODK can supply recordings for the sampling, validation and robotics lessons through the [ODK integrations](../odk-track.md); its measurements have their own units and acceptance checks. Every stage of the build track also ships a synthetic dataset, and a variant can be studied on a model first. Say so in the dossier: a simulated result sits on the first rung of the [evidence ladder](../modules/20-system-design-and-evidence.md).

## ODK application projects

| Project | First test | Evidence that matters |
| --- | --- | --- |
| Local recording and review | Export one app session, then reproduce its plot using the [data guide](../odk-data.md) | Fields and units preserved, gaps visible, raw export retained |
| Environmental context | Compare repeated baseline periods with temperature and humidity | Session-level variation and unresolved confounding |
| Condition classification | Train on some sessions and hold out another whole day | Improvement over a simple baseline, with mistakes and uncertainty retained |
| SDK integration | Record through one documented interface and test a disconnect | Package version, recoverable log, explicit missing or stale data |
| Robot mapping or search | Start in simulation, then evaluate a slow physical trial if available | Clock alignment, response delay, pose source and repeated outcomes |
| OVLM comparison | Compare a simple rule, the app's edge model and optionally a keyed cloud model on the same held-out cases | Inputs and prompts, model mode, latency, errors and limits of the claim |

These projects apply the same principles through a ready-made instrument. Select the relevant [ODK integrations](../odk-track.md) and use the same [design dossier](../design-studio.md) and [capstone](../labs/08-capstone-studio.md). None of these projects requires fabricating a sensor, access to Scentience's internal calibration, or generating the gases named in the ODK's output list.
