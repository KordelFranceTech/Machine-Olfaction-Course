---
layout: course
title: "B8 · Four-element array"
short_title: "B8"
section: build
kicker: "Path B · Build track · Stage B8"
meta: "Six sessions on six days · needs stage B7 and Modules 13 to 15"
math: true
description: "You make four films on one flat carrier and a six-day record of ethanol, acetone and humidity steps."
---

**You make** four films on one flat carrier and a six-day record of ethanol, acetone and humidity steps. **You prove** that the array separates the two vapours from humidity on a day the model has not seen.

> **Path A · Scentience ODK (recommended)**
>
> Use the documented ODK channel vector at [O4](../odk-track.md#o4), retaining environmental channels and session labels. Repeat the same planned conditions across days, inspect correlations and matrix rank, and evaluate on whole held-out sessions. Compound labels do not establish independent sensing elements, so do not impose the reference array’s four-element redundancy test or treat its numerical acceptance targets as kit specifications.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

| Part | Specification that matters |
| --- | --- |
| Four gold interdigitated chips | The stage B2 part, each with its own 37 mm² well |
| Flat carrier and lid | Chips side by side in one plane on the stage B4 contacts; one straight channel over all four, inlet and outlet at opposite ends |
| Films | E1, E2: 1 µL of [EMIM][NTf₂]. E3: 1 µL of [EMIM][BF₄]. E4: 5 µL of [EMIM][NTf₂] |
| Channel switch | Four-way relay or multiplexer; path resistance below 1 Ω, or measured and subtracted |
| Carrier air | Dry air blended with air from the stage B5 bubbler, held at room temperature, to a steady 30 % RH (about three parts humid to seven dry); logged by a stage B5 humidity sensor |
| Test steps | Ethanol and acetone headspace diluted as in stage B7; humid air for humidity steps |

E1 and E2 are the redundant pair. E3 and E4 are the diverse pair: E3 differs in chemistry, E4 in speed ([Module 13](../modules/13-arrays-and-selectivity.md)).

## Steps

1. **Deposit and check.** Make each film as in [stage B2](b2-electrode-and-film.md). Each must pass its resistance check: 9.0 Ω for [EMIM][NTf₂], $$8.16/1.55 = 5.3$$ Ω for [EMIM][BF₄].
2. **Read in turn.** Track each film's resistance at the stage B2 frequency, every element once a second. Subtract contact and switch resistance; convert to conductance $$G$$.
3. **Run a day.** A run is 300 s: 30 s of baseline, a 60 s step, 210 s of recovery. Begin and end with a reference step of +20 % RH. Between them, in random order and three times each: ethanol and acetone at 1000, 2000 and 4000 ppm, humidity at +10, +20 and +40 % RH. That is 29 runs in two and a half hours.
4. **Repeat on six days,** storing the cartridge dry in between.
5. **Extract one feature per element.** With $$G_\mathrm{base}$$ the mean over the 20 s before the valve opens and $$G_\mathrm{read}$$ the mean from 25 to 35 s after,

   $$ y_i = 100\,\frac{G_\mathrm{read} - G_\mathrm{base}}{G_\mathrm{base}} $$

6. **Apply the fault rule,** written before day 1: a run is invalid if E1 and E2 differ by more than 10 % of their mean, or by 0.3 percentage points if that is larger. Flag runs before reading any label, and count them.
7. **Measure the response matrix** $$S$$. From day 1, fit response against level through the origin for each element and vapour. Find the singular values of $$S$$ with and without E4.
8. **Classify.** Scale each run's four responses to unit length and train a three-nearest-neighbour classifier. Score it on five random folds, then leaving out one day at a time.
9. **Correct with the reference.** Divide each response by that element's mean reference response of the day, rescale, and score leave-one-day-out again.

[![Traces of the four elements during ethanol, acetone and humidity steps, with the read window shaded.](../assets/figures/b8-array-traces.svg)](../assets/figures/b8-array-traces.svg)

*Synthetic data. The twins overlap. E4 is still rising when it is read, and how far it has risen depends on the vapour.*

## Acceptance test

| Check | Pass |
| --- | --- |
| Redundant pair | Fewer than 1 run in 10 flagged; every flagged run listed, none silently dropped |
| Rank | Third singular value $$s_3$$ of $$S$$ above $$2\sigma_y$$ with E4, and lost without it |
| Unseen day | Leave-one-day-out accuracy at least 90 % over the three classes; no day below 80 % |
| Reporting | Random-split and leave-one-day-out accuracy stated side by side |

The columns of $$S$$ are per 1000 ppm, 1000 ppm and 10 % RH. The noise $$\sigma_y$$ is the day 1 standard deviation of E1 − E2, divided by $$\sqrt 2$$.

## What to expect

| Quantity | Synthetic dataset |
| --- | --- |
| Flagged runs | 5 of 174, all on day 4: an intermittent contact on E2, visible in its baseline conductance |
| Singular values of $$S$$ | 14.8, 1.34 and 0.17 with E4 (condition number 89); 14.6, 1.34 and 0.01 without |
| Noise $$\sigma_y$$ | 0.055 %, so $$s_3 \approx 3\,\sigma_y$$: the worst-determined blend of ethanol and acetone is known to about 330 ppm |
| Random split | 99 % |
| Leave one day out | 71 %; 33 % on the worst day |
| Leave one day out, with the reference | 96 %; 85 % on the worst day |

[![Response ratios by vapour and day, before and after reference correction, and accuracy under three scoring schemes.](../assets/figures/b8-split-comparison.svg)](../assets/figures/b8-split-comparison.svg)

*Synthetic data. The same classifier on the same runs scores 99 % or 71 %. Only the split changed.*

How well would the classifier perform on an unfamiliar day? A random split lets it match each test run to similar runs from the same day. As water content changes, so do the gain of the [EMIM][BF₄] film and the speed of the thick film. We withhold an entire day to eliminate these matches and use the reference step to measure each element's gain that day.

The drift we simulated was mostly a change in gain. Since real films change in other ways too, I would expect less improvement on the bench.

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| E1 and E2 disagree on many runs | Contact or switch resistance is changing | Re-seat the cartridge; repeat the stage B4 insertion test per channel |
| All four elements jump together | Shared cause: flow, temperature or dilution | Check the humidity and temperature log. The pair cannot see this |
| Third singular value near zero | E4 read after it has filled, or before anything arrives | Move the read window so E4 is at 20 to 70 % of its plateau |
| Poor leave-one-day-out accuracy even with the reference | Drift that is not a gain; ageing [EMIM][BF₄] | Replace E3; add a second reference vapour |

## Without a bench

- [`b8-array-traces.csv`](../assets/data/build/b8-array-traces.csv): day 1, first ten runs, every second. Extract the features and check them against the next file.
- [`b8-array-features.csv`](../assets/data/build/b8-array-features.csv): all 174 runs. Apply the fault rule, build $$S$$, score the classifier each way.
- [`b8-mixtures.csv`](../assets/data/build/b8-mixtures.csv): eight runs in which a vapour arrives with a humidity change. Unmix them by least squares with $$S$$. Then drop E4 and explain why runs 6 and 7 can no longer be told apart.

`tools/figures/part4a.py` holds a reference solution.

> **Variants**
>
> - **A third chemistry.** Replace the thick film with [EMIM][OTf], for diversity that does not depend on timing.
> - **A standard of each vapour.** Start each day with one step of each vapour, as [Module 15](../modules/15-machine-learning-and-domain-shift.md) advises, to correct drift that differs between vapours.
> - **Models that expect drift.** Ensembles trained across time ([Vergara et al. 2012](https://doi.org/10.1016/j.snb.2012.01.074)); for what drift does to a benchmark, see [Dennler et al. 2022](https://doi.org/10.1016/j.snb.2022.131668).
{: .variants-box}

> **Safety**
>
> Ethanol and acetone are flammable. Keep a few millilitres in capped vials, away from ignition sources, and vent the cell outlet. Steps of 4000 ppm (0.4 %) are far below the lower flammable limits, 3.3 % for ethanol and 2.5 % for acetone; undiluted headspace is not. Never heat the [EMIM][BF₄] film. Gloves and eye protection throughout.
{: .safety-box}
