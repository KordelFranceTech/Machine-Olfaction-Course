---
layout: course
title: "Aligning with human ratings"
section: labs
kicker: "Lab 10 · goes with stage B8"
meta: "About 3 hours · needs Modules 13 and 18"
math: true
description: "Lab 10: test whether a sensor array orders the differences between six stimuli as a human panel does, using representational similarity analysis."
---

**Question.** An array and a panel describe the same six stimuli in spaces that share no axes. Does the array order the differences between them as the panel does, and how much of the answer is noise, baseline and luck?

> **Path A · ODK application · O7 · what an olfactory representation means**
>
> Use the synthetic exercise to learn how to compare representations and account for noise. An ODK extension needs repeated recordings of permitted stimuli and a compatible public ratings dataset with the same stimulus identities and conditions; unmatched labels cannot establish perceptual agreement. **Hand in:** the stimulus match, baselines and noise ceiling, or a clear statement that the comparison remains synthetic. The app's OVLM can be evaluated in [O7](../odk-track.md#o7), but its descriptions are predictions rather than human ratings or chemical ground truth. This lab does not ask students to expose a human panel.
{: .odk-box}

[![Left: dissimilarity in the array against dissimilarity in the panel for the fifteen pairs of six stimuli. Right: histogram of the score under all 720 relabellings of the stimuli, with the true labelling at the upper edge.](../assets/figures/lab10-relabelling-test.svg)](../assets/figures/lab10-relabelling-test.svg)

