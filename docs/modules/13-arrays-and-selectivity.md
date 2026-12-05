---
layout: course
title: "Arrays and selectivity"
section: modules
kicker: "Module 13 · Part 4: signals to meaning"
meta: "Graduate · about 4 hours · needs Modules 05 and 11"
math: true
description: "Learn to write the response matrix of a sensor array, tell from its rank and condition number which mixtures it can identify, and say what a redundant element adds and what it cannot."
---

**After this module you can** write the response matrix of a sensor array, tell from its rank and condition number which mixtures it can identify, and say what a redundant element adds and what it cannot.

> **Path A · Scentience ODK (recommended)**
>
> At [O4](../odk-track.md#o4), form a feature matrix from documented ODK channels and examine correlations, singular values and held-out performance. Eleven compound labels do not establish eleven independent sensing elements or eleven independently identifiable causes. Preserve temperature and humidity as possible confounders, and use known experimental conditions as labels rather than treating the device’s predictions as ground truth.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B8](../build/b8-four-element-array.md) sets four films side by side under one straight channel: two 27 µm [EMIM][NTf₂] films, one 27 µm [EMIM][BF₄] film and one 135 µm [EMIM][NTf₂] film. You measure $$S$$, its rank and $$\kappa$$, flag every run in which E1 and E2 disagree, and test a classifier on a day it has not seen.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## One element, several causes

A film read by impedance responds to anything that dissolves in it. Water and organic solvents both lower an ionic liquid's viscosity ([Seddon et al. 2000](https://doi.org/10.1351/pac200072122275)), so both raise its conductance. One film gives one number, the percentage change in conductance $$y$$:

$$ y = s_\mathrm{e}\,c_\mathrm{e} + s_\mathrm{a}\,c_\mathrm{a} + s_\mathrm{w}\,c_\mathrm{w} $$

for ethanol, acetone and water, each with its own sensitivity $$s$$. Take the design values for a thin [EMIM][NTf₂] film: 1.0 % per 1000 ppm of ethanol, 1.3 % per 1000 ppm of acetone and 4.4 % per 10 % of relative humidity (RH). A reading of +2.0 % is then 2000 ppm of ethanol, or 1540 ppm of acetone, or air 4.5 % RH wetter, or any blend of the three. That is one equation in three unknowns.

*Selectivity*, a response to one vapour only, is rare in a film. The alternative is an *array*: several elements that all respond to everything, each in different proportions. Noses work this way ([Malnic et al. 1999](https://doi.org/10.1016/S0092-8674%2800%2980581-4)), and the first electronic nose copied them ([Persaud & Dodd 1982](https://doi.org/10.1038/299352a0)).

## The response matrix

Stack the readings of $$m$$ elements into a vector:

$$ \mathbf y = S\,\mathbf c + \boldsymbol\varepsilon $$

Entry $$S_{ij}$$ is the response of element $$i$$ per unit of vapour $$j$$, and $$\boldsymbol\varepsilon$$ is noise. The model is a first-order expansion about clean carrier air. Films saturate, vapours compete and yesterday's exposure lingers, so $$S$$ is measured and re-measured, never looked up.

The reference build's array is four films in one plane on a flat carrier.

| Element | Film | Ethanol, per 1000 ppm | Acetone, per 1000 ppm | Water, per 10 % RH |
| --- | --- | --- | --- | --- |
| E1, E2 | [EMIM][NTf₂], 27 µm | 1.0 | 1.3 | 4.4 |
| E3 | [EMIM][BF₄], 27 µm | 1.5 | 1.1 | 13 |
| E4 | [EMIM][NTf₂], 135 µm, read after 30 s | 0.255 | 0.495 | 2.60 |

Entries are percentage changes in conductance. They are placeholders, the values behind the stage B8 synthetic data. No independent source gives them for this arrangement, so stage B8 measures them.

- **E1 and E2 are the redundant pair:** the same row twice.
- **E3 and E4 are the diverse pair.** E3 differs in chemistry: [BF₄]⁻ takes up far more water than [NTf₂]⁻ ([Module 05](05-ionic-liquids-and-materials.md)). E4 differs in time. A film five times thicker fills 25 times more slowly, so 30 s after a step it shows a fraction of its final response that depends on how fast each vapour diffuses.

[![Arrows for the array's response to ethanol, acetone and water in two planes: thin films only, where an ethanol mixture lands on acetone, and with the thick film, where it does not.](../assets/figures/m13-response-directions.svg)](../assets/figures/m13-response-directions.svg)

*Synthetic data. Design values, not measurements. Three arrows in one plane cannot be independent; the thick film lifts them out of it.*

**A biological comparison.** [Singh, Murphy, Balasubramanian & Mainland (2019)](https://doi.org/10.1073/pnas.1813230116) model nonlinear receptor responses through competitive binding. This is a reason to test mixture additivity, not a mechanism to assume for an electrochemical film. Compare measured mixture responses with the sum predicted by the linear model before trusting its inversion.

## Rank and conditioning

To recover $$p$$ concentrations, $$S$$ needs $$p$$ linearly independent columns: rank $$p$$. Counting elements is not enough.

- **E1, E2 and E3 give rank 2** for three vapours. Acetone at 1000 ppm produces the same three readings as 1880 ppm of ethanol arriving in air 1.3 % RH drier. No averaging separates them.
- **E4 raises the rank to 3.** Acetone gives 0.50 % on E4 and the ethanol blend gives 0.13 %.

Rank says whether a mixture can be recovered. Conditioning says how well. Let $$s_1 \ge \dots \ge s_p$$ be the singular values of $$S$$; the condition number is $$\kappa = s_1/s_p$$. With independent noise of standard deviation $$\sigma_y$$ on each element, least squares gives

$$ \hat{\mathbf c} = (S^\mathsf{T} S)^{-1} S^\mathsf{T}\,\mathbf y, \qquad \operatorname{Cov}(\hat{\mathbf c}) = \sigma_y^2\,(S^\mathsf{T} S)^{-1} $$

and the worst-determined blend has standard deviation $$\sigma_y/s_p$$.

**Worked example.** Two elements with rows (2, 0.5) and (0.5, 2), in response units per ppm, read (6.5, 3.5). The determinant is 3.75, the solution is 3 ppm of A and 1 ppm of B, and $$\kappa = 1.7$$. Now take rows (1, 1) and (1, 1.01). The two readings differ by $$0.01\,c_B$$, so 0.01 unit of noise moves $$c_B$$ by 1 ppm, and $$\kappa = 402$$.

[![Bands of mixtures allowed by each of two elements, for a diverse pair and a nearly redundant pair, and condition number against the angle between response patterns.](../assets/figures/m13-conditioning-diversity.svg)](../assets/figures/m13-conditioning-diversity.svg)

*Synthetic data. Each band is the set of mixtures one element's reading allows. For two patterns of equal length at angle $$\theta$$, $$\kappa = \cot(\theta/2)$$.*

The build's matrix has singular values 14.9, 1.32 and 0.17, so $$\kappa = 90$$. With $$\sigma_y = 0.06$$ %, ethanol is recovered to ±320 ppm, acetone to ±170 ppm and humidity to ±0.24 % RH, at one standard deviation. The rank is 3, but only just: timing is weak diversity. Since $$\kappa$$ depends on units, scale each column to the step that matters before comparing designs.

## What the array cannot tell you

**More components than its rank.** A fourth vapour needs a fourth independent pattern.

**Anything outside the linear range.** Check with known mixtures; stage B8 supplies eight.

**That a stranger is present.** Least squares forces an unknown vapour onto the three known columns. Four elements and three unknowns leave one spare dimension, but here it is E1 − E2, which no vapour moves. The array can catch a faulty element; it cannot catch a fourth vapour. A negative estimate is the only hint. A three-class classifier has the same blind spot unless you add the "unknown" rule of [Module 15](15-machine-learning-and-domain-shift.md).

**What it smells like.** The response matrix lives in sensor space. "Fruity" lives in a perceptual space measured on people. A map from one to the other is a separate model with its own test ([Module 18](18-human-machine-alignment.md#representational-similarity-analysis)).

> **Case study · Food quality**
>
> Ripening and spoilage each release a handful of headspace markers into humid air. Whether an array can tell them apart is the rank question of this module, asked of fruit and fish. [Read the case](../applications.md#food): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

## Redundancy and shared error

A twin adds two things, and no rank.

**Precision.** The mean of $$n$$ identical elements whose errors have variance $$\sigma^2$$ and pairwise correlation $$\rho$$ has

$$ \operatorname{Var}(\bar y) = \sigma^2\,\frac{1 + (n-1)\rho}{n} $$

Two independent elements give $$0.71\sigma$$. Four with $$\rho = 0.6$$ give $$0.84\sigma$$, not $$0.50\sigma$$.

**A fault check.** E1 − E2 cancels everything the twins share and exposes what they do not: a bad contact, or a film pulling back from its electrode.

What the twins share is the problem. All four elements sit in one gas stream, at one temperature, behind one switch. A dilution error or a warm afternoon moves them together. This *common-mode* error leaves the twins in perfect agreement, and wrong. Only a different kind of measurement sees it: a humidity and temperature sensor, a reference step, or a diverse element.

**Voting** fails for the same reason. Three independent detectors, each wrong with probability $$p = 0.10$$, give a wrong majority with probability $$3p^2(1-p) + p^3 = 2.8$$ %. Add a shared event that fools all three 5 % of the time, and the vote is wrong $$0.05 + 0.95 \times 0.028 = 7.7$$ % of the time. Voting helps only against errors shown to be independent, by correlations measured across days and conditions. A pair cannot vote at all: when E1 and E2 disagree, the pair does not say which is wrong.

[![Noise of the mean against number of elements for four error correlations, and majority-vote error against the chance of a shared event.](../assets/figures/m13-redundancy-errors.svg)](../assets/figures/m13-redundancy-errors.svg)

*Synthetic data. Both panels are the formulas above with illustrative numbers.*


> **Variants**
>
> - **A third chemistry.** Swap the thick film for [EMIM][OTf] to get a third direction that does not depend on timing.
> - **One film, several settings.** Stepping the potential ([stage B3](../build/b3-choose-the-potential.md)) or the temperature gives several rows of $$S$$ from one element; light does it for framework films on micro-LEDs ([Lee et al. 2025](https://doi.org/10.1038/s41467-025-64602-9)).
> - **Amperometric arrays.** Planar ionic-liquid sensors for several pollutant gases ([Wan et al. 2018](https://doi.org/10.1016/j.snb.2017.08.109)); arrays that run hot ([Jin et al. 2006](https://doi.org/10.1021/ac0608669)).
> - **Count is not rank.** A chip with up to 10,000 addressable nanotube sensors ([Wang et al. 2024](https://doi.org/10.1038/s41928-023-01107-7)) resolves only as many components as it has independent patterns.
{: .variants-box}

> **How to read a claim**
>
> Ask of any array paper: how many independent response patterns, not how many elements? Was humidity varied independently of every vapour? Were mixtures and an untrained vapour tested? Is the correlation between elements' errors reported, and over what time span? Were training and test runs from different days?
{: .claim-box}

## Check yourself

1. Two elements respond (1, 2) and (3, 6) to two vapours. What does the second add?

   <details markdown="1"><summary>Answer</summary>

   The rows are proportional, so the rank is 1. The second element adds precision and a fault check. It adds nothing that separates the vapours.
   </details>

2. E1 reads +2.6 % and E3 reads +2.2 %. Using the table, find the ethanol and acetone levels if humidity is constant. Then give another explanation if it is not, and the reading that settles it.

   <details markdown="1"><summary>Answer</summary>

   Solve $$1.0\,c_\mathrm{e} + 1.3\,c_\mathrm{a} = 2.6$$ and $$1.5\,c_\mathrm{e} + 1.1\,c_\mathrm{a} = 2.2$$: no ethanol, 2000 ppm of acetone. If humidity can change, 3770 ppm of ethanol in air 2.7 % RH drier fits equally well. E4 settles it: 0.99 % for acetone, 0.27 % for the ethanol blend.
   </details>

3. Four identical elements show an error correlation of 0.1 within one hour and 0.7 across days. What is the noise of their mean in each case, and which applies to a week-long deployment?

   <details markdown="1"><summary>Answer</summary>

   $$\sqrt{(1 + 3 \times 0.1)/4} = 0.57\sigma$$ and $$\sqrt{(1 + 3 \times 0.7)/4} = 0.88\sigma$$. The second applies: over a week the shared, slow errors dominate.
   </details>

> **Key papers**
>
> - Persaud & Dodd (1982), [Analysis of discrimination mechanisms in the mammalian olfactory system using a model nose](https://doi.org/10.1038/299352a0), *Nature* 299, 352–355.
> - Hierlemann & Gutierrez-Osuna (2008), [Higher-order chemical sensing](https://doi.org/10.1021/cr068116m), *Chem. Rev.* 108, 563–613.
> - Marco & Gutierrez-Galvez (2012), [Signal and data processing for machine olfaction and chemical sensing: a review](https://doi.org/10.1109/JSEN.2012.2192920), *IEEE Sensors J.* 12, 3189–3214.
> - Jin, Yu, Garcia, Ren & Zeng (2006), [Ionic liquid high-temperature gas sensor array](https://doi.org/10.1021/ac0608669), *Anal. Chem.* 78, 6980–6989.
> - Wan, Yin, Lin, Zeng & Mason (2018), [Miniaturized planar room temperature ionic liquid electrochemical gas sensor for rapid multiple gas pollutants monitoring](https://doi.org/10.1016/j.snb.2017.08.109), *Sens. Actuators B* 255, 638–646.
> - Vergara, Vembu, Ayhan, Ryan, Homer & Huerta (2012), [Chemical gas sensor drift compensation using classifier ensembles](https://doi.org/10.1016/j.snb.2012.01.074), *Sens. Actuators B* 166–167, 320–329.
{: .key-papers}
