---
layout: course
title: "Drift and validation"
section: labs
kicker: "Lab 06 · goes with stage B8"
meta: "About 3 hours · needs Modules 13 and 15"
math: true
description: "Lab 6: test a gas classifier on a day it has not seen, measure what a daily reference step restores, and decide what it should say to an unknown vapour."
---

**Question.** A classifier scores 99 % on six days of array data. What will it score on a day it has not seen, what does a daily reference step restore, and what should it say to a vapour it was never taught?

> **Path A · ODK application · O4 · a session the model has not seen**
>
> Record the same permitted conditions on at least three days, retaining baseline periods, temperature, humidity and session labels. Use your own named features rather than relabelling them as the notebook's four film-conductance columns. Fit baseline correction, scaling and model choices on the training days, then test the held-out day. **Hand in:** random-split and leave-one-day-out scores, a temperature-and-humidity-only baseline and a record of rejected or missing samples. Treat performance as discrimination of these recorded conditions, not identification of arbitrary gases. See [O4](../odk-track.md#o4).
{: .odk-box}

[![Left: the gain of each array element against day 1 over six days. Right: the share of runs classified correctly when each day in turn is held out of training, with the score of a random split and the mean over held-out days.](../assets/figures/lab06-drift-by-day.svg)](../assets/figures/lab06-drift-by-day.svg)

*Synthetic data. A random split scores 99 %. The same classifier scores 71 % on days it has not seen, and 33 % on day 3, when the elements drift in opposite directions.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab06-drift-and-validation.ipynb`](../assets/notebooks/lab06-drift-and-validation.ipynb). It uses numpy, scipy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab06_drift_and_validation.py`. {% include colab-badge.html notebook="lab06-drift-and-validation.ipynb" %}
- [`b8-array-features.csv`](../assets/data/build/b8-array-features.csv): the six-day record of [stage B8](../build/b8-four-element-array.md), 174 runs. It is synthetic. Each day opens and closes with a reference step of +20 % relative humidity (RH).
- Two relations from [Module 15](../modules/15-machine-learning-and-domain-shift.md), the correction of element $$j$$ on day $$d$$ by its reference response and the squared distance of a pattern $$\mathbf x$$ to class $$k$$:

$$ y_j' = \frac{y_j}{y_j^{\mathrm{ref}}(d)}, \qquad D_k^2(\mathbf x) = (\mathbf x - \boldsymbol\mu_k)^{\top}\,\Sigma^{-1}\,(\mathbf x - \boldsymbol\mu_k) $$

The notebook also makes 36 isopropanol runs from an invented response pattern. The notebook runs as it stands. Lines marked `# TASK` are the ones you change.

## Tasks

1. **Two splits.** Apply the stage's fault rule, scale each run to unit length and classify by the three nearest neighbours. Score on five random folds, then leaving out one day at a time. *Hand in* the two accuracies side by side, the score on each held-out day, how often a run's nearest neighbour comes from its own day, and the table of true against predicted labels.
2. **Look at the drift.** From the reference steps, find each element's gain on each day against day 1. Plot every run as two ratios, E3 and E4 each divided by the mean of the pair. *Hand in* the gains, the element that drifts most, and what moved on the worst day.
3. **Correct, and say what the model saw.** Divide each response by that element's reference response of the day and score again. Repeat with the opening reference step alone, then train on days 1 to 3 and test on days 4 to 6. Last, use the first ethanol and the first acetone step of each day as two more standards. *Hand in* the scores, each with what the model was given from the test day.
4. **An unknown vapour.** Show what the classifier calls the isopropanol runs. Then let it abstain when the smallest $$D_k^2$$ exceeds the 99 % point of a chi-squared distribution. *Hand in* coverage, accuracy when it answers and the share of isopropanol refused, with and without the correction and with one covariance per class; the genuine runs refused on each day; and the number you would give up first.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** The fault rule removes five runs, all on day 4, leaving 157 single-vapour steps.

| Split | Accuracy |
| --- | --- |
| Random, five folds | 99 % |
| Leave one day out | 71 %; by held-out day 96, 100, 33, 68, 67 and 63 % |

A run's nearest neighbour is from its own day 96 % of the time, against 17 % by chance. The random split tests whether the classifier can find same-day companions. With a day held out, 10 ethanol runs are called acetone and 9 humidity, while 10 acetone and 16 humidity runs are called ethanol. Acetone and humidity are never mistaken for each other: ethanol's pattern lies between them.