*Synthetic data; the panel is invented. The two spaces order the fifteen pairs alike, with a rank correlation of 0.67, and only the true labelling of 720 scores that high.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab10-aligning-with-human-ratings.ipynb`](../assets/notebooks/lab10-aligning-with-human-ratings.ipynb). It uses numpy, scipy, pandas and matplotlib, generates its own data from fixed seeds and runs offline in seconds. The same code is in the repository as `tools/labs/lab10_aligning_with_human_ratings.py`. {% include colab-badge.html notebook="lab10-aligning-with-human-ratings.ipynb" %}
- [Module 18](../modules/18-human-machine-alignment.md), for the five steps of representational similarity analysis ([Nili et al. 2014](https://doi.org/10.1371/journal.pcbi.1003553)).

The data are invented. The "panel" is a random-number generator working from made-up profiles. Nothing here says how ethanol, acetone or isopropanol smell to anyone, or what a real array does.

| Side | Stand-in |
| --- | --- |
| Stimuli | Ethanol, acetone, isopropanol and their three equal mixtures, 2000 ppm in total |
| Panel | 20 simulated raters score five descriptors from 0 to 100. Each scales and shifts an invented profile and adds noise |
| Array | Four elements, six runs per stimulus, from the placeholder response matrix of [Module 13](../modules/13-arrays-and-selectivity.md) with an invented isopropanol column. Each run is scaled to unit length, as at stage B8 |

The notebook starts from the seed behind Module 18's figure, so its first score is the 0.67 printed there.

## Tasks

1. **Two matrices.** Average the raters, average the runs, and compute the Euclidean distance between every pair of stimuli in each space. *Hand in* both matrices as heat maps, and the pair of pure vapours that each space puts farthest apart.
2. **Score and test.** Compute the Spearman correlation $$\rho_{SH}$$ over the 15 pairs, then relabel the stimuli of one matrix in all 720 ways. *Hand in* the score, the exact p-value, the histogram of relabelled scores, the smallest p-value that six stimuli and four stimuli allow, and the score when both sides use one minus the Pearson correlation as the distance.
3. **Baselines.** Score the composition of each bottle against the panel. Score the array again without E3, without E4, and with the twins E1 and E2 alone. *Hand in* the four scores with their p-values, and name the element that carries the agreement.
4. **Ceiling.** Split raters and runs into halves and compute each side's reliability $$R = 2r_{hh}/(1+r_{hh})$$ and the ceiling $$\sqrt{R_S R_H}$$: once for the odd–even split, then averaged over 1000 random splits, as Module 18 does. *Hand in* both ceilings, a histogram of the single-split values of $$R_H$$ with their range, and the share at or above the odd–even value.
5. **Raters and stimuli.** Redraw the whole experiment 400 times with panels of 5, 10, 20 and 55 raters. Then score every subset of four and of five stimuli. *Hand in* both tables, the plot, and a decision: the smallest panel and stimulus set for which you would report a score, and what you would report with it.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** The panel puts acetone far from both alcohols: acetone–isopropanol is its largest distance, ethanol–acetone is 0.98 of that and ethanol–isopropanol 0.56. The array puts ethanol and acetone farthest apart and isopropanol 0.59 from each. In both spaces a mixture lies between its components.

**Task 2.** $$\rho_{SH} = 0.67$$. Only the true labelling scores that high, so $$p = 1/720 = 0.0014$$, the floor for six stimuli. Four stimuli cannot go below $$1/24 = 0.042$$. With a correlation distance on both sides the score is 0.47 ($$p = 0.03$$). The metric is part of the method: fix it before you see a score.

**Task 3.**

| Scored against the panel | Score | Exact p |
| --- | --- | --- |
| Array, four elements | 0.67 | 1/720 |
| Composition alone | 0.70 | 6/720 |
| Array without E3 | 0.57 | 10/720 |
| Array without E4 | 0.39 | 37/720 |
| E1 and E2 alone | −0.20 | 0.81 |

E4 carries most of the agreement and E3 some. The twins measure one thing twice and carry none. The array does not beat a list of what was in each bottle. Composition can never reach a p-value below 6/720, because the six relabellings that permute the three vapours leave its matrix unchanged. A correlation table, which treats the 15 pairs as independent, gives 0.002 for it: four times too small.

**Task 4.** The odd–even split gives $$R_H = 0.93$$, $$R_S = 0.99$$ and a ceiling of 0.96. Averaged over 1000 random splits, as in Module 18, $$R_H = 0.85$$, $$R_S = 0.95$$ and the ceiling is 0.90. Single splits of the raters run from 0.39 to 0.99, and only 16 % reach 0.93: the odd–even split was a favourable one. The invented truth sides with the average. The panel matrix correlates at 0.94 with its noise-free version, against $$\sqrt{0.85} = 0.92$$ from the splits. The array side varies less, because six runs split into halves in only ten ways and their noise is small. Average over splits; never report one.

[![Left: five scores against the panel with exact p-values: the four-element array, composition alone, the array without E3, without E4, and the redundant pair alone. Right: histogram of panel reliability from 1000 random splits of the raters, with the mean and the odd–even split marked.](../assets/figures/lab10-baselines-and-splits.svg)](../assets/figures/lab10-baselines-and-splits.svg)

*Synthetic data; the panel is invented. The array (0.67) does not beat a list of what was in each bottle (0.70), and one flattering split puts the panel's reliability at 0.93 when the average is 0.85.*

**Task 5.**

| Raters | Median score | 5th to 95th percentile | Share with $$p \le 0.05$$ | Panel ceiling |
| --- | --- | --- | --- | --- |
| 5 | 0.55 | 0.17 to 0.80 | 64 % | 0.69 |
| 10 | 0.59 | 0.34 to 0.81 | 78 % | 0.84 |
| 20 | 0.63 | 0.42 to 0.82 | 91 % | 0.91 |
| 55 | 0.65 | 0.47 to 0.80 | 96 % | 0.97 |

The 0.67 of Task 2 is one draw from the third row. Past 20 raters the score levels off near 0.66, short of the 0.73 that noise-free data give. What remains is the array's own noise acting on seven distances that are nearly equal, and no panel can fix that.

Subsets of four stimuli score anywhere from −0.14 to 1.00, and only 4 of the 15 reach $$p \le 0.05$$. Subsets of five score 0.41 to 0.86.

A defensible rule: all six stimuli and at least 20 raters, with the score reported beside its exact p-value, its ceiling averaged over splits, and the composition baseline. Six chosen stimuli support no claim about any other vapour.

</details>

> **In the build**
>
> [Stage B8](../build/b8-four-element-array.md) already produces the array side: four numbers per run, scaled to unit length, with the twins flagging bad runs. To run the test on the bench, add isopropanol and the three mixtures to the stage's run list, six runs each over two days, and load the features in place of `raw_runs`. Task 3 shows why the stage builds a diverse pair.
{: .build-box}

## Going further

- **Real ratings.** [Keller & Vosshall (2016)](https://doi.org/10.1186/s12868-016-0287-2) published ratings of 480 molecules at two concentrations by 55 subjects on 20 descriptors. Check which of your stimuli they cover, build the panel matrix from the published ratings, and estimate $$R_H$$ from the individual subjects.
- **An older atlas.** Compare with the descriptor profiles of [Dravnieks (1985)](https://doi.org/10.1520/DS61-EB). Do two panels, decades apart, order the same pairs alike?
- **Rated similarity.** Use pairwise similarity judgements as the panel matrix, with no descriptors at all ([Snitz et al. 2013](https://doi.org/10.1371/journal.pcbi.1003184)).
