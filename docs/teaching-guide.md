---
layout: course
title: "Teaching guide"
kicker: "For instructors · Running the build, marking it, and doing without a lab"
meta: "Read with the course plan, which holds the two schedules"
---

**After this page you can** staff and stock the build for a class, mark it against evidence, anticipate where each part goes wrong, and run the course with kits or with no hardware at all.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## The build in a teaching lab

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

## Mixing routes

A ready-made kit, the Scentience Olfactory Development Kit, can stand in for the sensor from stage B5 on ([ODK route](odk.md)), and every stage ships a synthetic dataset.

- **One bench.** One group builds B1 to B4 and demonstrates each acceptance test. The others work those stages on synthetic data.
- **Two shared kits.** Groups book them for B5 to B8, then use them as a pair for B9 and the Part 5 labs. Each group first measures the kit's own response time and detection limit: the course's worked numbers belong to the reference build.
- **Marking.** The same tests apply on every route. Each result is labelled bench, kit or synthetic.

The [course plan](curriculum.md#mixing-routes) lists the combinations.

## Assessing

| Evidence | Weight | Marked on |
| --- | --- | --- |
| Acceptance tests, from the build log | 30 % | Each check against the stage's pass value; failures diagnosed, not hidden |
| Labs 01 to 07 and 09 to 11 | 25 % | The items each lab asks to be handed in |
| [Problem set](assessments/problem-set.md) | 20 % | Method, units and the stated assumption |
| [Design dossier](design-studio.md) and its defence in Lab 08 | 25 % | The [dossier rubric](assessments/index.md#dossier) |

- **A failed test, diagnosed, earns the marks.** Ask for the symptom, the cause from the stage's "When it fails" table, and the repeat. A pass with no log earns none.
- **Fix limits first.** The dossier's requirements are dated before any data are taken ([Module 20](modules/20-system-design-and-evidence.md)).
- **Ask for one hand calculation** beside each coded result.
- **Synthetic is not measured.** A report that presents synthetic data as a measurement is returned.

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

Use the [ten-week plan](curriculum.md#ten-weeks-on-data).

- **Each stage** is done from its "Without a bench" section. Several synthetic files hold a case that fails its acceptance test; finding it is the exercise.
- **Each lab** is a notebook that runs offline. The [labs index](labs/index.md) explains how.
- **In class,** work one stage analysis live each week, then give the time to Part 5: search, alignment and fusion need no hardware.
- **Say what was not done.** A data-only cohort has passed the analysis of each stage, not the stage. Nothing on this route supports a claim about a real sensor, and the dossier says so.

> **Safety**
>
> Gloves and eye protection for ionic liquids, over a tray. Compressed nitrogen only in a ventilated room. Never heat a tetrafluoroborate film. Ethanol and acetone are flammable. No stage, lab or kit recording is done on a person; breath work uses simulated breath.
{: .safety-box}
