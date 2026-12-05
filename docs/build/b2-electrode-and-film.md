---
layout: course
title: "B2 · Electrode and film"
short_title: "B2"
section: build
kicker: "Path B · Build track · Stage B2"
meta: "One lab session, plus an overnight stability check · needs stage B1 and Module 05"
math: true
description: "You make a gold interdigitated electrode carrying an ionic-liquid film of known thickness. You prove that its resistance and its response time match what Module 05 predicts."
---

**You make** a gold interdigitated electrode carrying an ionic-liquid film of known thickness. **You prove** that its resistance and its response time match what [Module 05](../modules/05-ionic-liquids-and-materials.md) predicts.

> **Path A · Scentience ODK (recommended)**
>
> The ODK needs no film fabrication. Work this stage on its datasets to understand the thickness experiment. At [O3](../odk-track.md#o3), measure the kit’s observed response and recovery with a documented sample change. The 27 µm film and its predicted time below describe only the reference build, not the kit.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

| Part | Specification that matters |
| --- | --- |
| Gold interdigitated electrode | Line width and gap from the datasheet; two contact pads |
| [EMIM][NTf₂] | At least 98 % pure, low halide; note the water content on the certificate |
| Well | Adhesive ring or printed rim, inner diameter 6.9 mm (37 mm²), at least 0.3 mm high |
| Positive-displacement pipette | 0.5–10 µL |
| Balance | 0.01 mg readability. Optional but strongly advised |
| Conductivity standard | 0.01 mol/L potassium chloride, 0.1413 S/m at 25 °C |
| Dry store | Desiccator, or a sealed jar with fresh silica gel |
| Humidity jar | Sealed jar over saturated sodium chloride solution: about 75 % relative humidity at 25 °C |
| Potentiostat with impedance | From stage B1, with its measured contact resistance |

## Steps

1. **Measure the cell constant.** Fill the well with the potassium chloride standard, record an impedance spectrum, and fit the series resistance $$R_\mathrm{KCl}$$. Then $$K_\mathrm{cell} = R_\mathrm{KCl}\,\kappa_\mathrm{KCl}$$. Example: 57.7 Ω gives $$57.7 \times 0.1413 = 8.16$$ m⁻¹. Rinse with deionised water and dry.
2. **Clean.** Rinse with isopropanol, then deionised water. Dry in a stream of nitrogen or clean air.
3. **Dispense.** Place 1.0 µL at the centre of the well. Guide it to the rim with the pipette tip. Leave it to level for ten minutes in the dry store.
4. **Check the dose by mass.** [EMIM][NTf₂] has a density of 1.52 g/cm³, so 1 µL weighs 1.52 mg.
5. **Record a spectrum.** 100 kHz to 1 Hz, 10 mV amplitude, at open circuit, in the dry store.
6. **Fit.** Use a series resistance plus a constant-phase element, $$Z = R_s + 1/\big(Q\,(j\omega)^{\alpha}\big)$$. Subtract the contact resistance from $$R_s$$ to get the film resistance.
7. **Thickness series.** Prepare fresh chips with 2, 3 and 5 µL. Move each from the dry store into the humidity jar while tracking $$R_s$$ five times a second at one high frequency.

## Acceptance test

| Check | Pass |
| --- | --- |
| Dose | Mass within 10 % of 1.52 mg per microlitre |
| Film resistance | Within 15 % of $$K_\mathrm{cell}/\kappa = 8.16/0.91 = 9.0$$ Ω |
| Blocking interface | Phase below −75° at 1 Hz |
| Stability | Spectrum after 24 h in the dry store within 10 % at every frequency |
| Transport | Slope of $$\log t_{90}$$ against $$\log L$$ between 1.8 and 2.2 |

[![Impedance magnitude and phase from 1 Hz to 100 kHz for a good film, a film left in room air and a dewetted film.](../assets/figures/b2-impedance-check.svg)](../assets/figures/b2-impedance-check.svg)

*Synthetic data. The plateau is not reached by 100 kHz, so reading the resistance off the curve overestimates it. Fit the model.*

The transport check rests on one result. When the gas above a film on an impermeable base changes in a step, the concentration at the base reaches 90 % of its final value at

$$ t_{90} = 1.03\,\frac{L^2}{D} $$

so a plot of $$t_{90}$$ against thickness on logarithmic axes has slope 2, and its intercept gives $$D$$ for water in the film.

[![Step responses of four films of different thickness, and their 90 percent times against thickness on logarithmic axes with a fitted slope near 2.](../assets/figures/b2-thickness-series.svg)](../assets/figures/b2-thickness-series.svg)

*Synthetic data. Thicker films also start later: nothing happens at the electrode until the front arrives.*

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Film resistance far too high | Film has pulled back from some fingers | Refit the rim; clean again; look for an oily residue |
| Film resistance low, phase above −75° | Film has absorbed water | Dry [NTf₂]⁻ films under vacuum at about 60 °C for several hours |
| Mass low by 20 % or more | Air-displacement pipette | Use positive displacement and dispense slowly |
| Slope well below 2 | The humidity step is slower than the film | Move the chip faster; shrink the dead volume above it |
| Thin films disagree with $$K_\mathrm{cell}/\kappa$$ | Film thinner than the finger pitch, so part of the field runs through gas | Calibrate with the same liquid depth, or use finer fingers |

## Without a bench

Two synthetic files stand in for the measurements.

- [`b2-impedance.csv`](../assets/data/build/b2-impedance.csv): spectra of five films. Fit each and decide which pass.
- [`b2-humidity-step.csv`](../assets/data/build/b2-humidity-step.csv): the step response of four thicknesses. Find each $$t_{90}$$, the slope, and $$D$$.

> **Safety**
>
> Gloves and eye protection throughout. Work over a tray and wipe spills with isopropanol. Do not use a tetrafluoroborate liquid for the heated drying step.
{: .safety-box}
