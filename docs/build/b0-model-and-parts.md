---
layout: course
title: "B0 · Model and parts"
short_title: "B0"
section: build
kicker: "Path B · Build track · Stage B0"
meta: "One afternoon at a desk · needs Modules 01 to 03"
math: true
description: "You make a response model in code and a parts list by class. You prove that the model predicts the oxygen current of stage B3 within a factor of two, and you know which input to blame if it…"
---

**You make** a response model in code and a parts list by class. **You prove** that the model predicts the oxygen current of stage B3 within a factor of two, and you know which input to blame if it does not.

> **Path A · Scentience ODK (recommended)**
>
> For an ODK recording, begin with [O0 · Your first recording](../odk-track.md#o0), then document the exported fields at [O1](../odk-track.md#o1). The model below belongs to the ionic-liquid reference build; it is not an ODK model or a requirement to purchase fabrication parts. Work its datasets when you want to connect the foundational equations to a numerical prediction.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

This stage needs a computer and datasheets. Its product is the list below: what to order, by class, with the specification that matters and the number from the model that sets it.

| Class | Specification that matters | From the model | First used |
| --- | --- | --- | --- |
| Electrodes | Gold interdigitated chip with two pads. Gold three-electrode chip with a silver quasi-reference; working-disc area on the datasheet | $$A = 12.6$$ mm² (a 4 mm disc) sets the current | B2, B3 |
| Ionic liquids | [EMIM][NTf₂] and [EMIM][BF₄], at least 98 % pure, low halide, water-content certificate | $$D$$ and the solubility are for the dry liquid | B2 |
| Dispensing | Positive-displacement pipette, 0.5–10 µL; balance reading 0.01 mg | 1 µL ± 10 % gives 27 µm ± 10 % | B2 |
| Well | Rim or adhesive ring, 6.9 mm inner diameter, at least 0.3 mm high | 37 mm² | B2 |
| Potentiostat | Current ranges from nanoamps to 100 µA; impedance to at least 100 kHz | Plateau 27 µA, 53 µA at the 95th percentile: the 100 µA range | B1 |
| Dummy cell | 0.1 % resistors; 1 % film capacitor | — | B1 |
| Cartridge and cell | Carrier, gasket, spring-loaded pins, flow lid with one straight channel | Cell volume sets the flush time $$V/Q$$ | B4 |
| Gas handling | Diaphragm pump, flow meter, PTFE tubing, particle filter, silica-gel dryer, humidity and temperature sensor | 100 mL/min flushes 5 mL in 3 s | B5 |
| Electronics | Microcontroller with radio, heater driver, battery and charger | — | B6 |
| Test gases | Dry nitrogen, dry air, a CO₂ blend, saturated-salt humidity jars; ethanol, acetone and isopropanol headspace | 0–21 % oxygen gives 0–27 µA | B3–B7 |
| Array | Three more interdigitated chips, a four-way switch under 1 Ω, a carrier and lid with one straight channel over four wells | Four films: 9.0, 9.0, 5.3 and 9.0 Ω | B8 |
| Mobile base | Slow wheeled robot that logs its position; two-axis wind sensor; a second complete unit | 0.05 m/s keeps the smear to 0.13 m | B9 |

[![Calculation graph of the stage B0 model: eight inputs in blue feed a film thickness of 27 micrometres and an oxygen concentration in the film of 0.82 moles per cubic metre, which give a diffusion time of 1.0 second and a steady current of 27 microamperes.](../assets/figures/b0-model-graph.svg)](../assets/figures/b0-model-graph.svg)

*Calculated from the reference inputs of step 2. Film thickness feeds both predictions, so the dose matters twice.*

## Steps

1. **Write the model.** Three relations from [Module 03](../modules/03-transport-and-partitioning.md):

   $$ L = \frac{V}{A_\mathrm{well}}, \qquad t \approx \frac{L^2}{D}, \qquad i_\mathrm{ss} = \frac{nFADKc_g}{L} $$

   For oxygen, Henry's law gives $$Kc_g = S\,x\,P/P^\circ$$: the solubility $$S$$ under one atmosphere of oxygen, scaled by the oxygen fraction $$x$$ and the pressure $$P$$, with $$P^\circ = 101.325$$ kPa.

   ```python
   F = 96485.0

   def oxygen_plateau(n=1, area=12.6e-6, D=7.3e-10, S=3.9, x=0.21,
                      P=101325.0, volume=1.0e-9, well=37e-6):
       """Steady current (A) and diffusion time (s). SI units throughout."""
       L = volume / well                  # film thickness, m
       c_film = S * x * P / 101325.0      # mol/m3 at the top of the film
       return n * F * area * D * c_film / L, L**2 / D

   print(oxygen_plateau())                # about (2.69e-05, 1.0)
   ```

2. **Trace every input.** Give each a value, a source and a range. The ranges below bound the central 95 % of what is plausible. They are judgements, to be replaced by measurements as the build proceeds.

   | Input | Value | Range | Source |
   | --- | --- | --- | --- |
   | Electrons per molecule, $$n$$ | 1 | Fixed for a dry film | [Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834) |
   | Electrode area, $$A$$ | 12.6 mm² | ± 10 % | Chip datasheet |
   | Diffusion coefficient, $$D$$ | 7.3 × 10⁻¹⁰ m²/s | × or ÷ 1.5 | [Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834); range for water content and temperature |
   | Oxygen solubility, $$S$$ | 3.9 mol/m³ | × or ÷ 2 | As tabulated by [Tanner et al. 2014](https://doi.org/10.1016/j.jelechem.2014.05.022); second-hand, so the widest range |
   | Oxygen fraction, $$x$$ | 0.21 | Fixed for dry air | — |
   | Pressure, $$P$$ | 101.3 kPa | ± 2 % | Barometer |
   | Film volume, $$V$$ | 1.0 µL | ± 10 % | Dose tolerance of stage B2 |
   | Well area | 37 mm² | ± 3 % | 6.9 ± 0.1 mm diameter |

3. **Check the units.** With the values above the code must return 27 µA and 1.0 s, the numbers in [stage B3](b3-choose-the-potential.md).
4. **Move one input at a time** across its range and record the change in current.
5. **Move all inputs at once.** Draw each from its range a few thousand times and keep the 5th, 50th and 95th percentiles.
6. **Choose the film volume and the current range** from the two charts below.
7. **Write the parts list**, and file the dated prediction with its interval in the build log before stage B3.

The [integrated example](../integrated-example.md) is a starting point for modelling the whole signal chain.

## What to expect

[![Left: range of the predicted current as each input moves across its range, led by oxygen solubility. Right: histogram of 2,000 Monte Carlo predictions with the factor-of-two band shaded.](../assets/figures/b0-sensitivity.svg)](../assets/figures/b0-sensitivity.svg)

*Synthetic data. Solubility and the diffusion coefficient carry 97 % of the variance. Better pipetting would not improve the prediction; a measured solubility would.*

The model is a product of powers, so each input's relative error passes straight to the current. In 2,000 draws the prediction has a median of 27 µA and a 5th to 95th percentile range of 14 to 53 µA: about a factor of two either way. Nine draws in ten fall within a factor of two of the nominal value, which is why the acceptance test asks for no more.

We appear to have eliminated temperature because it cancels in $$Kc_g$$. However, it still influences $$D$$ and $$S$$, which partly explains their wide ranges.

[![Left: predicted oxygen current against film volume with its uncertainty band and the full scale of two current ranges. Right: diffusion time against film volume.](../assets/figures/b0-design-chart.svg)](../assets/figures/b0-design-chart.svg)

*Synthetic data. One microlitre gives the most current and a one-second film, and needs the 100 µA range.*

## Acceptance test

| Check | Pass |
| --- | --- |
| Units | The code returns 27 µA and 1.0 s for the reference inputs |
| Traceability | Every input has a source and a range in the build log |
| Uncertainty | A 90 % interval is stated and the dominant input is named |
| Current range | The chosen range holds the 95th percentile of the prediction |
| Prediction | The oxygen plateau measured in dry air at stage B3 is within a factor of two of the prediction: 13 to 54 µA |

The last check closes only at stage B3. A prediction filed after the measurement does not count.

## When it fails

| Symptom at stage B3 | Likely cause | Fix |
| --- | --- | --- |
| Prediction ten times too high | Gas-phase concentration used inside the film | Multiply by $$K = 0.095$$ |
| Prediction five times too high | Solubility under pure oxygen not scaled to 21 % | Multiply by $$x$$ |
| Prediction three times too high | Well area used as the electrode area | Use the working disc: 12.6 mm² |
| Measured current under half the prediction, and slow | Film thicker than dosed, or drawn into a lens at the rim | Check the dose by mass; look at the film |
| Measured current over twice the prediction | Wet film: more than one electron per oxygen molecule, and faster diffusion | Dry the gas and the film; repeat |
| Pass, but the interval is wide | Second-hand solubility | Compute $$DK = i_\mathrm{ss}L/(nFAc_g)$$ from your plateau and use it from now on |

## Without a bench

- [`b0-inputs.csv`](../assets/data/build/b0-inputs.csv): the inputs with their ranges. Reproduce 27 µA, then the one-at-a-time ranges.
- [`b0-monte-carlo.csv`](../assets/data/build/b0-monte-carlo.csv): 2,000 draws. Find the percentiles and the fraction within a factor of two. Regress the logarithm of the current on the logarithm of each input: the slopes should be +1 or −1.
- [`b0-predictions.csv`](../assets/data/build/b0-predictions.csv): six candidate predictions. Compare each with the plateau in [`b3-oxygen-steps.csv`](../assets/data/build/b3-oxygen-steps.csv), decide which pass, and name the wrong input in each that fails.

> **Variants**
>
> - **A different chip.** Only $$A$$ and the well area change. Rerun the model before ordering.
> - **Vapours read by impedance.** For water, ethanol, acetone and isopropanol the model gives a time only, $$t_{90} = 1.03\,L^2/D$$. Their partition coefficients in the film are not known until you measure them.
> - **A thicker film.** Five microlitres gives 5.4 µA and 25 s: a fifth of the current for a film that is easier to dose.
{: .variants-box}

> **Safety**
>
> Nothing in this stage is hazardous, so use it to plan. Read the safety data sheets of both ionic liquids before ordering. Order compressed gas only if you have a ventilated room and a way to secure the cylinder. Solvent vapours are flammable: plan for a few millilitres, kept away from ignition sources. See [responsible use](../responsible-innovation.md).
{: .safety-box}
