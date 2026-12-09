---
layout: course
title: "Calibration and uncertainty"
section: labs
kicker: "Lab 04 · goes with stage B7"
meta: "About 3 hours · needs Module 11"
math: true
description: "Lab 4: take a calibration line that looks finished and work out the detection limit, the uncertainty of a reported value, and whether either still holds tomorrow."
---

**Question.** A calibration line with $$R^2 = 0.99996$$ looks finished. What does it establish, and what does it leave open: the smallest level you can detect, the uncertainty of a reported value, and whether either holds tomorrow?

> **Path A · ODK application · O2–O3 · repeatability before calibration**
>
> First estimate baseline scatter and repeatability in the original ODK output units, using [O2](../odk-track.md#o2) and [O3](../odk-track.md#o3). Complete the calibration tasks below on the labelled synthetic data. A measured ODK concentration calibration additionally needs independently known reference levels, blanks, interferent checks and a held-out day. Nominal liquid additions to a box are not verified gas standards. **Hand in:** separate tables for the measured repeatability and synthetic calibration; leave the measured detection limit unestablished when no reference exists. Do not put ODK readings into columns labelled oxygen percent or microamps.
{: .odk-box}

[![Left: twenty blank readings against run order on day 1, with the band of one standard deviation and the critical value. Right: the detection limit with its 90 % interval against the number of blanks.](../assets/figures/lab04-blanks-and-limit.svg)](../assets/figures/lab04-blanks-and-limit.svg)

*Synthetic data. Twenty blanks give a detection limit of 0.12 % oxygen, known only to between 0.10 and 0.17 %. It takes 51 blanks to bring the upper end within 20 %.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab04-calibration-and-uncertainty.ipynb`](../assets/notebooks/lab04-calibration-and-uncertainty.ipynb). It uses numpy, scipy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab04_calibration_and_uncertainty.py`. {% include colab-badge.html notebook="lab04-calibration-and-uncertainty.ipynb" %}
- [`b7-oxygen.csv`](../assets/data/build/b7-oxygen.csv): two days of the oxygen element of [stage B7](../build/b7-calibration.md). Each row is one exposure, with the current in the zero gas and in the sample. Synthetic.

A *reading* is sample minus its own zero. From $$n$$ blank readings with mean $$\bar y_B$$ and standard deviation $$s_B$$, and a calibration slope $$s$$, [Module 11](../modules/11-calibration-and-uncertainty.md) gives the critical value and the detection limit:

$$ y_C = \bar y_B + t_{0.95,\,n-1}\; s_B \sqrt{1 + \tfrac{1}{n}}, \qquad c_D = \frac{2\,(y_C - \bar y_B)}{s} $$

## Tasks

1. **Blanks.** Compute the mean and standard deviation of the twenty day-1 blanks. Test for a trend against run order and for a normal shape. Repeat on the raw sample current. *Hand in* $$s_B$$, both test results, and what pairing with the zero removes.
2. **The line.** Fit the fifteen calibration readings. Plot residuals against level and tabulate their scatter at each level. *Hand in* the slope with its standard error, the plot, and a reason why the residual standard deviation $$s_y$$ is not the scatter to use for a detection limit.
3. **Limits.** Compute $$y_C$$ and $$c_D$$. Count the low-level readings above $$y_C$$. Put a 90 % interval on $$s_B$$ with the chi-squared distribution and carry it to $$c_D$$. *Hand in* $$c_D$$ with its interval, the count, and the number of blanks that would bring the upper end within 20 %.
4. **Two concentrations and a t-test.** Simulate thirty blanks and thirty readings at 0.03 % oxygen, a quarter of $$c_D$$, and run a t-test. *Hand in* the p-value, the fraction of single readings above $$y_C$$, the smallest level the test calls significant with 3, 30 and 100 readings, and a two-sentence verdict on the shortcut.
5. **Budget.** For one reading near 10 % and one near 1 %, list four standard uncertainties: repeatability, the calibration line, the standards and the day-to-day change of sensitivity. *Hand in* both budgets, the expanded uncertainty $$U$$ of each, and the term to attack first in each.
6. **Day 2.** Apply the day-1 line and $$y_C$$ to day 2 and run the acceptance rows of stage B7. Then find how often an instrument that detects only 80 % of samples at $$c_D$$ still passes "17 of 20". *Hand in* pass or fail for each row and that probability.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** $$s_B = 0.044$$ µA about a mean of zero; no trend ($$p = 0.65$$); normality not rejected ($$p = 0.26$$). The raw sample currents scatter less, 0.037 µA, but about 0.39 µA: the baseline of the cell. Pairing costs some noise and removes the baseline, which is the part that moves from day to day.

**Task 2.** Slope $$1.279 \pm 0.002$$ µA per percent. The intercept, $$0.04 \pm 0.03$$ µA, agrees with the blank mean. Replicates scatter by about 0.03 µA up to 10 % and by 0.07 to 0.10 µA above it, so $$s_y = 0.061$$ µA is set by the top of the range. Used in "3.3 σ over slope" it gives 0.16 %. A weighted fit moves the slope by 0.1 %, inside its standard error.

**Task 3.** $$t = 1.729$$, $$y_C$$ corresponds to 0.061 % and $$c_D = 0.12$$ %. Nineteen of twenty readings at 0.12 % lie above $$y_C$$, with the same scatter as the blanks. Twenty blanks fix $$s_B$$ only to within 0.035 to 0.061 µA, so $$c_D$$ lies between 0.10 and 0.17 %. About fifty blanks bring the upper end within 20 %. A detection limit quoted to three figures is not believable.

**Task 4.** The t-test gives $$p = 0.0003$$, and "different" in 92 % of repeated experiments. Yet one reading at 0.03 % exceeds $$y_C$$ only 18 % of the time. The smallest "significant" level is 0.078 % with three readings per level, 0.018 % with thirty and 0.010 % with a hundred. It follows the number of readings, not the sensor. The test compares means and controls false positives only. A detection limit is about one reading and both kinds of error.

**Task 5.**

| Input | At 10 % | At 1 % |
| --- | --- | --- |
| Repeatability | 0.048 | 0.035 |
| Calibration line | 0.012 | 0.021 |
| Standards | 0.148 | 0.027 |
| Day to day | 0.36 | 0.036 |
| **Combined** | **0.39** | **0.060** |
| $$U$$ ($$k = 2$$) | 0.8 | 0.12 |

All in percent oxygen. At 10 % the sensitivity shift dominates, and nine readings instead of one still give 0.39. A span standard each session is the remedy. At 1 % repeatability is one of the two largest terms, and nine readings lower the total to 0.051. Use $$s_B$$ for the reading at 1 % and $$s_y$$ at 10 %: scatter grows with level.

**Task 6.** Low level, day 1: 19 of 20, pass. Blanks, day 2: 1 of 10 above $$y_C$$, pass. Low level, day 2: 10 of 10, pass. Check standard: 9.4 % for 10 %, an error of 0.64 % against a day-1 $$U$$ of 0.31 %: fail. Sensitivity fell by 6 %, and blanks cannot see a change of slope. A sound instrument fails each count by chance less than 2 % of the time, but one that detects only 80 % still passes "17 of 20" with probability 0.41. The count catches gross failures only. To pass a sound instrument 95 % of the time and an 80 % one no more than 10 % of the time takes 38 readings with a pass mark of 34.

[![Left: the share of the combined variance from repeatability, the calibration line, the standards and day-to-day change, for readings near 10 % and near 1 % oxygen. Right: the chance of passing a count of 17 of 20, and of 34 of 38, against the true detection rate.](../assets/figures/lab04-budget-and-count.svg)](../assets/figures/lab04-budget-and-count.svg)

*Synthetic data. Near 10 % oxygen the day-to-day term is 84 % of the variance; near 1 % no term dominates. An instrument that detects only 80 % of low-level standards still passes 17 of 20 four times in ten.*

</details>

> **In the build**
>
> [Stage B7](../build/b7-calibration.md) runs this protocol on the oxygen element and on the ethanol element: twenty blanks, fifteen calibration readings and twenty low-level readings on day 1, then fresh standards on day 2. The numbers in this lab are those of its synthetic oxygen file. Your instrument's limits come from your own blanks.
{: .build-box}

## Going further

- **The ethanol element.** Rerun the notebook on [`b7-ethanol.csv`](../assets/data/build/b7-ethanol.csv) (synthetic), with the reading taken as zero minus sample because the resistance falls. Then set the threshold on the raw sample resistance and count the day-2 blanks it calls ethanol.
- **Curved responses.** Where the calibration is not a line, the limit has to be found through a linearised model ([Burgués et al. 2018](https://doi.org/10.1016/j.aca.2018.01.062)).
- **Definitions.** The decision and detection limits used here are those of [Currie (1995)](https://doi.org/10.1351/pac199567101699).
