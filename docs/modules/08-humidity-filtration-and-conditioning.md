---
layout: course
title: "Humidity, filtration and conditioning"
section: modules
kicker: "Module 08 · Part 3: the instrument"
meta: "Graduate · about 4 hours · needs Modules 05 and 07"
math: true
description: "Learn to turn a humidity reading into water content and dew point, predict where a humid sample will condense, place a filter and a dryer, and design the test that shows what a dryer…"
---

**After this module you can** turn a humidity reading into water content and dew point, predict where a humid sample will condense, place a filter and a dryer, and design the test that shows what a dryer removes besides water.

> **Path A · Scentience ODK (recommended)**
>
> Use the ODK’s temperature and relative-humidity readings at [O2](../odk-track.md#o2) to plot environmental conditions beside the compound channels and estimate dew point. Start with ordinary ambient recordings. A correlation with humidity suggests a confounder; it does not prove a water-only response. A controlled humidity comparison requires a supervised setup within the device’s documented conditions, with condensation avoided.
{: .odk-box}

> **Path B · Independent reference build**
>
> The order is inlet, 1 µm PTFE filter, silica-gel dryer with a bypass, flow cell. Nothing upstream of the dryer may be colder than the sample's dew point; on bypass that includes the cell. [Stage B5](../build/b5-sampling-path.md) measures the recovery of ethanol, acetone, isopropanol and carbon dioxide through filter and dryer, logs humidity before and after the dryer until it is spent, and runs one deliberate case of condensation.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Water content and dew point

Of all the vapours in a sample, water is usually the most abundant and the one to which our film is most responsive ([Module 05](05-ionic-liquids-and-materials.md)). We use three quantities to describe it.

*Relative humidity* compares the partial pressure of water, $$p_w$$, with the saturation pressure at the same temperature. The mole fraction $$y_w$$ compares it with the total pressure $$P$$:

$$ \mathrm{RH} = \frac{p_w}{p_\mathrm{sat}(T)}, \qquad y_w = \frac{p_w}{P} $$

The saturation pressure rises steeply with temperature. With $$T$$ in °C, the Magnus form ([Alduchov & Eskridge 1996](https://doi.org/10.1175/1520-0450%281996%29035%3C0601:IMFAOS%3E2.0.CO;2)) gives

$$ p_\mathrm{sat}(T) = 610.94\,\exp\!\left(\frac{17.625\,T}{T + 243.04}\right)\ \mathrm{Pa} $$

At what temperature would the water already present saturate the gas? We obtain this temperature, the *dew point* $$T_d$$, by inverting the same expression.

$$ T_d = \frac{243.04\,x}{17.625 - x}, \qquad x = \ln\frac{p_w}{610.94\ \mathrm{Pa}} $$

[![Left: water content against temperature for four relative humidities, with simulated breath and the saturation level of a 22 °C surface marked. Right: water carried in, kept as vapour and condensed when breath-like gas cools in the line.](../assets/figures/m08-dew-point-map.svg)](../assets/figures/m08-dew-point-map.svg)

If I give you the relative humidity without the temperature, you cannot infer the water content. Consider our test atmospheres at one atmosphere of pressure.

| Atmosphere | $$p_w$$ (kPa) | Water (% by mole) | Dew point (°C) |
| --- | --- | --- | --- |
| Room air, 22 °C, 50 % | 1.32 | 1.3 | 11.1 |
| Salt jar, 25 °C, 75 % ([Greenspan 1977](https://doi.org/10.6028/jres.081A.011)) | 2.38 | 2.3 | 20.3 |
| Simulated breath, 31 °C, 42 % | 1.88 | 1.9 | 16.6 |
| Simulated breath, 34 °C, 90 % | 4.78 | 4.7 | 32.1 |
| Simulated breath, 35 °C, 91 % | 5.11 | 5.0 | 33.3 |

At 4.7 % water outnumbers a 100 ppm vapour by 470 to 1.

## Where it condenses

Water condenses on any surface colder than the dew point of the gas touching it.

**Worked example.** Gas at 34 °C and 90 % relative humidity enters a tube at 22 °C. Retaining all the water as vapour would require $$4.78/2.64 = 181$$ % relative humidity at 22 °C. The gas leaves saturated, with 2.6 % water. Since condensation changes the total number of moles, we account for water per mole of *dry* gas.

| | Water per mole of dry gas | At 100 mL/min |
| --- | --- | --- |
| In | $$0.0472/(1-0.0472) = 0.0495$$ mol | 3.37 mg/min |
| Out as vapour | $$0.0260/(1-0.0260) = 0.0267$$ mol | 1.82 mg/min |
| Condensed | 0.0228 mol | 1.55 mg/min |

In a minute we have condensed about 1.6 µL of water, more than the volume of our entire 1 µL film.

Condensed water can obstruct the filter, increasing the pressure drop and reducing the flow ([Module 07](07-sampling-and-fluidics.md)), or bridge the cartridge contacts ([Module 09](09-sample-storage-and-modularity.md)). A less obvious consequence concerns the polar vapours we want to measure. At equilibrium their concentration in water is $$K = H R T$$ times that in the gas, where $$H$$ is the Henry's law solubility ([Sander 2023](https://doi.org/10.5194/acp-23-10901-2023)). Consider the values at 25 °C.

| Vapour | $$H$$ (mol m⁻³ Pa⁻¹) | $$K$$, water over gas |
| --- | --- | --- |
| Ethanol | 1.9 | 4,700 |
| Isopropanol | 1.2 | 3,000 |
| Acetone | 0.27 | 670 |
| Carbon dioxide | 3.3 × 10⁻⁴ | 0.8 |

A 50 µL droplet holds as much ethanol as $$4700 \times 0.05 = 235$$ mL of gas. At 100 mL/min it behaves as a mixing volume with $$\tau = 141$$ s. We could still be measuring ethanol from that droplet minutes after the sample passed, while carbon dioxide traversed the same path essentially unaffected.

There are three ways to keep a humid sample above its dew point:

| Method | Effect on the 34 °C, 90 % sample | Cost |
| --- | --- | --- |
| Warm the path | Nothing condenses if every surface is above 32.1 °C | Heat; a warm film behaves differently |
| Dilute with dry gas | 1:1 lowers the dew point to 20.4 °C; 1:2 to 14.0 °C | Signal falls by the same factor; two flows to measure |
| Dry before it cools | Dew point far below room temperature | The subject of the next two sections |

> **Case study · Indoor air**
>
> Carbon dioxide above the outdoor level shows how much room air has already been breathed, and humidity moves every low-cost sensor that tries to watch it. [Read the case](../applications.md#indoor-air): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

> **Did you know?**
>
> [![A grid of 32 dots for the sensing films of an electronic nose, above a dashed orbit and the curve of the Earth, labelled six days in orbit and seen: humidity.](../assets/figures/fact-nose-in-orbit.svg){: .fact-art}](../assets/figures/fact-nose-in-orbit.svg)
>
> An electronic nose with 32 polymer–carbon-black sensing films ran continuously for six days on a Space Shuttle flight in 1998. It detected and quantified the changes in cabin humidity; none of its ten target contaminants appeared, in its record or in the air samples analysed afterwards. Water is usually the most abundant vapour a film meets, in orbit as on the bench.
>
> Source: [Ryan et al. 2004](https://doi.org/10.1109/JSEN.2004.827275), *IEEE Sensors Journal*.
> {: .fact-source}
{: .fact-box}

## Filtering particles

A membrane filter rated at about 1 µm stops dust and droplets, which strike or brush its fibres. Vapour molecules are under a nanometre across and pass through the pores. They are lost only if they stick to the membrane or dissolve in water it has collected.

Two consequences follow.

- **Choose and place it for dryness.** Use a hydrophobic PTFE membrane and keep it above the dew point. A wet filter is the 50 µL droplet of the last section.
- **It changes what is measured.** A droplet or particle can carry dissolved compounds. Behind a filter the instrument reports the gas phase only. For the build that is the intended quantity.

Since the filter removes particles and the dryer removes water vapour, we need a separate recovery test for each.

## Drying, and what it costs

Drying stabilises the film's baseline. How much of the vapour we intend to measure does each method remove along with the water?

| Method | How water leaves | What else leaves |
| --- | --- | --- |
| Desiccant such as silica gel | Bonds to hydroxyl groups on a porous surface | Alcohols, ketones and other polar vapours, held by the same bonds |
| Membrane dryer | Permeates a water-loving polymer wall into a dry purge stream | Water-soluble vapours |
| Cooler | Condenses on a cold surface | Whatever dissolves in the condensate |
| Dilution with dry gas | Stays, at a lower fraction | Nothing, but all signals shrink |
| No drying | Stays; humidity is measured and modelled | Nothing; the film and the model must cope ([Module 13](13-arrays-and-selectivity.md)) |

[Lee et al. (2023)](https://doi.org/10.3390/chemosensors11030188) put numbers on this for nine organic vapours. Through a Nafion membrane dryer, recovery by gas chromatography was at least 88 % for the poorly water-soluble compounds and at most 86 % for the more soluble ones; read with a sensor it was below 50 %. A cooler recovered more than 80 %.

A desiccant bed behaves as a chromatography column. A vapour with *retention factor* $$k'$$, the ratio of the amount held on the solid to the amount in the gas, crosses a bed of gas volume $$V$$ with a mean delay

$$ t = (1 + k')\,\frac{V}{Q} $$

[![Left: a step emerging from a dryer for retention factors of 0, 6, 25 and 40. Right: apparent recovery against exposure time for the same four cases.](../assets/figures/m08-dryer-retention.svg)](../assets/figures/m08-dryer-retention.svg)

*Synthetic data. A retention model with invented retention factors: a 5 mL bed at 100 mL/min as four stirred volumes in series.*

Three things follow from the model, and none depends on its numbers.

- **Recovery is not one number.** It depends on how long the exposure lasts. Define it as the response through the element divided by the response on bypass, and state the exposure time, the concentration and the humidity.
- **What is held comes back.** After the exposure the bed releases the vapour into the next sample. A recovery above 100 % is carry-over or background.
- **The bed ages.** If the datasheet gives a capacity of 0.2 g of water per gram, 8 g of silica gel holds 1.6 g. Simulated breath delivers 3.37 mg/min, so the bed is spent in about 8 h. A half-wet bed does not treat vapours as a fresh one does.

To know how much of each polar vapour the dryer removes with the water, we have to measure its recovery.

## Simulated breath

Exhaled breath is the hardest humid sample the build will meet, so the gas path is proved on an atmosphere made to resemble it. The build is never connected to a person.

| Property | Range | Source |
| --- | --- | --- |
| Carbon dioxide | 4–6 % | End-tidal range used in clinical capnography |
| Relative humidity | 42–91 % | Measured at the mouth ([Mansour et al. 2020](https://doi.org/10.1016/j.snb.2019.127371)) |
| Temperature | 31–35 °C | The same study |

[![Block diagram: a carbon dioxide blend passes a flow control, a bubbler in a water bath at the dew-point temperature and a warmed line to the inlet of the build; a vapour dose is added by syringe.](../assets/figures/m08-simulated-breath.svg)](../assets/figures/m08-simulated-breath.svg)

Gas that bubbles through water at $$T_d$$ leaves saturated at $$T_d$$. Warmed to $$T$$, its relative humidity is $$p_\mathrm{sat}(T_d)/p_\mathrm{sat}(T)$$. So the bath temperature *is* the dew point: 32.1 °C gives 90 % at 34 °C. Supply more than the build draws and vent the rest, so that the inlet never pulls on the bubbler.

The European Respiratory Society's technical standard specifies how to collect breath and what to report ([Horváth et al. 2017](https://doi.org/10.1183/13993003.00965-2016)). We apply the same discipline to our simulated samples.


> **Variants**
>
> - **Membrane dryer.** No bed to replace, but it needs a dry purge and loses water-soluble vapours ([Lee et al. 2023](https://doi.org/10.3390/chemosensors11030188)).
> - **Dilution.** One part sample to two of dry air needs no dryer at room temperature, at a third of the signal.
> - **No dryer.** Leave the water in and let a four-element array separate it from the vapours, as [stage B8](../build/b8-four-element-array.md) does.
{: .variants-box}

> **How to read a claim**
>
> Where a paper dries or filters its sample, look for the recovery of each analyte, the concentration, exposure time and humidity at which it was measured, the age of the dryer, and a blank run after an exposure. Then ask whether humidity varied independently of the analyte. If every positive sample was humid and every control dry, a classifier may have learned water.
{: .claim-box}

> **Safety**
>
> Use the carbon dioxide blend in a ventilated room and vent the excess away from the bench. Keep mains-powered water baths and heaters clear of the gas line and of spilled water. Never connect the inlet to a person.
{: .safety-box}

## Check yourself

1. Room air is at 25 °C and 50 % relative humidity. Find its water content and dew point.

   <details markdown="1"><summary>Answer</summary>

   $$p_\mathrm{sat}(25) = 3.16$$ kPa, so $$p_w = 1.58$$ kPa and $$y_w = 1.58/101.3 = 1.6$$ %. $$x = \ln(1581/610.94) = 0.951$$, so $$T_d = 243.04 \times 0.951/(17.625 - 0.951) = 13.9$$ °C.
   </details>

2. You dilute the 34 °C, 90 % sample with twice its flow of dry air. Does it condense in a 22 °C tube? Each flow is known to 2 %. How well is the dilution factor known?

   <details markdown="1"><summary>Answer</summary>

   $$p_w = 4.78/3 = 1.59$$ kPa, a dew point of 14.0 °C: no condensation. The sample fraction is $$f = Q_s/(Q_s + Q_d) = 1/3$$, and for independent errors $$u(f)/f = (1-f)\sqrt{0.02^2 + 0.02^2} = 1.9$$ %. Every concentration inherits that.
   </details>

3. On the third exposure in a row, acetone through the dryer reads 104 % of its bypass value. Explain, and name the test.

   <details markdown="1"><summary>Answer</summary>

   The bed is releasing acetone it held from the earlier exposures while passing the new one. Run a blank through the dryer straight after an exposure: the response to the blank is the carry-over.
   </details>

> **Key papers**
>
> - Mansour, Vishinkin, Rihet, Saliba, Fish, Sarfati & Haick (2020), [Measurement of temperature and relative humidity in exhaled breath](https://doi.org/10.1016/j.snb.2019.127371), *Sens. Actuators B* 304, 127371.
> - Horváth et al. (2017), [A European Respiratory Society technical standard: exhaled biomarkers in lung disease](https://doi.org/10.1183/13993003.00965-2016), *Eur. Respir. J.* 49, 1600965.
> - Lee, Dinh, Park, Choi, Kim, Park, Baek, Park, Seo & Kim (2023), [Development of a moisture pretreatment device for the accurate quantitation of water-soluble volatile organic compounds in air](https://doi.org/10.3390/chemosensors11030188), *Chemosensors* 11, 188.
> - Sander (2023), [Compilation of Henry's law constants (version 5.0.0) for water as solvent](https://doi.org/10.5194/acp-23-10901-2023), *Atmos. Chem. Phys.* 23, 10901–12440.
> - Alduchov & Eskridge (1996), [Improved Magnus form approximation of saturation vapor pressure](https://doi.org/10.1175/1520-0450%281996%29035%3C0601:IMFAOS%3E2.0.CO;2), *J. Appl. Meteorol.* 35, 601–609.
> - Greenspan (1977), [Humidity fixed points of binary saturated aqueous solutions](https://doi.org/10.6028/jres.081A.011), *J. Res. Natl. Bur. Stand.* 81A, 89–96.
{: .key-papers}
