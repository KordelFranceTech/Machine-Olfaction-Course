---
layout: course
title: "Breath sensing and clinical evidence"
section: modules
kicker: "Module 12 · Part 4: signals to meaning"
meta: "Graduate · about 4 hours · needs Modules 08 and 11"
math: true
description: "Learn to say why exhaled breath is a hard sample, work out the resolution a breath sensor needs from published cut points, and find three common flaws in a study that claims a sensor…"
---

**After this module you can** say why exhaled breath is a hard sample, work out the resolution a breath sensor needs from published cut points, and find three common flaws in a study that claims a sensor detects a condition.

> **Path A · Scentience ODK (recommended)**
>
> Use this module to distinguish a recorded compound channel from a clinical claim. The ODK is a general olfactory sensor, not a laboratory analytical instrument; the course’s ODK exercises do not involve testing people or diagnosing conditions. At [O7](../odk-track.md#o7), state what your application has actually demonstrated, and practise the evidence checks below on the published and synthetic examples.
{: .odk-box}

> **Path B · Independent reference build**
>
> The reference build is never tested on people and makes no diagnostic claim. Its breath work ends at analytical validity: [stage B5](../build/b5-sampling-path.md) tests the sampling path with simulated breath (4–6 % CO₂, 42–91 % relative humidity, 31–35 °C), and [stage B7](../build/b7-calibration.md) gives the detection limit. [Stage B8](../build/b8-four-element-array.md) applies the remedies for traps 2 and 3: a fault rule written before any label is read, and a test day the model has never seen.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Why breath is a hard sample

A breath test looks for a few parts per billion (ppb, molecules per 10⁹ molecules of gas) of one compound, in gas that is nothing like the dry air of a calibration.

| What arrives | How much | What it does |
| --- | --- | --- |
| Water vapour | 42–91 % relative humidity at 31–35 °C ([Mansour et al. 2020](https://doi.org/10.1016/j.snb.2019.127371)): 2 to 5 % of the gas | Outnumbers a 25 ppb target two million to one; condenses below about 33 °C; raises the film's conductance |
| Carbon dioxide | 4–6 %, over a hundred times room air | Reacts with the superoxide formed when oxygen is reduced ([Buzzeo et al. 2004](https://doi.org/10.1021/jp031121z)) |
| Less oxygen | Down about as much as CO₂ is up; the lungs trade them roughly mole for mole | A 5-point fall is 6.5 µA on the stage B3 calibration |
| Heat | 31–35 °C into a cell near 25 °C | Changes the film's viscosity and every diffusion coefficient |
| The person | Food and exercise; the room air just inhaled ([Unterkofler et al. 2015](https://doi.org/10.1088/1752-7155/9/3/036002)) | Moves the reading with no change in health |

None of this averages away: each effect is systematic and differs between people, rooms and days. So collection is standardised ([Horváth et al. 2017](https://doi.org/10.1183/13993003.00965-2016)); exhaled nitric oxide, for instance, is read at a fixed exhalation flow of 50 mL/s ([Olin et al. 2007](https://doi.org/10.1378/chest.06-2928)).

## What travels with a breath reading

A breath record is more than the chemical channel. Each item below costs a few dollars of hardware and removes a named source of variance.

| Recorded with the reading | Read by | Why |
| --- | --- | --- |
| Exhalation flow and volume | Pressure sensor in the inlet ([Module 07](07-sampling-and-fluidics.md#a-breath-inlet-is-a-sampling-system)) | Exhaled nitric oxide falls as flow rises; the first 150 mL is dead-space air |
| Room air | A blank taken just before | Inhaled compounds are exhaled again |
| Body temperature | Non-contact infrared thermometer | Context for the person's state |
| Oxygen saturation and pulse | Finger pulse oximeter | The same |
| Time since food, drink, smoking and exercise | Asked and logged | Each shifts breath composition for minutes to hours |
| Inlet and sampler identity | Scanned code | Lot effects and reuse |

These are covariates. They explain variance in the chemical reading; none of them turns it into a diagnosis.

[![Left: three synthetic exhalation flow records against an accepted band of 50 mL/s plus or minus 10 percent: one valid, one too short, one too weak. Right: exhaled volume for each, with airway dead space marked.](../assets/figures/m12-breath-validity.svg)](../assets/figures/m12-breath-validity.svg)

*Synthetic data. A rule written in advance, here six seconds inside the band, accepts one exhalation and flags two. The flagged records are kept, not averaged in.*

**What might be in the breath.** Hundreds of volatile compounds have been catalogued in exhaled air ([Amann et al. 2014](https://doi.org/10.1088/1752-7155/8/3/034001)). Three families recur in sensor proposals:

| Family | Examples | Proposed origin |
| --- | --- | --- |
| Nitrogen oxides | Nitric oxide | Airway inflammation ([Dweik et al. 2011](https://doi.org/10.1164/rccm.9120-11ST)) |
| Small alkanes | Ethane, pentane | Oxidation of membrane lipids ([Kneepkens et al. 1994](https://doi.org/10.1016/0891-5849(94)90110-4)) |
| Ketones, aldehydes and alcohols | Acetone, short aldehydes | Metabolism; reported to shift in a feasibility study of respiratory infection ([Ruszkiewicz et al. 2020](https://doi.org/10.1016/j.eclinm.2020.100609)) |

A proposed origin is a hypothesis about biology. Whether a sensor reading tracks it is the measurement question of the next section, and whether that helps a patient is the evidence question after it.

## How fine a sensor: exhaled nitric oxide

Exhaled nitric oxide has published reference ranges and clinical cut points, so it shows in numbers what "enough resolution" means. The build never measures it: nitric oxide is toxic, and this is an exercise on paper.

| Quantity | Value | Source |
| --- | --- | --- |
| Healthy adults, geometric mean | 17.9 ppb | [Travers et al. 2007](https://doi.org/10.1164/rccm.200609-1346OC) |
| Healthy adults, reference range | 7.8–41.1 ppb | Travers et al. 2007 |
| Upper limit of normal, by age and height | 24.0–54.0 ppb | [Olin et al. 2007](https://doi.org/10.1378/chest.06-2928) |
| Adult cut points | Below 25 ppb low; 25–50 intermediate; above 50 high | [Dweik et al. 2011](https://doi.org/10.1164/rccm.9120-11ST) |
| Children's cut points | 20 and 35 ppb | Dweik et al. 2011 |

The healthy range straddles the first cut point, and the bands are 25 ppb wide. Suppose a reading has standard uncertainty $$u$$ ([Module 11](11-calibration-and-uncertainty.md)) and normal error. A true value $$x$$ is read on the wrong side of a cut point $$c$$ with probability

$$ P = \Phi\!\left(-\frac{\lvert x - c\rvert}{u}\right) $$

where $$\Phi$$ is the standard normal distribution function. Keeping $$P$$ below 5 % needs $$\lvert x - c\rvert \ge 1.645\,u$$.

[![Exhaled nitric oxide cut points at 25 and 50 ppb with published healthy ranges, above curves of the fraction of readings placed in the wrong band for sensor uncertainties of 2, 5 and 10 ppb.](../assets/figures/m12-feno-resolution.svg)](../assets/figures/m12-feno-resolution.svg)

*Top: published values. Bottom: calculated from the formula above, not measured.*

- The typical healthy adult, at 17.9 ppb, sits 7.1 ppb below the first cut point. Placing that person correctly 95 % of the time needs $$u \le 4.3$$ ppb.
- At $$u = 5$$ ppb only true values from 33 to 42 ppb are safely "intermediate". At $$u = 10$$ ppb none are.
- A useful instrument needs $$u$$ near 3 ppb, in gas that is up to 5 % water.

As a current, that is very little. In stage B3, 21 % oxygen gives 27 µA, and 25 ppb is $$1.2\times10^{-7}$$ of that fraction. If nitric oxide behaved in the film as oxygen does, which no source shows, 25 ppb would give about 3 pA and 3 ppb about 0.4 pA: the bottom of the potentiostat's range, beside an oxygen current eight million times larger.

**Published case.** [Banga, Paul, France et al. (2022)](https://doi.org/10.1038/s41598-022-08321-x) report an electrochemical breath-sensing prototype and a human pilot study. Read the analytical experiment and the clinical comparison as separate evidence. A group difference motivates validation; it does not by itself establish diagnostic usefulness. This is a reading exercise, not a human-participant lab.

<details markdown="1">
<summary>Follow the published evidence: France, Prasad and collaborators</summary>

[Banga, France, Paul & Prasad (2024)](https://doi.org/10.1021/acsmeasuresciau.4c00020) study a restricted light/non-smoker cohort; [Paul, France et al. (2025)](https://doi.org/10.1016/j.sbsr.2025.100815) study thoracic malignancy screening with a GC–MS comparison. For each, identify the intended population, independent reference and validation split. These are distinct published studies, not validation of the current ODK. Full records are in the [library](../references/systems-and-validation.md#breath-and-clinical-evidence).

</details>

> **Case study · Breath analysis**
>
> One marker at tens of parts per billion, in warm, wet, carbon-dioxide-rich gas, from a person who ate lunch. The case separates measuring the gas from showing that it tracks a condition. [Read the case](../applications.md#breath): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

## What a study must show

A reading becomes a clinical claim in three steps. Each needs its own evidence.

| Question | Evidence | The reference build |
| --- | --- | --- |
| **Analytical validity.** Does the instrument measure what it says, in breath-like gas? | Recovery, interference and uncertainty in simulated breath | Stages B5 and B7 |
| **Clinical validity.** In the people it is meant for, does the reading track the condition? | The intended population; an independent reference standard; a cut-off fixed in advance; every participant accounted for | Not attempted |
| **Clinical utility.** Are people better off when the result is acted on? | Comparison with current practice | Not attempted |

For a yes-or-no test, count true positives (TP), false negatives (FN), false positives (FP) and true negatives (TN) against the reference standard:

$$ \text{sensitivity} = \frac{TP}{TP+FN}, \qquad \text{specificity} = \frac{TN}{TN+FP}, \qquad \text{PPV} = \frac{TP}{TP+FP} $$

Sensitivity and specificity describe the test among people whose status is known. The positive predictive value (PPV) is what a positive result means to the person holding it, and it depends on *prevalence*, the fraction of those tested who have the condition.

[STARD 2015](https://doi.org/10.1136/bmj.h5527) lists what a report of diagnostic accuracy must state. [QUADAS-2](https://doi.org/10.7326/0003-4819-155-8-201110180-00009) asks where bias enters: the selection of participants, the conduct of the test and the choice of its cut-off, the reference standard, and whether everyone enrolled is analysed. An array that separates two groups has found a pattern, not a molecule.

## Three traps in one study

Take an invented study. A breath sensor is tried on 200 people at a specialist clinic; by the reference standard, 100 have the condition. The paper reports sensitivity 90 % and specificity 95 %.

**Trap 1: prevalence.** In the clinic, 90 of 95 positives are true, a PPV of 94.7 %. Now screen 10,000 people of whom 1 % have the condition. The 100 affected give 90 true positives and the 9,900 unaffected give 495 false ones, so the PPV is 90/585 = 15.4 %. With prevalence $$\pi$$,

$$ \text{PPV} = \frac{\text{sens}\cdot\pi}{\text{sens}\cdot\pi + (1-\text{spec})(1-\pi)} $$

[![Two-by-two tables for the same test at 50 percent and 1 percent prevalence, each with a bar showing the share of positives that are true.](../assets/figures/m12-evidence-tables.svg)](../assets/figures/m12-evidence-tables.svg)

*Synthetic data. The same test, with the same sensitivity and specificity. Only the population changed.*

**Trap 2: exclusions made after unblinding.** The methods say 240 people were enrolled and 40 runs with a "defective sensor response" were excluded. The 40 were picked after the reference results were known, and every one was a run the sensor got wrong: 20 missed cases and 20 false alarms. Put them back: sensitivity 90/120 = 75 %, specificity 95/120 = 79 %, accuracy 77 % instead of 92.5 %, and a PPV of 3.5 % at 1 % prevalence. A fault rule is legitimate only if written before the study, applied without sight of the answer, and reported with the number of runs it removed.

**Trap 3: a cut-off chosen by the test runs.** The cut-off between positive and negative was "the value that best separated the groups", in the same runs it was scored on. Such a cut-off fits their noise ([Leeflang et al. 2008](https://doi.org/10.1373/clinchem.2007.096032)). In simulation, a sensor whose best real accuracy is 77 % reports 79 % with 120 runs per group and 81 % with 20; a sensor with no information reports 59 % with 20. The same circle closes when a "healthy baseline" is computed from the readings being classified. Fix every constant on one set of people and test on another.

[![Left: reported accuracy rises from 77 to 100 percent as wrong runs are excluded after unblinding, but stays flat under a blind rule. Right: accuracy reported with a self-chosen cut-off exceeds accuracy on new runs, most at small study sizes.](../assets/figures/m12-exclusion-and-threshold.svg)](../assets/figures/m12-exclusion-and-threshold.svg)

*Synthetic data. Left: the invented study. Right: 4,000 simulated studies at each size.*

Even an honest count is an estimate. Ninety correct out of 100 is 90 %, with a 95 % Wilson interval of 82.6 to 94.5 %.


> **Variants**
>
> - **Offline sampling.** Collect breath in a bag and analyse it later; storage losses join the error budget ([Module 09](09-sample-storage-and-modularity.md)).
> - **Patterns instead of molecules.** An electronic-nose model for lung cancer, moved unchanged to a second site, scored an area under the curve of 0.61 until adapted there ([Lee et al. 2024](https://doi.org/10.1186/s12931-024-02840-z)).
> - **Other samples.** Urine headspace, with trained dogs alongside chemical profiling ([Guest et al. 2021](https://doi.org/10.1371/journal.pone.0245530)); removing bias from the chromatography data improved the classifier ([Rotteveel et al. 2025](https://doi.org/10.1371/journal.pone.0314742)).
{: .variants-box}

> **How to read a claim**
>
> Find six things in any breath-sensor paper. Who was enrolled, and what fraction had the condition? Was the sensor read without knowledge of the reference standard? When were the cut-off and the baseline fixed? How many runs were excluded, by what rule, decided when? Were the test people, days and sites separate from the training ones? Are counts and intervals given, not percentages alone?
{: .claim-box}

## Check yourself

1. A test has sensitivity 90 % and specificity 95 %. What is the PPV at 20 % prevalence?

   <details markdown="1"><summary>Answer</summary>

   $$\dfrac{0.90\times0.20}{0.90\times0.20 + 0.05\times0.80} = \dfrac{0.18}{0.22} = 81.8$$ %. The test has not changed; the population has.
   </details>

2. A nitric oxide sensor has $$u = 4$$ ppb. Which true values are placed in the intermediate band at least 95 % of the time?

   <details markdown="1"><summary>Answer</summary>

   From $$25 + 1.645\times4 = 31.6$$ ppb to $$50 - 1.645\times4 = 43.4$$ ppb. Closer to either cut point, more than one reading in twenty lands in the neighbouring band.
   </details>

3. A paper enrolled 150 people, analysed 120 and reports 90 % accuracy. Thirty runs "failed quality control". What do you ask, and what is the worst case?

   <details markdown="1"><summary>Answer</summary>

   Ask whether the rule was written before the study, whether it was applied without knowing the reference result or the sensor's answer, and how the 30 split between the groups. If all 30 were errors, accuracy is $$108/150 = 72$$ %.
   </details>

> **Key papers**
>
> - Banga, Paul, France, Micklich, Cardwell, Micklich & Prasad (2022), [E.Co.Tech-electrochemical handheld breathalyzer COVID sensing technology](https://doi.org/10.1038/s41598-022-08321-x), *Scientific Reports* 12, 4370.
> - Horváth et al. (2017), [A European Respiratory Society technical standard: exhaled biomarkers in lung disease](https://doi.org/10.1183/13993003.00965-2016), *Eur. Respir. J.* 49, 1600965.
> - Dweik et al. (2011), [An official ATS clinical practice guideline: interpretation of exhaled nitric oxide levels (FENO) for clinical applications](https://doi.org/10.1164/rccm.9120-11ST), *Am. J. Respir. Crit. Care Med.* 184, 602–615.
> - Travers et al. (2007), [Reference ranges for exhaled nitric oxide derived from a random community survey of adults](https://doi.org/10.1164/rccm.200609-1346OC), *Am. J. Respir. Crit. Care Med.* 176, 238–242.
> - Mansour et al. (2020), [Measurement of temperature and relative humidity in exhaled breath](https://doi.org/10.1016/j.snb.2019.127371), *Sens. Actuators B* 304, 127371.
> - Bossuyt et al. (2015), [STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies](https://doi.org/10.1136/bmj.h5527), *BMJ* 351, h5527.
> - Whiting et al. (2011), [QUADAS-2: a revised tool for the quality assessment of diagnostic accuracy studies](https://doi.org/10.7326/0003-4819-155-8-201110180-00009), *Ann. Intern. Med.* 155, 529–536.
> - Leeflang, Moons, Reitsma & Zwinderman (2008), [Bias in sensitivity and specificity caused by data-driven selection of optimal cutoff values: mechanisms, magnitude, and solutions](https://doi.org/10.1373/clinchem.2007.096032), *Clin. Chem.* 54, 729–737.
{: .key-papers}
