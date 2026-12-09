---
layout: course
title: "Array design"
section: labs
kicker: "Lab 05 · goes with stage B8"
meta: "About 3 hours · needs Modules 13 and 14"
math: true
description: "Lab 5: design a four-element sensor array that separates ethanol, acetone and humidity, and measure what the diverse and the redundant elements each add."
---

**Question.** Four elements must separate ethanol, acetone and humidity. Which elements carry that ability, how different must the diverse pair be, and what does the redundant pair add?

> **Path A · ODK application · O4 · information across ODK outputs**
>
> Build one feature vector per repeat from the channels actually exported by your ODK, retaining their units and the temperature and humidity context. Fit any scaling on training sessions only, then inspect correlations and singular values. Label trials by the condition you arranged; an ambient recording is not a labelled gas mixture. **Hand in:** your feature map, singular values and a held-out comparison with a temperature-and-humidity-only baseline. Multiple named compound outputs do not establish independent physical sensing elements. The concentration-unmixing tasks below remain synthetic unless independent reference concentrations are available. See [O4](../odk-track.md#o4).
{: .odk-box}

[![Two thousand estimates of ethanol and acetone from noisy readings of one mixture, forming a thin diagonal streak inside a 95 % ellipse around the true composition.](../assets/figures/lab05-error-cloud.svg)](../assets/figures/lab05-error-cloud.svg)

*Synthetic data. The array knows the sum of the two vapours to ±166 ppm but each alone only to ±321 and ±171 ppm. The errors correlate at −0.96: it trades one vapour for the other.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab05-array-design.ipynb`](../assets/notebooks/lab05-array-design.ipynb). It uses numpy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab05_array_design.py`. {% include colab-badge.html notebook="lab05-array-design.ipynb" %}
- [`b8-array-features.csv`](../assets/data/build/b8-array-features.csv): the six-day record of [stage B8](../build/b8-four-element-array.md). It is synthetic.
- The response matrix $$S$$ of [Module 13](../modules/13-arrays-and-selectivity.md), in percent of conductance per 1000 ppm of ethanol, per 1000 ppm of acetone and per 10 % of relative humidity (RH), and two relations:

$$ \mathbf y = S\,\mathbf c + \boldsymbol\varepsilon, \qquad \operatorname{Cov}(\hat{\mathbf c}) = \sigma_y^2\,(S^\mathsf{T} S)^{-1} $$

The entries of $$S$$ are design values, to be replaced by your own at stage B8. The notebook runs as it stands. Lines marked `# TASK` are the ones you change.

## Tasks

1. **Rank and units.** Find the singular values of $$S$$ with all four elements, then with each one left out. Rescale the columns to per 100 ppm, then to per 1 % RH. *Hand in* the rank and condition number of each subset, and the condition number in three sets of units.
2. **Noise to error.** With $$\sigma_y = 0.06$$ %, compute the standard deviation of each recovered concentration and the correlation between the ethanol and acetone errors. Check both by simulating 20,000 noisy readings. *Hand in* the three standard deviations, the scatter plot of estimated acetone against estimated ethanol, and the blend the array knows worst.
3. **Make the pair alike.** E4 is the same liquid as E1 and differs only because it is read before it has filled. Sweep its read time from 6 s to 300 s. Then slide E4's row, and separately E3's, a fraction $$\theta$$ of the way to E1's. *Hand in* the plot of ethanol error against read time, the range of read times that keeps the error under 500 ppm, and the $$\theta$$ at which each slide doubles an error.
4. **Spend a twin.** Compute the errors for the array with no twin, and with a twin of E1, of E3 or of E4. Then, from day 1 of the stage file, fit each element's line through the origin and compare three numbers: the noise judged from E1 − E2, the scatter of each twin about its own line, and the scatter of their mean. *Hand in* the table of errors, the three numbers, the correlation $$\rho$$ of the twins' residuals, and one reason to keep the build's choice of twin.
5. **A shared error.** Add 0.1 % to all four readings and unmix. Then give every element a shared error of 0.06 % on top of its own, and compare three ways to add one channel: a third copy of E1, a twin of E4, and a cell-temperature reading that removes the shared part. *Hand in* what the shift reads as, the ethanol error for each option, and your choice.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** The rank is 3 with all four elements and without E2. It is 2 without E3 or without E4. The twin carries no rank; each diverse element does.

| Columns per | Condition number |
| --- | --- |
| 1000 ppm, 1000 ppm, 10 % RH | 90 (86 without E2) |
| 100 ppm, 100 ppm, 10 % RH | 882 |
| 1000 ppm, 1000 ppm, 1 % RH | 23 |

The array is the same in every row. Quote a condition number only with its units.

**Task 2.** Ethanol ±320 ppm, acetone ±170 ppm, humidity ±0.24 % RH. The ethanol and acetone errors correlate at −0.96, so the cloud of estimates is a thin diagonal streak. The worst-known blend is 0.89 unit of ethanol against 0.46 unit of acetone, known to 0.36 unit. Their sum is known to 166 ppm, better than either alone: the array sees "organic vapour" well and tells the two apart poorly.

**Task 3.** The error is lowest, 309 ppm, at a read time of 38 s; the build's 30 s gives 320 ppm. It stays under 500 ppm from 18 to 80 s. At 10 s almost nothing has reached E4's electrode and the error is 1,470 ppm. At 120 s it is 790 ppm, and by 300 s E4 has become a third copy of E1 and the rank is, in effect, 2. Sliding E4 halfway to E1 doubles the ethanol error, to 690 ppm. E3 can slide 85 % of the way before the acetone error doubles. Timing is the weaker of the two kinds of diversity, as Module 13 says.

[![Left: the response of the thick element E4 as a fraction of its plateau against read time, for humidity, acetone and ethanol. Right: the standard deviation of the ethanol estimate against read time, with the window in which it stays under 500 ppm.](../assets/figures/lab05-read-time.svg)](../assets/figures/lab05-read-time.svg)

*Calculated from design values, not measured. E4 is useful only while the three vapours have filled it to different degrees. The ethanol error stays under 500 ppm from 18 to 80 s and rises steeply on either side.*

**Task 4.**

| Fourth element | Ethanol | Acetone | Humidity |
| --- | --- | --- | --- |
| None | 328 ppm | 171 ppm | 0.25 % RH |
| Twin of E1 (the build) | 321 ppm | 171 ppm | 0.24 % RH |
| Twin of E3 | 327 ppm | 169 ppm | 0.25 % RH |
| Twin of E4 | 242 ppm | 125 ppm | 0.20 % RH |

For unmixing, the twin belongs on the weakest element. The build twins E1 for the fault rule instead: two filled thin films must agree at every level, whereas two half-filled thick films disagree whenever their doses differ.

On day 1 the pair gives $$\sigma_y = 0.055$$ %. Each twin scatters about its own line by 0.14 to 0.16 %, three times more, and the two residuals correlate at $$\rho = 0.90$$. Their mean scatters by 0.147 %: a gain of 3 %, not the 29 % that independent errors would give. The shared part is the dilution error of each step. The twins agree, and are wrong together.

**Task 5.** A shared +0.1 % reads as −315 ppm of ethanol, +238 ppm of acetone and +0.24 % RH. E1 − E2 does not move.

| Added channel, with 0.06 % of shared error | Ethanol error |
| --- | --- |
| None (the build) | 373 ppm |
| Third copy of E1 | 371 ppm |
| Twin of E4 | 300 ppm |
| Cell temperature, shared part removed | 321 ppm |

Either of the last two is defensible. The third copy is not.

</details>

> **In the build**
>
> [Stage B8](../build/b8-four-element-array.md) measures $$S$$ on day 1 and requires its third singular value to exceed $$2\sigma_y$$. This lab shows what protects that margin: the read window of E4, and a noise figure that includes what the twins share. Log cell temperature and humidity with every run, because the pair cannot see a shared error.
{: .build-box}

## Going further

- **Test the prediction.** Unmix the eight runs of [`b8-mixtures.csv`](../assets/data/build/b8-mixtures.csv) (synthetic) with the day-1 matrix. Are the errors the size Task 2 predicts, and do the ethanol and acetone errors have opposite signs?
- **A third chemistry.** Module 13 suggests replacing the thick film with a third liquid. Invent its row, and find how far it must lie from the plane of E1 and E3 to halve the ethanol error.
