---
layout: course
title: "Units and measurement"
section: labs
kicker: "Lab 01 · goes with stage B0"
meta: "About 2 hours · needs Modules 01 to 03"
math: true
description: "Lab 1: count the oxygen molecules that reach a sensing film each second, predict the current they give, and find which input limits how far the prediction can be trusted."
---

**Question.** Air is 21 % oxygen. How many oxygen molecules reach the film each second, what current should they give, and which input decides how far that prediction can be trusted?

> **Path A · ODK application · O1 · units and exported fields**
>
> Inspect one app export using the [ODK data guide](../odk-data.md). List the compound labels and their documented units beside temperature and relative humidity. Redo Task 1 only for a channel whose amount-fraction unit is confirmed; use an independently measured pressure, or label 101.325 kPa as an assumption. Pressure is not required to be present in an ODK record. **Hand in:** the field map, a unit conversion and the effect of the assumed pressure. Continue at [O1](../odk-track.md#o1).
{: .odk-box}

[![Four rates of oxygen in moles per second on a logarithmic axis: striking the film surface, delivered by a flow of 100 mL/min, able to cross 1 mm of still gas, and consumed at the electrode.](../assets/figures/lab01-supply-and-demand.svg)](../assets/figures/lab01-supply-and-demand.svg)

*Calculated from design values, not measured. Supply exceeds demand by four to eight orders of magnitude, so the film sets the current and the sample leaves almost untouched.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab01-units-and-measurement.ipynb`](../assets/notebooks/lab01-units-and-measurement.ipynb). It uses numpy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab01_units_and_measurement.py`. {% include colab-badge.html notebook="lab01-units-and-measurement.ipynb" %}
- [`b0-inputs.csv`](../assets/data/build/b0-inputs.csv): the design values of [stage B0](../build/b0-model-and-parts.md), each with a range. The ranges are judgements, not measurements.
- Three relations from [Module 01](../modules/01-molecules-and-measurement.md) and [Module 03](../modules/03-transport-and-partitioning.md):

$$ c_g = \frac{xP}{RT}, \qquad K = \frac{c_\mathrm{film}}{c_g}, \qquad i_\mathrm{ss} = \frac{nFADKc_g}{L} $$

The notebook runs as it stands. Lines marked `# TASK` are the ones you change.

## Tasks

1. **Convert.** Take oxygen at 21 %, carbon dioxide at 5 %, water at 50 % relative humidity, and ethanol, acetone and isopropanol at 100 ppm, all at 25 °C and 101.325 kPa. Give each as a partial pressure, in mol/m³, in mg/m³ and in molecules per cm³. Then find what an oxygen sensor calibrated at sea level reads in air at 84 kPa. *Hand in* the table and the reading.
2. **Wet and dry.** Dry air is humidified at constant pressure, first to 75 % relative humidity at 25 °C, then to 90 % at 34 °C. *Hand in* the oxygen fraction in each case.
3. **Count arrivals.** For oxygen in air over the film, compute four rates in mol/s: molecules striking the 37 mm² surface, $$c_g\bar v/4$$ with mean speed $$\bar v = \sqrt{8RT/\pi M}$$; the most that can diffuse across 1 mm of still gas; the amount delivered at 100 mL/min; and the amount the electrode consumes, $$i_\mathrm{ss}/nF$$. *Hand in* the four rates on one logarithmic chart, and the flow at which the electrode would consume 1 % of what is delivered.
4. **Predict.** From `b0-inputs.csv` compute the film thickness, $$K$$, the oxygen concentration at the top of the film, the plateau current, the slope in µA per percent of oxygen, and $$L^2/D$$. Then enter the thickness in micrometres instead of metres and see what comes out. *Hand in* the six numbers and one assertion that would catch the slip.
5. **Rank the inputs.** The model is a product of powers. Turn each 95 % range into a standard deviation of the logarithm, add the variances, and check the result by Monte Carlo. *Hand in* each input's share of the variance, the 90 % interval of the prediction, and a decision: is it worth more to measure the solubility to 20 % or the film volume to 2 %?

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** A fraction fixes the partial pressure only once the total pressure is given, and the concentration only once the temperature is given too.

| Gas | Partial pressure | mol/m³ | mg/m³ |
| --- | --- | --- | --- |
| Oxygen, 21 % | 21.3 kPa | 8.58 | 2.75 × 10⁵ |
| Carbon dioxide, 5 % | 5.07 kPa | 2.04 | 9.0 × 10⁴ |
| Water, 50 % relative humidity (1.6 %) | 1.58 kPa | 0.64 | 1.15 × 10⁴ |
| Ethanol, 100 ppm | 10.1 Pa | 4.09 × 10⁻³ | 188 |
| Acetone, 100 ppm | 10.1 Pa | 4.09 × 10⁻³ | 237 |
| Isopropanol, 100 ppm | 10.1 Pa | 4.09 × 10⁻³ | 246 |

Oxygen in air is 5.2 × 10¹⁸ molecules per cm³; ethanol at 100 ppm is 2.5 × 10¹⁵. At 84 kPa the sea-level calibration reads 17.4 %, although the air is still 21 % oxygen.

**Task 2.** Water takes 2.3 % of the mixture in the first case and 4.7 % in the second, so oxygen falls to 20.5 % and 20.0 %. Dilution costs 2 to 5 % of the oxygen signal. Stage B3 finds a much larger change in humid air, and of the opposite sign: the humidity problem is chemistry, not arithmetic.

**Task 3.**

| Rate | mol/s |
| --- | --- |
| Striking the film surface | 3.5 × 10⁻² |
| Delivered by 100 mL/min | 1.4 × 10⁻⁵ |
| Able to cross 1 mm of still gas | 2.2 × 10⁻⁶ |
| Consumed at the electrode | 2.8 × 10⁻¹⁰ |

Supply exceeds demand by four to eight orders of magnitude. The film sets the current, and the sample leaves almost untouched. The consumed fraction is $$ADK/(LQ) = 2\times10^{-5}$$ at every concentration. It reaches 1 % only below 0.2 mL/min, and only there would the current depend on the pump.

**Task 4.** 27 µm; $$K = 0.095$$; 0.82 mol/m³; 27 µA; 1.28 µA per percent; 1.0 s. With the thickness in micrometres the model returns 27 pA, a million times too small, and gives no warning. An assertion that the thickness lies between 1 µm and 1 mm catches it.

**Task 5.** Solubility carries 72 % of the variance and the diffusion coefficient 25 %. Area, volume, well area and pressure share the remaining 3 %. The 90 % interval is 14 to 53 µA, a factor of two either way, and the Monte Carlo agrees. Measuring the solubility to 20 % narrows the interval to 18 to 40 µA. Measuring the volume to 2 % changes nothing you can see. The prediction deserves two significant figures at most.

[![The 90 % interval of the predicted oxygen current in three cases: as filed, with the solubility measured to within 20 %, and with the film volume measured to within 2 %.](../assets/figures/lab01-what-to-measure.svg)](../assets/figures/lab01-what-to-measure.svg)

*Calculated from design values, not measured. Measuring the solubility narrows the prediction from 14–53 µA to 18–40 µA. Measuring the volume changes nothing you can see.*

</details>

> **In the build**
>
> [Stage B0](../build/b0-model-and-parts.md) files this prediction and its interval before anything is bought, and uses it to choose the film volume and the 100 µA range. [Stage B3](../build/b3-choose-the-potential.md) measures the plateau in dry air and closes the factor-of-two test. From then on the measured product $$DK$$ replaces the two inputs that carry 97 % of the variance.
{: .build-box}

## Going further

- **Other partition coefficients.** Take Henry's law constants for ethanol, acetone and isopropanol in water from [Sander (2023)](https://doi.org/10.5194/acp-23-10901-2023), convert each to $$K = H^{cp}RT$$, and compare with 0.095 for oxygen in the film. State the convention of every constant you copy.
- **Charge is not a count.** In [`b3-oxygen-steps.csv`](../assets/data/build/b3-oxygen-steps.csv) (synthetic), integrate the current over the 21 % step and divide by $$F$$ times the oxygen delivered in that minute at 100 mL/min. Compare with the fraction from Task 3, then repeat without subtracting the baseline.
