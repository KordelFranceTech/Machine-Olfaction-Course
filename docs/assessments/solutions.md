---
layout: course
title: "Solutions"
kicker: "Assessments · Worked answers to the problem set"
meta: "Every number here was recomputed in code · method and units count as much as the result"
math: true
description: "Answers to the problem set. Where a question is open, the answer lists what a good one contains."
---

Answers to the [problem set](problem-set.md). Where a question is open, the answer lists what a good one contains.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Part 1 · Foundations
{: #part-1}

**1 · Amounts.** (a) $$p = 2000\times10^{-6} \times 98\,000 = 196$$ Pa. $$c = 196/(8.314 \times 295.15) = 0.0799$$ mol/m³. $$\rho = 0.0799 \times 46.07 = 3.68$$ g/m³. (b) The fraction and the partial pressure stay. Both concentrations fall as $$1/T$$, by 2.6 %, to 0.0778 mol/m³. (c) 30 µL is 23.7 mg, or $$5.14\times10^{-4}$$ mol. The box holds $$PV/RT = 0.998$$ mol of gas, so the nominal fraction is about 515 ppm. This assumes complete evaporation, homogeneous mixing and no loss. It is not a measured headspace concentration, a safe-exposure limit or an ODK calibration. Independent concentration reference measurements, blanks, repeats and environmental controls would be needed to validate the response.

**2 · Potential.** (a) $$25.69 \times \ln 50 = 100.5$$ mV. (b) $$1/(1 + e^{-100/25.69}) = 98.0$$ % and $$1/(1 + e^{-150/25.69}) = 99.7$$ %. (c) The slope is $$(F/RT)\,f(1-f)$$. At −1.10 V it is $$38.9 \times 0.980 \times 0.020 = 0.76$$ per volt, so 10 mV moves the current by 0.76 % of the plateau. At the half-wave, $$38.9 \times 0.25 = 9.7$$ per volt: 9.7 %.

**3 · Partition and steady current.** (a) $$H^{cp} = 2.6/101\,325 = 2.57\times10^{-5}$$ mol/(m³·Pa). $$K = H^{cp}RT = 0.064$$. (b) In air $$c_g = 8.58$$ mol/m³, so $$c_\mathrm{film} = 0.546$$ mol/m³ and

$$ i_\mathrm{ss} = \frac{96\,485 \times 1.26\times10^{-5} \times 4.0\times10^{-10} \times 0.546}{27\times10^{-6}} = 9.8\ \mathrm{µA} $$

(c) $$0.30 \times (27\times10^{-6})^2/(4.0\times10^{-10}) = 0.55$$ s. (d) [EMIM][NTf₂] gives 27 µA in 0.30 s, so the candidate is worse on both counts. The least certain input of the reference prediction is the solubility, 3.9 mol/m³, a second-hand value.

**4 · Two clocks.** (a) $$L = 2/37$$ mm $$= 54$$ µm. Film: $$1.03 \times (54\times10^{-6})^2/(3\times10^{-10}) = 10.0$$ s. Dryer: $$\tau = 5/100$$ min $$= 3.0$$ s, so $$t_{90} = 2.3\,\tau = 6.9$$ s. (b) Housing: $$\tau = 0.3$$ s, $$t_{90} = 0.7$$ s. The film is the slow step on either path. (c) Delays add; 90 % times do not, because the second stage starts on the rounded output of the first. Simulate the chain or measure it.

## Part 2 · The sensing element
{: #part-2}

**5 · Charging current.** (a) The gap is $$2Cv$$, so $$C = 0.15/(2 \times 0.05) = 1.5$$ µF. (b) $$2 \times 1.5 \times 0.5 = 1.5$$ µA. (c) $$2 \times 1.28 = 2.6$$ µA at both rates. Charging current grows in proportion to sweep rate; a thin-film plateau does not grow at all. Tenfold faster, the gap has grown tenfold and the plateau has not moved.

**6 · Cell constant.** (a) $$61.2 \times 0.1413 = 8.65$$ m⁻¹. (b) $$8.65/0.91 = 9.5$$ Ω and $$8.65/1.55 = 5.6$$ Ω. (c) The film is $$11.9 - 2.1 = 9.8$$ Ω, 3 % above prediction: a pass, the limit being 15 %. (d) $$30\ \mathrm{µA} \times 9.8\ \Omega = 0.29$$ mV.

**7 · Thickness series.** Take the mean before $$t = 0$$ as the start and the mean of the last 20 s as the end, smooth over 1 s, and find the first crossing of 90 % of the fall.

| Dose (µL) | $$L$$ (µm) | $$t_{90}$$ (s) | $$D = 1.03\,L^2/t_{90}$$ (m²/s) |
| --- | --- | --- | --- |
| 1 | 27.0 | 2.6 | $$2.9\times10^{-10}$$ |
| 2 | 54.1 | 10.2 | $$3.0\times10^{-10}$$ |
| 3 | 81.1 | 22.8 | $$3.0\times10^{-10}$$ |
| 5 | 135.1 | 61.6 | $$3.1\times10^{-10}$$ |

*Synthetic data.* The slope is 1.97, inside 1.8 to 2.2. $$D \approx 3.0\times10^{-10}$$ m²/s, the value the file was generated with. Without smoothing the crossings come up to 5 % early, because noise crosses the line first.

**8 · Constant-phase element.** (a) The element is $$1/(4.5\times10^{-7} \times (2\pi)^{0.9}) = 425$$ kΩ at $$-90° \times 0.9 = -81°$$. $$R_s$$ is negligible beside it, so $$\lvert Z\rvert = 425$$ kΩ at −81.0°: a pass. (b) $$\omega = (1/R_sQ)^{1/\alpha}$$ gives 124 kHz. (c) 18.7 Ω at −45°. At 100 kHz the element is still as large as $$R_s$$, so the curve has not reached its plateau. Fit the model; the fit returns 11.1 Ω.

[![Magnitude and phase of the fitted circuit of Problem 8 from 0.1 Hz to 10 MHz, with the answers marked: 425 kΩ and −81.0° at 1 Hz, the element equal to the series resistance at 124 kHz, and 18.7 Ω at −45° at 100 kHz.](../assets/figures/sol-cpe-bode.svg)](../assets/figures/sol-cpe-bode.svg)

*Calculated from the fitted values of Problem 8. The magnitude is still bending at 100 kHz and settles on the series resistance only above about 1 MHz, which is why the film resistance comes from the fit and not from the end of the curve.*

**9 · Operating potential.** (a) Beyond both half-waves: −1.15 V or more negative. Short of the water current: −1.28 V or less negative. Any potential from −1.15 to −1.28 V passes; stage B3 takes −1.25 V. (b) $$L_C = 1.645 \times 0.10/1.28 = 0.13$$ % and $$L_D = 3.29 \times 0.10/1.28 = 0.26$$ % oxygen, for single samples. (c) $$40/1.28 = 31$$ % where the truth is 21 %: half as much again. Humidity is the largest error in the instrument.

**10 · Mechanism versus fit.** Other explanations: ethanol dissolved in the film changed its conductivity and permittivity; the film spread or pulled back, changing the wetted area; the humidity or temperature of the gas changed with the valve; a leak across the carrier appeared; the interface was still relaxing from an earlier step. Controls: repeat the step with clean carrier gas through the same valve; step humidity alone; repeat at a second amplitude and after a longer dwell; check the insulation and the redundant twin; repeat on a three-electrode chip. A two-terminal spectrum cannot say which comb changed, and a good fit does not make a mechanism unique.

## Part 3 · The instrument
{: #part-3}

**11 · Flow.** (a) $$A = 1.77\times10^{-6}$$ m², so $$u = 1.67\times10^{-6}/1.77\times10^{-6} = 0.94$$ m/s. $$\mathrm{Re} = 1.18 \times 0.94 \times 0.0015/1.85\times10^{-5} = 90$$: laminar. Volume 0.88 mL, transit time 0.53 s. $$\Delta p = 128\mu LQ/\pi d^4 = 124$$ Pa. (b) The pressure drop is 7.9 times the 16 Pa of the wider tube, as $$L/d^4$$ predicts. Wall delay scales as $$dL$$: 1.9 times longer. The narrow tube flushes no faster for sticky vapours and costs more pressure.

**12 · Condensation.** (a) $$p_\mathrm{sat}(33) = 5.02$$ kPa, so $$p_w = 4.02$$ kPa and $$y_w = 4.0$$ %. $$x = \ln(4019/610.94) = 1.884$$, so $$T_d = 243.04 \times 1.884/(17.625 - 1.884) = 29.1$$ °C. (b) Yes. At 24 °C saturation is 2.98 kPa; the sample would need 135 % relative humidity. (c) $$p_\mathrm{sat}(20) = 2.33$$ kPa, so the sample fraction must be at most $$2.33/4.02 = 0.58$$: at least 0.72 parts of dry gas to one of sample. Every signal falls to 58 %, and two flows must now be measured.

**13 · Recovery and storage.** (a) $$0.97 \times 0.80 = 0.776$$. Relative uncertainty $$\sqrt{3^2 + 3^2} = 4.2$$ %, or ±0.033. (b) Errors that move together add before squaring: 6 %, or ±0.047. (c) $$t = -\ln(0.95)/0.02 = 2.6$$ h. After eight hours $$e^{-0.16} = 85$$ % remains, if nothing is released by the wall.

**14 · Readout.** (a) $$R_f \le 1\ \mathrm{V}/40\ \mathrm{µA} = 25$$ kΩ, so 10 kΩ. (b) One code is $$2.5/2^{16} = 38$$ µV, which is 3.8 nA or 0.003 % oxygen. (c) Thermal: $$\sqrt{4k_BTB/R_f} = 2.9$$ pA. Shot: $$\sqrt{2qiB} = 6.6$$ pA. Converter step: $$3.8\ \mathrm{nA}/\sqrt{12} = 1.1$$ nA. The converter limits resolution by more than a hundredfold; a quieter amplifier would change nothing. (d) Full scale is then 10 µA and 27 µA clips. The firmware raises the range flag at 95 % of full scale and reports a lower bound, not a value.

## Part 4 · Signals to meaning
{: #part-4}

**15 · Predictive value.** (a) $$0.95 \times 0.01/(0.95 \times 0.01 + 0.10 \times 0.99) = 8.8$$ %. At 20 %: $$0.19/(0.19 + 0.08) = 70$$ %. Both assume that sensitivity and specificity carry over to the population. (b) $$\Phi(-5/5) = 16$$ %. Under 5 % needs $$u \le 5/1.645 = 3.0$$ ppb.

[![Left: positive predictive value against prevalence for a test with sensitivity 0.95 and specificity 0.90, marked at 8.8 % for a prevalence of 1 % and 70 % for 20 %. Right: readings of a true value of 30 ppb with standard uncertainties of 5 and 3.0 ppb, with the share that falls below the 25 ppb cut point shaded.](../assets/figures/sol-predictive-value.svg)](../assets/figures/sol-predictive-value.svg)

*Calculated from the formulas of solution 15. The same test is right about one positive in eleven at 1 % prevalence and about seven in ten at 20 %. Narrowing the uncertainty from 5 to 3.0 ppb cuts the readings on the wrong side from 16 % to 5 %.*

**16 · Array.** (a) Least squares returns 1.5, 0.5 and 0.3: 1,500 ppm of ethanol, 500 ppm of acetone and air 3 % RH wetter. Check E1: $$1.0 \times 1.5 + 1.3 \times 0.5 + 4.4 \times 0.3 = 3.47$$. (b) 14.9, 1.32 and 0.17, so $$\kappa = 90$$. (c) Rank 2: E1, E2 and E3 give two independent equations in three unknowns. A whole line of blends fits any reading, so ethanol can no longer be told from acetone plus a change in humidity. (d) $$2\sqrt{(1 + 3 \times 0.5)/4} = 1.6$$ units. Independent elements would give $$2/\sqrt{4} = 1.0$$.

**17 · Leakage.** (a) Recall of days already seen: every day is on both sides of the split. (b) Hold out whole days; hold out whole cartridges, which needs more than one. (c) Any three of: scaling constants, the baseline rule, feature selection, the classifier's settings, the abstention threshold. The reference-step correction is allowed, because it uses only that day's standard. (d) $$0.05^{1/5} = 55$$ %. Report "5 of 5" and collect more.

## Part 5 · Olfaction for robots
{: #part-5}

**18 · Smear and speed.** (a) $$d = 0.2 \times 2.5 = 0.5$$ m, wider than the plume. (b) $$0.15/2.5 = 0.06$$ m/s. (c) The response time must fall to $$0.15/0.2 = 0.75$$ s. Since $$t_{90} \propto L^2$$, $$L = 27\sqrt{0.75/2.5} = 14.8$$ µm, a dose of 0.55 µL. The steady current rises 1.8 times, as $$1/L$$. The gas path, 0.8 s on bypass, is then as slow as the film. (d) $$0.04/0.5 = 80$$ ms. $$L^2/D = 2.43$$ s, so the film reports $$0.080 \times 1.85/2.43 = 6$$ % of the height.

**19 · A map by hand.** The overall mean is $$\bar r = 220$$ ppm. (a) Weights 0.325, 0.969 and 0.080. $$\Omega = 1.37$$ and $$\alpha = 1 - e^{-1.37^2} = 0.85$$. The kernel mean is 371 ppm, so $$\hat r = 0.85 \times 371 + 0.15 \times 220 = 348$$ ppm. (b) The only weight above $$10^{-8}$$ is 0.0009, so $$\Omega = 0.0009$$, $$\alpha \approx 10^{-6}$$ and $$\hat r = 220$$ ppm. (c) Near the readings the map follows them; far from any reading it falls back to the overall mean instead of extrapolating the nearest one, 60 ppm.

[![Top: the three readings of Problem 19, the kernel mean and the Kernel DM+V map along the line, marked at 348 ppm at 0.6 m and 220 ppm at 3.0 m. Bottom: the confidence, 0.85 at 0.6 m and about zero at 3.0 m.](../assets/figures/sol-map-by-hand.svg)](../assets/figures/sol-map-by-hand.svg)

*Calculated from the formulas of solution 19. Where the confidence is high the map follows the kernel mean; where it falls to zero the map returns to the overall mean and does not carry the last reading on for ever.*

**20 · Panel ceiling.** (a) $$\sqrt{8 \times 0.25/(1 + 7 \times 0.25)} = 0.85$$ and $$\sqrt{5/5.75} = 0.93$$. (b) $$0.85^2 = 0.73$$. (c) $$n\rho/(1 + (n-1)\rho) = 0.9025$$ gives $$n = 27.8$$: 28 raters.

**21 · Representational similarity.** (a) Ethanol: (1.0, 1.0, 1.5, 0.255) has length 2.08, giving (0.481, 0.481, 0.722, 0.123). Acetone: length 2.20, giving (0.591, 0.591, 0.500, 0.225). Distance 0.29. (b)

| Pair | EI | EA | EM | IA | IM | AM |
| --- | --- | --- | --- | --- | --- | --- |
| Array rank | 2 | 6 | 3 | 5 | 1 | 4 |
| Panel rank | 1 | 6 | 3 | 5 | 4 | 2 |

$$\sum d^2 = 1 + 9 + 4 = 14$$, so $$\rho_{SH} = 1 - 6 \times 14/(6 \times 35) = 0.60$$. (c) $$p = 2/24 = 0.08$$. The smallest possible is $$1/24 = 0.04$$. (d) $$R_S = 1.70/1.85 = 0.92$$ and $$R_H = 1.40/1.70 = 0.82$$, so the ceiling is $$\sqrt{0.92 \times 0.82} = 0.87$$. (e) Little. A score of 0.60 under a ceiling of 0.87 cannot be told from chance on four stimuli. The array and the panel disagree on the mixture: the array puts it near isopropanol, the panel near acetone. Before any claim, score a baseline built from composition alone, and use more stimuli.

**22 · A belief update.** (a) A: $$0.02 + 0.58\,e^{-1/4} = 0.472$$. B: the width is $$0.15 + 0.15 \times 3 = 0.60$$ m, so $$0.02 + 0.58\,e^{-3/4}\,e^{-0.25/0.72} = 0.214$$. C: 0.02.

| | A | B | C | Sum |
| --- | --- | --- | --- | --- |
| Prior | 0.6 | 0.3 | 0.1 | 1 |
| Likelihood of the hit | 0.472 | 0.214 | 0.02 | |
| Product | 0.283 | 0.064 | 0.002 | 0.349 |
| Posterior | 0.81 | 0.18 | 0.006 | 1 |
| Likelihood of the miss | 0.528 | 0.786 | 0.98 | |
| Posterior after the miss | 0.74 | 0.25 | 0.010 | 1 |

(c) The miss takes back about a third of what the hit gave A. Misses are weak evidence, because most readings in a plume are misses.

**23 · Where fusion fails.** (a) Squaring the likelihoods gives 0.91 for A against 0.81. One whiff has been counted as two events. Pool the units first, and update once per bout. (b) $$0.25 \times 2.5 = 0.625$$ m: two and a half cells. One cell needs 0.1 m/s, or the records shifted by the lag measured at stage B9. (c) Zero, for ever: a product with zero stays zero. With the floor each empty cell starts at $$0.1/100 = 0.001$$ and can recover.

**24 · Budgets and averaging.** (a) $$\sqrt{25 + 16 + 16 + 9 + 4} = 8.4$$ %. Halve the largest: $$\sqrt{6.25 + 16 + 16 + 9 + 4} = 7.2$$ %. (b) $$\sqrt{(5 + 4)^2 + 16 + 9 + 4} = 10.5$$ %: over the limit. (c) Setting the derivative of $$\sigma^2(T)$$ to zero gives $$T^3 = \sigma_s^2\,\Delta t/r^2$$, so $$T = 17.7$$ s. There $$\sigma = 0.013$$ µA and the limit is $$3.3 \times 0.013/1.28 = 0.034$$ % oxygen. White noise alone promises 0.012 % at 100 s. With the drift, 100 s delivers 0.110 %, no better than the 0.115 % of a one-second average.
