---
layout: course
title: "Problem set"
kicker: "Assessments · Twenty-four problems across the five parts"
meta: "State units and assumptions · equations and constants are in the mathematics reference"
math: true
description: "These problems use the public reference build and stated hypothetical cases; their numerical values are not ODK specifications. The practical ODK work is assessed in the ODK portfolio."
---

These problems use the public reference build and stated hypothetical cases; their numerical values are not ODK specifications. The practical ODK work is assessed in the [ODK portfolio](index.md#odk-evidence). Every number comes from the module or stage named after the problem; invented values are marked. Take 25 °C and 101.325 kPa unless told otherwise. The [mathematics reference](../math-reference.md) lists the equations. Attempt each problem before you open the [solutions](solutions.md).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Part 1 · Foundations
{: #part-1}

**1 · Amounts.** Ethanol headspace (46.07 g/mol) is diluted to 2,000 ppm at 22 °C and 98.0 kPa. (a) Find its partial pressure, amount concentration and mass concentration. (b) The room warms to 30 °C at the same pressure. Which of the three change, and by how much? (c) *Paper calculation only.* Suppose 30 µL of liquid ethanol (0.789 g/mL) evaporates completely into 25 L of gas at 22 °C and 98.0 kPa, with no wall loss. What nominal amount fraction follows? Why does this calculation alone neither establish the concentration at an ODK nor validate its response? ([Module 01](../modules/01-molecules-and-measurement.md))

**2 · Potential.** A fast one-electron oxygen wave has $$E_{1/2} = -1.00$$ V. (a) By how much does an equilibrium potential move when $$a_\mathrm{Ox}/a_\mathrm{Red}$$ rises from 1 to 50? (b) What fraction of the plateau flows at −1.10 V and at −1.15 V? (c) The reference drifts by 10 mV. By what percentage of the plateau does the current change at −1.10 V, and at the half-wave? ([Module 02](../modules/02-thermodynamics-and-redox.md))

**3 · Partition and steady current.** *Invented liquid.* A candidate liquid dissolves 2.6 mol/m³ of oxygen under one atmosphere of oxygen, with $$D = 4.0\times10^{-10}$$ m²/s. (a) Find $$H^{cp}$$ and $$K$$. (b) Predict the plateau in air for a 27 µm film on the 12.6 mm² disc, with one electron per molecule. (c) Find $$t_{90}$$ by amperometry. (d) Compare both with [EMIM][NTf₂]. Which input of the reference prediction is least certain? ([Module 03](../modules/03-transport-and-partitioning.md), [stage B0](../build/b0-model-and-parts.md))

**4 · Two clocks.** A 2 µL film in the 37 mm² well is read by impedance for a vapour with $$D = 3\times10^{-10}$$ m²/s. The gas reaches it through the 5 mL dryer at 100 mL/min. (a) Find $$t_{90}$$ of the film alone and of the dryer alone. (b) On bypass the largest volume is the 0.5 mL filter housing. Find its $$t_{90}$$. (c) Why is the response time of the chain not the sum of the 90 % times? ([Module 03](../modules/03-transport-and-partitioning.md), [Module 07](../modules/07-sampling-and-fluidics.md))

[![A block diagram for Problem 4: a vapour step passes a 0.5 mL filter housing, a 5 mL dryer or its bypass, and a flow cell holding a film on a chip, drawn by a pump at 100 mL/min. One clock is marked on the gas path and one on the film.](../assets/figures/ps-two-clocks.svg)](../assets/figures/ps-two-clocks.svg)

*The scene for Problem 4. The gas path and the film each delay the reading; the problem asks for both delays and for how they combine.*

## Part 2 · The sensing element
{: #part-2}

**5 · Charging current.** In a nitrogen blank at 0.05 V/s the forward and return sweeps lie 0.15 µA apart. (a) Find the capacitance. (b) How far apart are the sweeps at 0.5 V/s? (c) In 2 % oxygen a thin film shows a plateau. Using the stage B3 slope of 1.28 µA per percent, how large is it at 0.05 V/s and at 0.5 V/s? Say how sweep rate separates the two currents. ([Module 04](../modules/04-electrode-interfaces.md))

**6 · Cell constant.** Filled with 0.01 mol/L potassium chloride (0.1413 S/m), a chip reads 61.2 Ω after contacts are subtracted. (a) Find the cell constant. (b) Predict the film resistance under [EMIM][NTf₂] (0.91 S/m) and under [EMIM][BF₄] (1.55 S/m). (c) A fit to the [EMIM][NTf₂] film returns $$R_s = 11.9$$ Ω, of which 2.1 Ω is contacts. Does the film pass the stage B2 check? (d) Find the ohmic drop at 30 µA. ([Module 04](../modules/04-electrode-interfaces.md), [stage B2](../build/b2-electrode-and-film.md))

**7 · Thickness series.** Load the synthetic file [`b2-humidity-step.csv`](../assets/data/build/b2-humidity-step.csv). For each of the four films find the $$t_{90}$$ of the fall in series resistance. Fit $$\log t_{90}$$ against $$\log L$$. Does the slope pass stage B2? What diffusion coefficient for water in the film do the four values give? ([stage B2](../build/b2-electrode-and-film.md))

**8 · Constant-phase element.** The good film of stage B2 fits $$Z = R_s + 1/(Q(j\omega)^{\alpha})$$ with $$R_s = 11.1$$ Ω, $$Q = 4.5\times10^{-7}$$ S·s<sup>0.9</sup> and $$\alpha = 0.90$$. (a) Find the magnitude and phase at 1 Hz. Does the film pass the −75° check? (b) At what frequency has the element fallen to $$R_s$$? (c) Find $$\lvert Z\rvert$$ at 100 kHz. Why is that not the film resistance? ([Module 06](../modules/06-electrochemical-methods.md))

[![Left: a side view of an ionic-liquid film on a chip with two gold electrodes. Right: the series circuit a fit returns, with a resistance for contacts and leads, a resistance for the film and a constant-phase element for the charged layers at the gold. Below: a frequency ruler from 1 Hz to 100 kHz marking the three frequencies of Problem 8.](../assets/figures/ps-film-circuit.svg)](../assets/figures/ps-film-circuit.svg)

*The scene for Problems 6, 8 and 10. A fit returns circuit elements, not parts of the chip: the series resistance holds the contacts and the film together.*

**9 · Operating potential.** In the synthetic data of stage B3 the half-wave is at −1.00 V in dry air and −0.90 V in humid air. The humid trace has fallen 1 µA below its plateau at −1.43 V. (a) Apply the two 150 mV rules. (b) At the chosen potential the slope is 1.28 µA per percent, and single blank samples scatter by 0.10 µA once drift is removed. Find the critical value and the detection limit in percent oxygen. (c) Humid air reads 40 µA where dry air reads 27 µA. What does an uncompensated instrument report in humid air? ([Module 06](../modules/06-electrochemical-methods.md), [Module 11](../modules/11-calibration-and-uncertainty.md))

**10 · Mechanism versus fit.** A spectrum fits a series resistance and a constant-phase element with residuals under 1 %. After an ethanol step, $$Q$$ is 8 % higher. A student concludes that ethanol adsorbs on the gold. Give three other explanations. Design controls that separate them. Say what a two-terminal spectrum can never tell you. ([Module 04](../modules/04-electrode-interfaces.md), [Module 06](../modules/06-electrochemical-methods.md))

## Part 3 · The instrument
{: #part-3}

**11 · Flow.** The inlet tube is replaced by 0.50 m of 1.5 mm bore PTFE, at 100 mL/min. For air take 1.18 kg/m³ and $$1.85\times10^{-5}$$ Pa·s. (a) Find the mean speed, Reynolds number, volume, transit time and pressure drop. (b) Compare the pressure drop and the wall delay with the 2 mm, 0.20 m tube of Module 07. ([Module 07](../modules/07-sampling-and-fluidics.md))

**12 · Condensation.** Simulated breath at 33 °C and 80 % relative humidity enters tubing at 24 °C. (a) Find the water partial pressure, the mole fraction of water and the dew point. (b) Does water condense? (c) What dilution with dry gas brings the dew point down to 20 °C, and what does it cost? ([Module 08](../modules/08-humidity-filtration-and-conditioning.md))

**13 · Recovery and storage.** For ethanol the filter's recovery is 0.97 and the dryer's is 0.80, each with a relative standard uncertainty of 3 %. (a) Find the recovery through both, and its uncertainty if the two errors are independent. (b) Both were measured against one humidity reading, so their errors move together. What is the uncertainty now? (c) A stored sample loses the vapour at 0.02 per hour. How long can it wait if 95 % must remain? What is left after eight hours? ([Module 08](../modules/08-humidity-filtration-and-conditioning.md), [Module 09](../modules/09-sample-storage-and-modularity.md))

**14 · Readout.** The oxygen current reaches 40 µA in humid air. The amplifier output can swing 1 V, and a 16-bit converter spans 2.5 V. (a) Choose $$R_f$$ from 10 kΩ, 100 kΩ and 1 MΩ. (b) What is one code worth in current and in percent oxygen? (c) In a 5 Hz bandwidth, compare the thermal noise of $$R_f$$, the shot noise of 27 µA and the noise of the converter's step. Which limits resolution? (d) Someone fits 100 kΩ. What must the firmware do? ([Module 10](../modules/10-electronics-and-embedded-systems.md))

[![Seven blocks in a row, from a sample of simulated breath through the inlet tube, filter, dryer and flow cell to the amplifier and converter, with brackets showing which of Problems 11 to 14 covers which block.](../assets/figures/ps-part3-chain.svg)](../assets/figures/ps-part3-chain.svg)

*Problems 11 to 14 in one picture. Each takes one link of the path from the sample to a stored number.*

## Part 4 · Signals to meaning
{: #part-4}

**15 · Predictive value.** A test has sensitivity 0.95 and specificity 0.90. (a) Find the positive predictive value at a prevalence of 1 % and of 20 %. (b) A nitric oxide reading has a standard uncertainty of 5 ppb. A person's true value is 30 ppb. How often is the reading below the 25 ppb cut point? What uncertainty keeps that under 5 %? ([Module 12](../modules/12-breath-sensing-and-clinical-evidence.md))

**16 · Array.** Module 13 gives the response matrix: E1 and E2 (1.0, 1.3, 4.4), E3 (1.5, 1.1, 13), E4 (0.255, 0.495, 2.60), in percent per 1,000 ppm of ethanol, per 1,000 ppm of acetone and per 10 % relative humidity. (a) The four elements read 3.47, 3.47, 6.70 and 1.41 %. Find the three unknowns. (b) Find the singular values and the condition number. (c) Remove E4. What is the rank, and what is lost? (d) Four identical elements each have a standard deviation of 2 units and a pairwise correlation of 0.5. Find the standard deviation of their mean. What would independent elements give? ([Module 13](../modules/13-arrays-and-selectivity.md))

**17 · Leakage.** Stage B8 records 29 runs on each of six days. A student splits the 174 runs at random and reports 99 % accuracy. (a) What does that number test? (b) Give the split for "works on a new day" and for "works on a new cartridge". (c) Name three steps that must be fitted on training data only. (d) A grouped test gets 5 of 5 held-out exposures right. How low could the true accuracy be, at 95 % confidence? ([Module 15](../modules/15-machine-learning-and-domain-shift.md), [stage B8](../build/b8-four-element-array.md))

## Part 5 · Olfaction for robots
{: #part-5}

**18 · Smear and speed.** A robot drives at 0.2 m/s with the 27 µm film, $$t_{90} = 2.5$$ s, through a plume of half-width 0.3 m. (a) Find the smear. (b) What speed keeps the smear to half the half-width? (c) What film thickness and dose would allow 0.2 m/s at that smear? What happens to the steady current? (d) A filament 4 cm wide passes in a 0.5 m/s wind. How long is the whiff, and what fraction of its height does the 27 µm film report? The film's impulse response peaks at $$1.85\,D/L^2$$, with $$D = 3\times10^{-10}$$ m²/s. ([Module 16](../modules/16-olfaction-and-active-sampling.md), [Module 17](../modules/17-navigation-by-scent.md))

> **Did you know?**
>
> [![Two traces against time: an odour reaches the left nostril 50 ms before the right.](../assets/figures/fact-stereo-smell.svg){: .fact-art}](../assets/figures/fact-stereo-smell.svg)
>
> Rats smell in stereo. They locate which side an odour comes from in one or two sniffs, using differences between the two nostrils in intensity and in timing as short as 50 ms. Problem 18 asks how much of a brief whiff a slow film can report.
>
> Source: [Rajan, Clement & Bhalla 2006](https://doi.org/10.1126/science.1122096), *Science*.
> {: .fact-source}
{: .fact-box}

**19 · A map by hand.** *Invented readings.* A robot on a line reads 120, 480 and 60 ppm at $$x = 0.0$$, 0.5 and 1.5 m. Use Kernel DM+V with $$\sigma = 0.4$$ m and $$\sigma_\Omega = 1.0$$. (a) Find the weights, $$\Omega$$, $$\alpha$$ and the map value at $$x = 0.6$$ m. (b) Repeat at $$x = 3.0$$ m. (c) Say in one sentence what $$\alpha$$ did. ([Module 17](../modules/17-navigation-by-scent.md))

**20 · Panel ceiling.** Raters on a panel correlate pairwise at 0.25. (a) Find the ceiling for a panel of 8 and for a panel of 20. (b) How well would two separate panels of 8 agree? (c) How many raters does a ceiling of 0.95 need? ([Module 18](../modules/18-human-machine-alignment.md))

**21 · Representational similarity.** *Invented data.* Four stimuli: ethanol (E), isopropanol (I), acetone (A) and an ethanol–acetone mixture (M).

| Pair | EI | EA | EM | IA | IM | AM |
| --- | --- | --- | --- | --- | --- | --- |
| Array distance | 0.14 | 0.29 | 0.15 | 0.20 | 0.11 | 0.16 |
| Panel dissimilarity | 0.30 | 0.80 | 0.45 | 0.70 | 0.50 | 0.40 |

(a) Check the EA entry of the array: scale the ethanol and acetone columns of Problem 16 to unit length and find their distance. (b) Rank each row and find the Spearman correlation. (c) Relabel the stimuli of one matrix in all 24 ways and rescore. Two relabellings, the true one included, score at least as high. What is the p-value? What is the smallest that any test on four stimuli can give? (d) Split-half correlations are 0.85 for the array and 0.70 for the panel. Find the ceiling. (e) What does the score show? ([Module 18](../modules/18-human-machine-alignment.md))

**22 · A belief update.** A camera gives three candidate sources with priors 0.6, 0.3 and 0.1 for A, B and C. The robot records a hit. A is 1.0 m straight upwind of it. B is 3.0 m upwind and 0.5 m to the side. C is downwind. Use the hit model of Module 19 with its parameters. (a) Find the three likelihoods. (b) Find the posterior. (c) The next reading, at the same place, is a miss. Update again. ([Module 19](../modules/19-multimodal-fusion.md))

[![A plan view for Problem 22 with the wind blowing from right to left: the robot at the origin, candidate A 1.0 m straight upwind with prior 0.6, candidate B 3.0 m upwind and 0.5 m to the side with prior 0.3, and candidate C somewhere downwind with prior 0.1.](../assets/figures/ps-belief-scene.svg)](../assets/figures/ps-belief-scene.svg)

*The scene for Problems 22 and 23, drawn to scale apart from C, whose distance is not given. Before you calculate, decide which candidate a hit should favour.*

**23 · Where fusion fails.** Continue from Problem 22. (a) Both units log the same whiff and each is entered as an independent hit. What does the probability of A become, against the value for one update? (b) The robot drives at 0.25 m/s with a lag of 2.5 s over cells of 0.25 m. By how many cells is an unshifted reading misfiled? What speed keeps the error to one cell? (c) The camera misses the true source, which sits in an empty cell. With no floor, what is that cell's posterior after any number of hits? What is its prior with $$\epsilon = 0.1$$ on a 100-cell grid? ([Module 19](../modules/19-multimodal-fusion.md))

**24 · Budgets and averaging.** (a) Five independent error shares are 5, 4, 4, 3 and 2 %. Find the total. Which share do you halve first, and what does that give? (b) The first two shares turn out to follow one temperature reading. Find the total, against a limit of 10 %. (c) A blank has white noise of 0.10 µA per sample, one sample every 0.2 s, and drifts at 0.0006 µA/s. Find the averaging time that minimises the Allan deviation, and the detection limit there for a slope of 1.28 µA per percent. Compare what 100 s of averaging promises if you ignore drift with what it delivers. ([Module 20](../modules/20-system-design-and-evidence.md))
