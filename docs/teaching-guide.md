---
layout: course
title: "Teaching guide"
kicker: "For instructors · Running the build, marking it, and doing without a lab"
meta: "Two practical paths · shared outcomes · hardware or dataset access"
description: "Teach Foundations of Machine Olfaction: staff and stock the build for a class, mark against evidence, anticipate failures, and run it with kits or no hardware."
---

**After this page you can** staff and stock the build for a class, mark it against evidence, anticipate where each part goes wrong, and run the course with kits or with no hardware at all.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Choose the practical path

Teach the same twenty modules and eleven labs to both groups. **Path A · Scentience ODK is recommended** for an AI or robotics cohort: students can spend their practical time on measurement, inference and integration. **Path B · Independent reference build** serves students who also want to fabricate and characterise electrochemical hardware. Path B never asks students to build a Scentience device.

Agree the practical checkpoints before teaching begins. Dataset, replay and simulation work is an access mode for either path, not a third curriculum. Assess the [shared learning outcomes](curriculum.md#what-you-will-be-able-to-do) using each group's actual evidence. Keep the calculations in common; do not assign two complete hardware workloads.

## The build in a teaching lab

**Path B · Independent reference build.**

**Groups of three.** One potentiostat serves one group. One student handles the cell, one keeps the build log, one runs the analysis. Rotate at every stage.

**Before the first session**

- Everyone reads [Scope and safe use](responsible-innovation.md) and the safety data sheets for both ionic liquids.
- Order chips and liquids first; stage B2 cannot start without them. Count from the stage pages: four interdigitated chips for the B2 thickness series, one three-electrode chip for B3, four films for the B8 array, two units for B9. Add spares.
- A film takes 1 µL, which is 1.5 mg. A one-gram bottle of each liquid serves a whole class. Store both dry.
- Shared by the class: nitrogen and dry air, a balance reading 0.01 mg, humidity jars, and for B9 a clear lane of about 5 m by 3 m with a fan.

**What each stage costs.** Allow three hours a session. The stage pages give the detail.

| Stage | Sessions | Prepare |
| --- | --- | --- |
| [B0](build/b0-model-and-parts.md) | One afternoon at a desk | Nothing |
| [B1](build/b1-potentiostat-check.md) | 1 | Dummy cells of known resistors and a capacitor |
| [B2](build/b2-electrode-and-film.md) | 1, plus an overnight check | Potassium chloride standard, dry store, humidity jar |
| [B3](build/b3-choose-the-potential.md) | 1 | Gas blending with two flow meters; a bubbler |
| [B4](build/b4-cartridge-and-contacts.md) | 1 | Printed carriers, gaskets, spring pins |
| [B5](build/b5-sampling-path.md) | 2 | Filters, dryers, solvent headspace, simulated breath |
| [B6](build/b6-base-electronics.md) | 2, plus an eight-hour run | Microcontroller boards, batteries, a computer to log against |
| [B7](build/b7-calibration.md) | 2, on different days | Fresh standards each day |
| [B8](build/b8-four-element-array.md) | 6, on six days | A place to store cartridges dry between days |
| [B9](build/b9-two-units-on-a-mobile-base.md) | 2 or 3 | Robot, wind sensor, lane, dish with a lid |

Do not let a group start a stage until the one before it passes. A fault left at B2 becomes a mystery at B8.

[![Left: a group of three with rotating roles around one potentiostat, the chips and films to order first, and the equipment a class shares. Right: the number of three-hour sessions each build stage needs, from none for B0 to six for B8.](assets/figures/teaching-build-lab.svg)](assets/figures/teaching-build-lab.svg)

*Staffing, stock and time for Path B at a glance. Stage B8 alone takes six of the eighteen or nineteen sessions.*

## The ODK in a teaching lab

**Path A · Scentience ODK, recommended.**

**Groups of two or three.** One student records, one maintains the session notes and one reviews the analysis. Rotate roles. Start with the mobile app; a cloud API key is not a prerequisite for local recording or the app's edge model.

Before the first session, check that each group can power its ODK, install the app, connect and export a short recording. Confirm the fields and units on the installed version rather than handing out a fixed schema. Prepare a local folder for each group's unmodified exports and a shared metadata template from the [ODK data guide](odk-data.md). Record only the environment and objects the class has permission to record.

| ODK stage | Teaching activity | Evidence to collect |
| --- | --- | --- |
| [O0](odk-track.md#o0) | First app recording | A short local recording, device identity and app/firmware versions when available |
| [O1](odk-track.md#o1) | Export and timing audit | Field map, units, timestamps, missingness and observed sample interval |
| [O2](odk-track.md#o2) | Baseline and environmental context | Repeated baseline windows, temperature and humidity alongside selected outputs |
| [O3](odk-track.md#o3) | Repeated response and recovery | Trial notes, within- and between-session variation; chemical standards only in a supervised extension |
| [O4](odk-track.md#o4) | Hold out whole sessions | Fixed split, training-only processing and a simple baseline |
| [O5](odk-track.md#o5) | Optional SDK integration | Package version, local recording and a tested disconnect or missing-data path |
| [O6](odk-track.md#o6) | Robot simulation or physical integration | Clock and delay budget, repeated trial outcomes, simulation clearly labelled |
| [O7](odk-track.md#o7) | OVLM comparison and capstone | Inputs and outputs, baseline, held-out evaluation, dossier and failure cases |

Use these integrations where they serve the [course plan](curriculum.md). Select the relevant activities for each group; do not require all ODK activities in addition to the complete bench route. Begin the dossier before collecting the validation sessions. A cohort can complete its practical work using ordinary ambient recordings and computation; none of the eleven compound labels is a request to generate that gas. Any deliberately introduced vapour belongs to a supervised, approved protocol. A group without reference standards reports response and repeatability, not an independently established concentration calibration or detection limit.

For model work, keep the app's edge OVLM and an optional keyed cloud request distinct in the session record. The normal recording workflow stores data locally; a cloud request transmits its selected inputs. Students can complete the model comparison with the edge model, or document why a model interface was unavailable and evaluate the supplied simulation instead.

[![Three bands for Path A: four checks before the first session, three rotating roles in a session, and the eight ODK checkpoints O0 to O7 with the teaching activity at each.](assets/figures/teaching-odk-session.svg)](assets/figures/teaching-odk-session.svg)

*Path A in a teaching lab: prepare once, keep the same three roles in every session, and collect evidence one checkpoint at a time.*

## Mixing routes

The Scentience Olfactory Development Kit adds a ready-made instrument for applying the same lessons ([ODK route](odk.md)). Every build stage also ships a synthetic dataset.

- **One bench.** One group builds B1 to B4 and demonstrates each acceptance test. The others work those stages on synthetic data.
- **Shared kits.** Groups book independent sessions for the ODK integrations, retaining device identity and measured timing. A second kit permits a device-transfer or two-unit timing study when available; timestamp fields alone do not synchronise devices.
- **Marking.** Use the same standard of evidence with route-specific tests. Select the bench or ODK evidence for the practical component before work starts; do not add a second full workload. Label each result bench, ODK or synthetic.

The [course plan](curriculum.md#mixing-routes) lists the combinations.

## From a demonstration to a benchmark

Have each group write a [benchmark card](benchmark-card.md) before its validation recordings. It names the task, independent reference, trial or session unit, train/validation/test split, baseline, score and failure policy. Collect the evidence as the course progresses: units in Part 1, assumptions in Part 2, timing and uncertainty in Part 3, held-out comparisons in Part 4, and robot or multimodal evaluation in Part 5.

In the capstone, swap cards between groups. Ask the second group to reproduce one result from the archived data and instructions, then identify the strongest remaining confounder. Keep simulated and physical results separate and cite the academic methods and data actually used; see [citation and provenance](references/citing-the-course.md).

## Assessing

| Evidence | Weight | Marked on |
| --- | --- | --- |
| Acceptance tests, from the build log or agreed ODK integrations | 30 % | The selected stage's checks or [ODK rubric](assessments/index.md#odk-evidence); failures diagnosed, not hidden |
| Labs 01 to 07 and 09 to 11 | 25 % | The items each lab asks to be handed in |
| [Problem set](assessments/problem-set.md) | 20 % | Method, units and the stated assumption |
| [Design dossier](design-studio.md) and its defence in Lab 08 | 25 % | The [dossier rubric](assessments/index.md#dossier) |

- **A failed test, diagnosed, earns the marks.** Ask for the symptom, the cause from the stage's "When it fails" table, and the repeat. A pass with no log earns none.
- **Fix limits first.** The dossier's requirements are dated before any data are taken ([Module 20](modules/20-system-design-and-evidence.md)).
- **Ask for one hand calculation** beside each coded result.
- **Synthetic is not measured.** A report that presents synthetic data as a measurement is returned.

[![Top: a benchmark card written before the validation recordings, the evidence a group collects in each of the five parts, and the capstone in which cards are swapped and one result is reproduced. Bottom: the split of marks: 30 % acceptance tests, 25 % labs, 20 % problem set, 25 % design dossier and defence.](assets/figures/teaching-evidence-and-marks.svg)](assets/figures/teaching-evidence-and-marks.svg)

*Evidence accumulates part by part and is tested when another group reproduces a result. No single component carries more than 30 % of the marks.*

## Sticking points by part

| Part | Students tend to | Show them |
| --- | --- | --- |
| 1 | Treat ppm as a concentration | The film counts moles per volume, $$c = xP/RT$$ ([Module 01](modules/01-molecules-and-measurement.md)) |
| 1 | Take $$L^2/D$$ as the response time | The coefficient is 0.30 or 1.03, set by the readout ([Module 03](modules/03-transport-and-partitioning.md)) |
| 2 | Look up an operating potential | A potential is against a reference, and a quasi-reference moves ([stage B3](build/b3-choose-the-potential.md)) |
| 2 | Read the film resistance off the curve at 100 kHz | 18.7 Ω on the curve, 11.1 Ω from the fit ([Module 06](modules/06-electrochemical-methods.md)) |
| 3 | Take a detection limit from a t-test | It comes from blanks, and must hold on day two ([Module 11](modules/11-calibration-and-uncertainty.md)) |
| 4 | Split rows at random | Hold out whole days ([Module 15](modules/15-machine-learning-and-domain-shift.md)) |
| 5 | Climb the gradient | In a plume the instantaneous gradient points across a filament ([Module 17](modules/17-navigation-by-scent.md)) |
| 5 | Report an alignment score alone | It needs its ceiling and a baseline ([Module 18](modules/18-human-machine-alignment.md)) |
| 5 | Count one whiff as several readings | One update per bout ([Module 19](modules/19-multimodal-fusion.md)) |

## Without a lab

Use the [ten-week plan](curriculum.md#ten-weeks-on-data), retaining the chosen path and labelling each result as replay, public data or simulation.

- **Each stage** is done from its "Without a bench" section. Several synthetic files hold a case that fails its acceptance test; finding it is the exercise.
- **Each lab** is a notebook that runs offline. The [labs index](labs/index.md) explains how.
- **In class,** work one stage analysis live each week, then give the time to Part 5: search, alignment and fusion need no hardware.
- **Say what was not done.** A data-only cohort has passed the analysis of each stage, not the stage. Nothing on this route supports a claim about a real sensor, and the dossier says so.

> **Safety**
>
> Gloves and eye protection for ionic liquids, over a tray. Compressed nitrogen only in a ventilated room. Never heat a tetrafluoroborate film. Ethanol and acetone are flammable. No stage, lab or kit recording is done on a person; breath work uses simulated breath.
{: .safety-box}