**Task 2.** Against day 1, the gain of the pair stays between 0.85 and 1.13. E3 ranges from 0.71 to 1.24. E4 ranges from 0.88 to 1.78, a factor of 2.0, and drifts most. On day 3 the pair fell to 0.85 while E3 and E4 rose to 1.24 and 1.35, so every pattern moved toward humidity: all nine ethanol runs were called humidity and all nine acetone runs ethanol. A change of gain multiplies the ratios of every run that day, so the day's three clusters move together.

**Task 3.**

| Given from the test day | Leave one day out | Train on days 1 to 3, test on 4 to 6 |
| --- | --- | --- |
| Nothing | 71 % | 46 % |
| The opening reference step | 94 % | 91 % |
| Both reference steps | 96 %; 85 % on the worst day | 92 % |

The closing step arrives after the day is over, so a live instrument can claim only the middle row. The forward split is the claim a deployed model makes, and without a correction it scores 46 %.

The runs still wrong are four of ethanol on day 3 and three of acetone on day 4. The reference is a humidity step, and E4's gain differs by vapour: on day 5 it is about 1.8 for humidity, 2.4 for acetone and 3.1 for ethanol. With one step of each vapour as the day's three templates, the nearest template is right for all 145 remaining runs. The claim is then "a day on which three standards were run".

**Task 4.** Without the rule, all 36 isopropanol runs are reported as ethanol. With the level divided out and the twins merged, a pattern has two free numbers, so the limit is 9.2. Module 15's 13.3 is the same rule for four.

| Variant | Coverage | Accuracy when it answers | Isopropanol refused |
| --- | --- | --- | --- |
| With the reference, pooled covariance | 84 % | 96 % | 92 % |
| With the reference, one covariance per class | 83 % | 97 % | 97 % |
| No correction | 83 % | 65 % | 0 % |

The rule refuses 25 of the 157 genuine runs: 16 %, where it promised 1 %. Coverage is 59 % on day 4 and 44 % on day 5, and at least 96 % on the other days. The promise holds only for a day like the training days. Without the correction the rule fails silently, because drift widens the classes until the stranger lies inside one. Give up coverage first: a refusal costs a repeat run.

The 92 % belongs to one invented pattern and one seed. Seeds 1 to 8 give 69 to 94 %, and a stranger closer to a known class will pass.

[![Left: accuracy under two tests, leaving one day out and training on days 1 to 3, when the classifier is given nothing, the opening reference step, or both reference steps from the test day. Right: runs plotted as two reference-corrected ratios with a limit around each known class; isopropanol runs fall outside.](../assets/figures/lab06-unknown-vapour.svg)](../assets/figures/lab06-unknown-vapour.svg)

*Synthetic data. One reference step from the test day lifts held-out accuracy from 71 to 94 %. With a distance limit the classifier refuses 33 of 36 runs of a vapour it was never taught; without the correction it calls them all ethanol.*

</details>

> **In the build**
>
> [Stage B8](../build/b8-four-element-array.md) passes only on a day the model has not seen, and reports the random and leave-one-day-out scores side by side. Its two reference steps are the transfer standard tested here. If a day still falls below 80 %, run one standard of each vapour at the start of the day, and add an "unknown" answer at the $$D^2$$ limit.
{: .build-box}

## Going further

- **A public drift record.** The [gas sensor array drift dataset](https://doi.org/10.24432/C5RP6W) holds 13,910 measurements from 16 metal-oxide sensors in ten batches over 36 months ([Vergara et al. 2012](https://doi.org/10.1016/j.snb.2012.01.074)). Train on the first batch and test on each later one, then compare with a split that mixes batches.
- **Drift inside a benchmark.** [Dennler et al. (2022)](https://doi.org/10.1016/j.snb.2022.131668) examined another public record, [16 months of wind-tunnel recordings](https://doi.org/10.24432/C5JP5N). Its gases were recorded in batches clustered in time, so the sensor response before an exposure was often enough to predict the gas. Test the stage file for the same shortcut: classify each run from its four baseline conductances, `g0_e1_ms` to `g0_e4_ms`, alone. Random order within a day should leave the vapour at chance, while the same numbers name the day almost every time.
