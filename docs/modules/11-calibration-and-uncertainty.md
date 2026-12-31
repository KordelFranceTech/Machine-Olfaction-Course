---
layout: course
title: "Calibration and uncertainty"
section: modules
kicker: "Module 11 · Part 3: the instrument"
meta: "Graduate · about 4 hours · needs Modules 06 and 10"
math: true
description: "Learn to prepare standards whose values you can defend, fit and invert a calibration with its uncertainty, compute a critical value and a detection limit from blanks, and explain why a…"
---

**After this module you can** prepare standards whose values you can defend, fit and invert a calibration with its uncertainty, compute a critical value and a detection limit from blanks, and explain why a t-test between two concentrations gives neither.

> **Path A · Scentience ODK (recommended)**
>
> At [O3](../odk-track.md#o3), report repeatability and recovery in the exported channel’s documented units. A concentration calibration or detection limit needs independently established concentrations at the sensor, blanks, repeated low levels and a held-out day. Liquid injected into a box gives a nominal preparation estimate, not a verified gas concentration. If suitable reference equipment is unavailable, use [Lab 04’s synthetic data](../labs/04-calibration-and-uncertainty.md) for calibration and keep your ODK result as a repeatability study.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B7](../build/b7-calibration.md) calibrates oxygen by amperometry and ethanol by impedance: twenty blanks, fifteen calibration readings and twenty low-level replicates on day 1, then fresh standards on day 2. Every reading is paired with its own zero. The synthetic data give detection limits near 0.12 % oxygen and 210 ppm ethanol.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Reference values and blanks

When we say we have measured the concentration of oxygen, what we have actually observed is a current. We infer the concentration through a calibration that depends on the quality of our standards. A value is *traceable* when we can document each comparison in that chain and its uncertainty.

| Standard in the build | Chain | Weakest link |
| --- | --- | --- |
| Oxygen, 0.1–21 % | Dry air (21 % oxygen) blended into nitrogen through two flow meters | The meters |
| Ethanol, 250–4,000 ppm | Saturated headspace at a measured temperature, diluted with dry air | Temperature: vapour pressure rises 5.8 % per kelvin |

For air at flow $$Q_a$$ blended into nitrogen at flow $$Q_n$$, the air fraction is $$x = Q_a/(Q_a + Q_n)$$. If each flow has relative standard uncertainty $$u_Q$$,

$$ \frac{u(x)}{x} = (1 - x)\,\sqrt{2}\,u_Q $$

Two meters good to 2 % give 5 % oxygen ($$x = 0.24$$) to 2.2 % of its value. Ethanol at 25 °C has a vapour pressure of 7.87 kPa ([NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Mask=4)), so saturated headspace is 7.8 % by volume before dilution.

To obtain a *blank* we repeat the entire measurement without the analyte, preserving the path, flow, humidity, and timing. Blanks establish our zero, and their scatter governs detection. We need independent blanks. Twenty separate exposures qualify, whereas twenty successive readings from one exposure share its drift.

## The calibration function

The simplest model is a line,

$$ y = b + s\,c + \varepsilon $$

with response $$y$$, offset $$b$$, sensitivity $$s$$ and concentration $$c$$. Measure at least five levels across the range, in replicate and in random order. Fit by least squares, then look at the residuals before anything else.

[![Left: fifteen oxygen readings on a straight calibration line. Right: residuals of the fit with the confidence band of the line and the wider band for one new reading.](../assets/figures/m11-calibration-band.svg)](../assets/figures/m11-calibration-band.svg)

*Synthetic data. An R² of 0.99996 hides what the residuals show: scatter grows with level.*

An unknown measured $$m$$ times, with mean reading $$y_0$$, inverts to $$\hat c = (y_0 - b)/s$$ with standard uncertainty

$$ u(\hat c) = \frac{s_y}{s}\sqrt{\frac{1}{m} + \frac{1}{n} + \frac{(\hat c - \bar c)^2}{\sum_i (c_i - \bar c)^2}} $$

where $$s_y$$ is the residual standard deviation of the $$n$$ calibration points and $$\bar c$$ their mean level ([NIST/SEMATECH handbook](https://www.itl.nist.gov/div898/handbook/mpc/section3/mpc365.htm)). The first term is the unknown's own noise. The other two belong to the line and are smallest at the centre of the range. The expression already includes the correlation between slope and intercept.

It fails where scatter changes with level (weight the fit), where the slope approaches zero, and outside the calibrated range.

## Detection limit

A detection decision can be wrong in two ways. We can report a compound in a blank or miss it when it is present ([Currie 1968](https://doi.org/10.1021/ac60259a007); [Currie 1995](https://doi.org/10.1351/pac199567101699)).

[![Two normal curves, blanks and samples at the detection limit, separated by a critical value; the tails on the wrong side of it are the false-positive and false-negative rates.](../assets/figures/m11-detection-limit.svg)](../assets/figures/m11-detection-limit.svg)

- The **critical value** $$L_C$$ is the net reading above which you report "detected". It is set by the fraction $$\alpha$$ of blanks you accept calling detections.
- The **detection limit** $$L_D$$ is the true level that you then detect with probability $$1 - \beta$$.

For normal readings of constant standard deviation $$\sigma_0$$ and $$\alpha = \beta = 0.05$$,

$$ L_C = 1.645\,\sigma_0, \qquad L_D = 3.29\,\sigma_0 $$

in signal units; divide by $$s$$ for concentration. This is the origin of "3.3 σ over slope", and these are its assumptions.

A sample at $$L_C$$ is detected half the time. Likewise a threshold at 3 σ₀, which lets through 0.135 % of blanks, needs a true level of $$(3 + 1.645)\,\sigma_0 = 4.6\,\sigma_0$$ before 95 % of samples pass it.

When $$\sigma_0$$ is estimated from $$n$$ blanks with mean $$\bar y_B$$ and standard deviation $$s_B$$, Student's $$t$$ replaces 1.645:

$$ y_C = \bar y_B + t_{0.95,\,n-1}\; s_B \sqrt{1 + \tfrac{1}{n}}, \qquad c_D \approx \frac{2\,(y_C - \bar y_B)}{s} $$

With 20 blanks, $$t = 1.729$$ and $$c_D = 3.5\,s_B/s$$.

Then measure replicates of a standard prepared near $$c_D$$. They test two assumptions at once: that scatter there equals the blank's, and that about 19 in 20 are detected. Take $$\sigma_0$$ from blanks or low-level replicates, never from the residuals of the whole line, which the high levels dominate.

The *quantification limit*, by convention $$10\,\sigma_0/s$$, is the level at which the relative standard deviation falls to 10 %. Where the calibration is curved, as in semiconductor gas sensors, [Burgués, Jiménez-Soto & Marco (2018)](https://doi.org/10.1016/j.aca.2018.01.062) estimate the detection limit through a linearised calibration model.

## Two concentrations and a t-test

Suppose I compare a blank with one low concentration using a t-test and obtain $$p < 0.05$$. Can I report that concentration as my detection limit, as is often done? Consider a synthetic sensor with a standard deviation of $$\sigma_0 = 60$$ ppm for individual readings, giving us $$L_C = 99$$ ppm and $$L_D = 197$$ ppm.

[![Left: thirty blank readings and thirty readings at 50 ppm overlap, most below the critical value. Right: the smallest level a t-test calls significant falls with the number of readings; the detection limit stays fixed.](../assets/figures/m11-two-concentration-fallacy.svg)](../assets/figures/m11-two-concentration-fallacy.svg)

*Synthetic data. Thirty readings at 50 ppm differ from thirty blanks with p = 0.0004. Only 6 of those 30 readings would have been called detections.*

| A t-test asks | A detection limit asks |
| --- | --- |
| Do two *means* differ? | Will *one reading* cross a threshold? |
| Against a standard error $$\sigma_0\sqrt{2/n}$$, which shrinks with $$n$$ | Against $$\sigma_0$$, which does not |
| About false positives only | About false positives and misses |
| About the levels you happened to test | For the level that meets the criterion |

The smallest significant difference is about $$t\,\sigma_0\sqrt{2/n}$$, or 136 ppm with three readings per level, 31 ppm with thirty, and 17 ppm with a hundred. I appear to have improved my sensor simply by taking more readings. Yet a single reading at 50 ppm still exceeds $$L_C$$ only 21 % of the time.

Of course, we may intend to base each decision on the mean of $$m$$ readings. In that case we must say so and use $$\sigma_0/\sqrt{m}$$ throughout, a distinction the shortcut overlooks.

**Calibration on a moving platform.** [France, Daescu, Paul & Prasad (2025)](https://arxiv.org/abs/2506.04539) study olfactory/inertial calibration and drift compensation with a robot-arm setup. Separate chemical calibration, coordinate registration and timing: evidence for one does not establish the other two. Use the paper to audit the assumptions behind a moving-sensor experiment.

> **Case study · Fixed sensor networks**
>
> Nodes at surveyed positions must warn of a release and show where it is heading. One unit that has drifted since calibration spoils both answers, so the nodes have to check each other. [Read the case](../applications.md#industrial-networks): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

> **Did you know?**
>
> [![One point with an error bar on an axis of methane in parts per billion by volume: 0.69, with a 95 percent interval from 0.44 to 0.94.](../assets/figures/fact-mars-methane.svg){: .fact-art}](../assets/figures/fact-mars-methane.svg)
>
> The Curiosity rover's tunable laser spectrometer measured the background methane on Mars at 0.69 ± 0.25 parts per billion by volume (95 % confidence interval). The interval is part of the result, and the next section builds one for a single oxygen reading.
>
> Source: [Webster et al. 2015](https://doi.org/10.1126/science.1261713), *Science*.
> {: .fact-source}
{: .fact-box}

## An uncertainty budget

List every input. Give each a standard uncertainty, convert it to concentration, combine in quadrature, and multiply by $$k = 2$$ for the expanded uncertainty $$U$$ ([JCGM 100:2008](https://doi.org/10.59161/JCGM100-2008E)). For one oxygen reading near 10 % in the stage B7 data:

| Input | Standard uncertainty | Contribution (% oxygen) |
| --- | --- | --- |
| Repeatability of one reading | $$s_y$$ = 0.061 µA | 0.048 |
| Calibration line at 10 % | from the expression above | 0.012 |
| Standards: two 2 % flow meters | 1.5 % of the value | 0.148 |
| Sensitivity from day to day | 6 % shift found on day 2, taken as $$\pm 6\,\%/\sqrt{3}$$ | 0.36 |
| **Combined** | | **0.39** |

Report 10.0 ± 0.8 % oxygen ($$k = 2$$), in dry gas.

Had we confined our measurements to day 1, we would have missed the largest source of uncertainty. Only a calibration check on another day revealed it. Averaging reduces the first row alone. Our result applies to dry gas because humidity changes the current, as stage B3 showed, and our budget makes no allowance for it.

[![Left: bars of the four standard uncertainties in the budget, 0.048, 0.012, 0.148 and 0.36 percent oxygen, and the combined 0.39. Right: their shares of the combined variance, 84 percent of it from the day-to-day term.](../assets/figures/m11-uncertainty-budget.svg)](../assets/figures/m11-uncertainty-budget.svg)

*Calculated from the table. Squares add, so the day-to-day term supplies 84 % of the variance and the repeatability of one reading 1.5 %.*

Drift over weeks and months is well documented in gas-sensor arrays ([Vergara et al. 2012](https://doi.org/10.1016/j.snb.2012.01.074); [Dennler et al. 2022](https://doi.org/10.1016/j.snb.2022.131668)). We could check the offset with a blank every day and still miss a change in slope. To check the slope we need a standard with a nonzero concentration.


> **Variants**
>
> - **Weighted fit.** When scatter grows with level, weight each point by the inverse of its variance.
> - **Limits from the line.** Decision and detection limits can also be read from the confidence band of the calibration ([Hubaux & Vos 1970](https://doi.org/10.1021/ac60290a013)).
> - **Decisions in a stream.** A threshold applied to every reading is tested thousands of times an hour. Specify false alarms per hour, not per reading.
{: .variants-box}

> **How to read a claim**
>
> For any reported detection limit, ask: How many blanks, and were they separate exposures? Which α and β? Was the scatter measured at zero, or taken from residuals at high levels? Was a standard near the limit measured, and how often was it detected? In dry gas or humid air? On more than one day? A limit extrapolated from a slope, with no blank distribution behind it, is a guess.
{: .claim-box}

## Check yourself

1. Blanks have a standard deviation of 0.20 nA and the slope is 0.10 nA/ppb. A colleague sets the threshold at three standard deviations and reports $$3\sigma_0/s = 6$$ ppb as the detection limit. What fraction of 6 ppb samples is detected, and what level is detected 95 % of the time?

   <details markdown="1"><summary>Answer</summary>

   Half: the mean reading of a 6 ppb sample sits exactly on the threshold. For 95 % the mean must lie another 1.645 σ₀ higher: $$4.645 \times 0.20/0.10 = 9.3$$ ppb.
   </details>

2. That threshold lets through 0.135 % of blank readings. What is the chance of at least one false alarm in 1,000 independent readings?

   <details markdown="1"><summary>Answer</summary>

   $$1 - (1 - 0.00135)^{1000} = 0.74$$. Real readings are correlated, so this is not a field prediction, but a rate per reading and a rate per hour are plainly different specifications.
   </details>

3. In the budget above you average nine readings instead of one. What is the combined uncertainty now?

   <details markdown="1"><summary>Answer</summary>

   Repeatability falls to $$0.048/3 = 0.016$$. The total is $$\sqrt{0.016^2 + 0.012^2 + 0.148^2 + 0.36^2} = 0.39$$ % oxygen, unchanged. Better standards and a span check each session would help; more readings would not.
   </details>

> **Key papers**
>
> - Currie (1968), [Limits for qualitative detection and quantitative determination: application to radiochemistry](https://doi.org/10.1021/ac60259a007), *Anal. Chem.* 40, 586–593.
> - Currie (1995), [Nomenclature in evaluation of analytical methods including detection and quantification capabilities (IUPAC Recommendations 1995)](https://doi.org/10.1351/pac199567101699), *Pure Appl. Chem.* 67, 1699–1723.
> - Hubaux & Vos (1970), [Decision and detection limits for calibration curves](https://doi.org/10.1021/ac60290a013), *Anal. Chem.* 42, 849–855.
> - Burgués, Jiménez-Soto & Marco (2018), [Estimation of the limit of detection in semiconductor gas sensors through linearized calibration models](https://doi.org/10.1016/j.aca.2018.01.062), *Anal. Chim. Acta* 1013, 13–25.
> - JCGM (2008), [Evaluation of measurement data: guide to the expression of uncertainty in measurement](https://doi.org/10.59161/JCGM100-2008E), JCGM 100:2008.
> - Dennler et al. (2022), [Drift in a popular metal oxide sensor dataset reveals limitations for gas classification benchmarks](https://doi.org/10.1016/j.snb.2022.131668), *Sens. Actuators B* 361, 131668.
> - France, Daescu, Paul & Prasad (2025), [Olfactory Inertial Odometry: Sensor Calibration and Drift Compensation](https://arxiv.org/abs/2506.04539), IEEE INERTIAL 2025; author manuscript on arXiv.
{: .key-papers}
