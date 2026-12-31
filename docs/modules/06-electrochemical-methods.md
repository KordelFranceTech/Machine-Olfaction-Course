---
layout: course
title: "Electrochemical methods"
section: modules
kicker: "Module 06 · Part 2: the sensing element"
meta: "Graduate · about 5 hours · needs Modules 02 to 05"
math: true
description: "Learn to read a current transient, a voltammogram and an impedance spectrum from the reference build, say what each cannot tell you, and choose an operating potential from a sequence of…"
---

**After this module you can** read a current transient, a voltammogram and an impedance spectrum from the reference build, say what each cannot tell you, and choose an operating potential from a sequence of blanks.

> **Path A · Scentience ODK (recommended)**
>
> Use the ODK’s exported values at [O1](../odk-track.md#o1) and repeat a controlled measurement at [O3](../odk-track.md#o3). State exactly which values the interface exposes and how much they vary between repeats. Work [Lab 03](../labs/03-impedance-and-identifiability.md) on its teaching data to understand current, voltammetry and impedance; do not relabel reported gas channels as raw electrochemical measurements.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B1](../build/b1-potentiostat-check.md) proves the potentiostat on a dummy cell of known resistors and a capacitor, by chronoamperometry and impedance. [Stage B2](../build/b2-electrode-and-film.md) fits $$R_s$$ and a constant-phase element to the film. [Stage B3](../build/b3-choose-the-potential.md) runs the three blanks, applies the two 150 mV rules and calibrates on oxygen. [Lab 03](../labs/03-impedance-and-identifiability.md) lets you break a fit by narrowing the band.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Three measurements

In each method we control one electrical quantity and record another ([IUPAC terminology](https://doi.org/10.1515/pac-2018-0109)).

| Method | You control | You record | It tells you | It cannot tell you |
| --- | --- | --- | --- | --- |
| Chronoamperometry | Potential, stepped and held | Current against time | Concentration, from the plateau | Which species carries the current |
| Cyclic voltammetry | Potential, swept there and back | Current against potential | Where each reaction starts, and where the liquid gives out | A continuous reading |
| Impedance spectroscopy | A small sine wave on a steady potential | Voltage over current, against frequency | Film resistance and interfacial capacitance | Anything outside the measured band; which interface changed |

We sweep once per session to determine the operating potential, then hold it fixed and measure current. With impedance we check the film and detect vapours that do not react.

[![A comparison of the controlled variable, observation and unresolved questions for cyclic voltammetry, amperometry and impedance.](../assets/figures/m06-measurement-choice.svg)](../assets/figures/m06-measurement-choice.svg)

*What each electrochemical method controls and observes.*

## Chronoamperometry: step and hold

Step the potential onto the plateau and record the current. At first the electrode cannot tell the film from an endless liquid, and the current follows the [Cottrell](https://goldbook.iupac.org/terms/view/09069/html) decay:

$$ i(t) = nFAc\,\sqrt{\frac{D}{\pi t}} $$

The depleted layer grows as $$\sqrt{\pi D t}$$. It reaches the film surface at

$$ t^{*} = \frac{L^2}{\pi D} $$

and from then on the gas holds the supply up. The current levels at the thin-film steady state $$i_\mathrm{ss} = nFADc/L$$ of [Module 03](03-transport-and-partitioning.md). For oxygen in [EMIM][NTf₂] ($$D = 7.3\times10^{-10}$$ m²/s) a 27 µm film gives $$t^{*} = 0.32$$ s, and a 135 µm film 8 s.

- **Discard the first milliseconds.** They are charging current, which dies away as $$e^{-t/R_sC}$$ ([Module 04](04-electrode-interfaces.md)).
- **A plot of $$i$$ against $$t^{-1/2}$$ is straight only before $$t^{*}$$.** Fit a line beyond it and $$D$$ comes out wrong.
- **A step in potential is not a step in gas.** In use the potential is fixed and the gas changes. The current then reaches 90 % in $$0.30\,L^2/D$$, which is 0.30 s here. A slower response is the gas cell flushing, not the film.

Every species reacting at this potential contributes to the plateau current. To infer which species contributed, we have to compare the chronoamperometric trace with blanks.

**Early inference.** [France (2025)](https://arxiv.org/abs/2506.04540) examines how early in a chronoamperometric transient we can make a prediction. The inference window, chemical response time and recovery time are distinct. Test prediction error on held-out exposures before shortening the observation window.

## Cyclic voltammetry: sweep and return

Sweep the potential at a steady rate $$v$$ to a limit and back. Three things appear in the current ([Elgrishi et al. 2018](https://doi.org/10.1021/acs.jchemed.7b00361)).

- **Charging current**, $$Cv$$, which changes sign when the sweep turns.
- **The window.** At each end the liquid, or the water in it, starts to react and the current runs away ([O'Mahony et al. 2008](https://doi.org/10.1021/je800678e)).
- **A wave** for each dissolved species that reacts.

We can infer how the reactant reaches the electrode from the shape of the wave. In a deep liquid the depleted layer continues to grow, the supply diminishes and the current peaks. For a fast couple the Randles–Ševčík equation gives

$$ i_p = 0.4463\,nFAc\,\sqrt{\frac{nFvD}{RT}} $$

In a thin film supplied by the gas, the current levels off at $$i_\mathrm{ss}$$. What qualifies as thin depends on how rapidly we sweep. The relaxation time $$L^2/\pi^2 D$$ must be shorter than the time we take to traverse the wave, of order $$RT/Fv$$.

| Current | Grows with sweep rate as |
| --- | --- |
| Charging | $$v$$ |
| Peak in a deep liquid | $$\sqrt{v}$$ |
| Plateau in a thin film | not at all |

**Worked example.** At 0.1 V/s, $$RT/Fv = 0.26$$ s. A 27 µm film relaxes in 0.10 s and gives a plateau of 26.9 µA under air. A 135 µm film relaxes in 2.5 s and gives a peak near 24 µA that decays towards 5.4 µA.

[![Left: current after a potential step for 27 and 135 micrometre films, following the Cottrell decay and then levelling. Right: forward sweeps at 0.1 volt per second, a plateau for the thin film and a peak for the thick one.](../assets/figures/m06-step-and-sweep.svg)](../assets/figures/m06-step-and-sweep.svg)

*Synthetic data. Curves calculated from the models above with the stage B3 design values. The thin film overshoots its plateau by 3 %.*

## Choosing the potential

We must measure the operating potential for our particular film and reference ([Module 02](02-thermodynamics-and-redox.md)). In [Stage B3](../build/b3-choose-the-potential.md) we do so in four runs on a three-electrode chip, introducing one component at a time.

| Run | Atmosphere | Adds | You take from it |
| --- | --- | --- | --- |
| 1 | Dry nitrogen | Nothing: the liquid alone | Charging current; proof that the cell holds no oxygen |
| 2 | Dry air | Oxygen | Half-wave potential and plateau height |
| 3 | Humid air | Water | The shifted wave; where water starts to react |
| 4 | Target in its working background | The target | A calibration at the chosen potential |

[![Three stacked voltammograms, in nitrogen, dry air and humid air, with half-wave potentials, the point where water reduction begins, and a shaded band of allowed operating potentials.](../assets/figures/m06-choosing-the-potential.svg)](../assets/figures/m06-choosing-the-potential.svg)

*Synthetic data. The potentials are placeholders: your quasi-reference will put the wave somewhere else.*

Worked through on the B3 dataset:

1. **Nitrogen.** The trace stays inside ±1 µA down to −1.6 V. The two sweep directions lie 0.24 µA apart, so $$C = 1.2$$ µF. A small step near −1.0 V is oxygen left after the purge.
2. **Dry air.** A wave appears with half-wave potential −1.00 V and a plateau of −27 µA, as $$nFADc/L$$ predicts. The peak on the return sweep is superoxide going back to oxygen ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)).
3. **Humid air.** The half-wave moves to −0.90 V, the plateau grows to −40 µA and the return peak vanishes, because water consumes superoxide. At −1.43 V the trace has fallen 1 µA below its plateau: water is being reduced.
4. **Two rules.** At least 150 mV beyond both half-waves puts the potential at −1.15 V or more negative. At least 150 mV short of the water current puts it at −1.28 V or less negative. B3 takes −1.25 V.
5. **Target.** Hold −1.25 V and step the gas. Oxygen from 0 to 21 % gives a straight line of 1.3 µA per percent. Humid air reads −40 µA where dry air reads −27 µA: uncompensated, the sensor would report half as much oxygen again.

Ethanol, acetone and isopropanol give no wave inside the window on gold. For them the fourth run is an impedance spectrum.

## Impedance, and what a band cannot fix

Hold a steady potential, add a sine wave of about 10 mV, and record the complex ratio of voltage to current, $$Z(\omega)$$, at each frequency ([Lazanas & Prodromidis 2023](https://doi.org/10.1021/acsmeasuresciau.2c00070)). A resistor gives $$Z = R$$ and a capacitor $$Z = 1/(j\omega C)$$. A film on an interdigitated chip is nearly a resistor in series with a capacitor, and stage B2 fits

$$ Z = R_s + \frac{1}{Q\,(j\omega)^{\alpha}} $$

The second term is a **constant-phase element**. With $$\alpha = 1$$ it is a capacitor. With $$\alpha < 1$$ it describes an interface that is not uniform, and $$Q$$, in S·s<sup>α</sup>, is not a capacitance.

[![Four panels: Nyquist view of the high-frequency end, Bode magnitude and phase with the measured band shaded and a leak that shows only below it, and the spread of fitted series resistance for four upper band limits.](../assets/figures/m06-impedance-band.svg)](../assets/figures/m06-impedance-band.svg)

*Synthetic data. The good film of stage B2: $$R_s = 11.1$$ Ω including 2.1 Ω of contacts, $$\alpha = 0.90$$. Spreads are the central 90 % of 300 fits with 1 % noise.*

**Identifiability** concerns a question we can easily overlook once a fit returns a number. Could a different value explain the observations equally well? Consider this film measured from 1 Hz to 100 kHz.

| Parameter | The band must reach | What 1 Hz to 100 kHz gives |
| --- | --- | --- |
| $$R_s$$ | Up to where the element has fallen to $$R_s$$: 124 kHz | Just enough. Read off at 100 kHz, $$\lvert Z\rvert$$ is 18.7 Ω; the fit returns 11.1 ± 0.1 Ω. Stop at 1 kHz and it returns ± 2.9 Ω, a quarter of the value |
| $$\alpha$$, $$Q$$ | A decade or two of clean slope | Well fixed |
| A leak across the interface | Down to where the element has risen to the leak | The element is 425 kΩ at 1 Hz. A 40 MΩ leak shifts $$Z$$ there by 1 %, the noise. Any larger leak is invisible |
| Which comb changed | A third electrode | Never, on two terminals |

Three checks come before any fit. Halve the amplitude: $$Z$$ must not change. Repeat the spectrum: one cycle at 0.01 Hz lasts 100 s, and the film must hold still for it. Test the data against the Kramers–Kronig relations ([Boukamp 1995](https://doi.org/10.1149/1.2044210)); the open [impedance.py](https://joss.theoj.org/papers/10.21105/joss.02349) package does this and the fitting.

## How published sensors do it

| Source | Cell | Finding |
| --- | --- | --- |
| [Buzzeo, Hardacre & Compton 2004](https://doi.org/10.1021/ac040042w) | Microelectrode under a thin layer of ionic liquid | The liquid replaces both membrane and added electrolyte. The price is a slower response in a viscous medium |
| [Wang et al. 2011](https://doi.org/10.1021/ac201235w) | Clark-type cell, platinum gauze working electrode | Oxygen: linear from 0 to 20 %, detection limit 0.05 % by volume, response in 2 min, stable over 90 days |
| [Wan et al. 2018](https://doi.org/10.1016/j.snb.2017.08.109) | Planar platinum electrodes sputtered on porous PTFE | One miniature chip measured several gases, with an electrochemical method selected for the task |
| [Wang et al. 2016](https://doi.org/10.1021/acs.analchem.5b04677) | Capacitance against potential in place of current | The change peaks at a potential particular to the gas; interferents gave under 1.8 % of the signal |

In the first three studies the investigators held a potential and measured current. In the fourth they measured interfacial capacitance. [Banga et al. (2020)](https://doi.org/10.3390/s20041124), from Shalini Prasad’s group, used a different excitation to test electrochemical activity by square-wave voltammetry. Each observation, whether a peak, a current transient or an impedance change, answers a different question. Reviews by [Silvester (2011)](https://doi.org/10.1039/C1AN15699C), [Rehman & Zeng (2012)](https://doi.org/10.1021/ar200330v) and [Silvester (2019)](https://doi.org/10.1016/j.coelec.2019.03.001) survey the field. The last identifies an outstanding problem in long-term operation in real air under varying temperature and humidity.

[![Four schematic panels of potential against time: a step that is then held, a sweep down and back, a small sine wave on a steady potential, and square pulses on a staircase.](../assets/figures/m06-excitations.svg)](../assets/figures/m06-excitations.svg)

*Four excitation waveforms. Schematic, not data.*


> **Variants**
>
> - **Microdisc electrodes.** One chronoamperometric transient at a microdisc yields both $$D$$ and concentration ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)).
> - **Stepped potential.** Holding two or three potentials in turn gives several readings from one film.
> - **Carbon dioxide through oxygen.** Superoxide reacts with CO₂, which reshapes the oxygen wave ([Buzzeo et al. 2004](https://doi.org/10.1021/jp031121z)).
{: .variants-box}

> **How to read a claim**
>
> For a voltammogram: which reference, which sweep rate, which cycle, and a blank in the same atmosphere. For an amperometric sensor: proof that the potential sits on a plateau, and the reading in humid air beside the dry one. For impedance: the band, the amplitude, the model, the uncertainty of each parameter and the residuals. A circuit that fits is not a mechanism.
{: .claim-box}

## Check yourself

1. You hold the operating potential on a 27 µm film and switch the gas from nitrogen to air. The current takes 3 s to reach 90 %. Is the film the limit?

   <details markdown="1"><summary>Answer</summary>

   No. The film alone needs $$0.30\,L^2/D = 0.30 \times (27\times10^{-6})^2/(7.3\times10^{-10}) = 0.30$$ s. The other 2.7 s is the cell flushing. Shrink the dead volume or raise the flow.
   </details>

2. At 0.1 V/s your oxygen wave is a peak, not a plateau. Give two causes and a test for each.

   <details markdown="1"><summary>Answer</summary>

   The film is thicker than intended: weigh the dose. Or the sweep is too fast for the film: repeat at 0.02 V/s. A thin film's peak flattens into a plateau of unchanged height; a deep liquid's peak only shrinks as $$\sqrt{v}$$.
   </details>

3. A spectrum runs down to 0.01 Hz while the film resistance drifts by 2 % a minute. What is wrong with its low end?

   <details markdown="1"><summary>Answer</summary>

   One cycle at 0.01 Hz lasts 100 s, and a point needs several. The film changes by 10 % or more during that one point, so it does not describe any single state. Raise the lower limit, or wait for the film to settle.
   </details>

> **Key papers**
>
> - Buzzeo, Hardacre & Compton (2004), [Use of room temperature ionic liquids in gas sensor design](https://doi.org/10.1021/ac040042w), *Anal. Chem.* 76, 4583–4588.
> - Buzzeo, Klymenko, Wadhawan, Hardacre, Seddon & Compton (2003), [Voltammetry of oxygen in the room-temperature ionic liquids \[EMIM\]\[NTf₂\] and \[N₆₂₂₂\]\[NTf₂\]: one-electron reduction to form superoxide](https://doi.org/10.1021/jp0304834), *J. Phys. Chem. A* 107, 8872–8878.
> - Silvester (2011), [Recent advances in the use of ionic liquids for electrochemical sensing](https://doi.org/10.1039/C1AN15699C), *Analyst* 136, 4871–4882.
> - Silvester (2019), [New innovations in ionic liquid–based miniaturised amperometric gas sensors](https://doi.org/10.1016/j.coelec.2019.03.001), *Curr. Opin. Electrochem.* 15, 7–17.
> - Rehman & Zeng (2012), [Ionic liquids as green solvents and electrolytes for robust chemical sensor development](https://doi.org/10.1021/ar200330v), *Acc. Chem. Res.* 45, 1667–1677.
> - Wang, Lin, Baker, Stetter & Zeng (2011), [Ionic liquids as electrolytes for the development of a robust amperometric oxygen sensor](https://doi.org/10.1021/ac201235w), *Anal. Chem.* 83, 7066–7073.
> - Wan, Yin, Lin, Zeng & Mason (2018), [Miniaturized planar room temperature ionic liquid electrochemical gas sensor for rapid multiple gas pollutants monitoring](https://doi.org/10.1016/j.snb.2017.08.109), *Sens. Actuators B* 255, 638–646.
> - Wang et al. (2016), [Highly sensitive capacitive gas sensing at ionic liquid–electrode interfaces](https://doi.org/10.1021/acs.analchem.5b04677), *Anal. Chem.* 88, 1959–1964.
> - France, K. K. (2025), [Chronoamperometry with Room-Temperature Ionic Liquids: Sub-Second Inference Techniques](https://arxiv.org/abs/2506.04540), IEEE BioSensors 2025 contribution; author manuscript on arXiv.
{: .key-papers}
