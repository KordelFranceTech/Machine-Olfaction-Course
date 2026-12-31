---
layout: course
title: "Molecules and measurement"
section: modules
kicker: "Module 01 · Part 1: foundations"
meta: "Graduate · about 3 hours · undergraduate STEM foundations"
math: true
description: "Learn to state exactly what a gas sensor is asked to measure, convert between amount fraction, partial pressure and concentration, and place any sensing technology, including the reference…"
---

**After this module you can** state exactly what a gas sensor is asked to measure, convert between amount fraction, partial pressure and concentration, and place any sensing technology, including the reference build, on a map of what it responds to, how fast, and at what cost in power.

> **Path A · Scentience ODK (recommended)**
>
> Open one ODK export and write the measurand for a labelled compound channel: quantity, documented unit, location, averaging time and conditions. Keep temperature and relative humidity beside it. For a concentration conversion, use pressure only if it is available and documented; otherwise record an independently measured value or label the assumed value. A channel label does not independently establish the composition of a mixture. Start at [O1 · Understand the record](../odk-track.md#o1).
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B0](../build/b0-model-and-parts.md) uses $$c = xP/RT$$ to turn 21 % oxygen into 8.58 mol/m³, the input of the current prediction. [Stage B5](../build/b5-sampling-path.md) measures what the filter and dryer remove between inlet and film. [Stage B7](../build/b7-calibration.md) ties the reported value back to the inlet, with pressure, temperature and humidity recorded.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Say what is measured

If I tell you I smell coffee, you have a fairly good idea of what I mean. How would a machine arrive at the same conclusion? We sample the moving air, convert a molecular interaction into an electrical signal, and interpret that signal as evidence of coffee or, in another setting, a leak. Sampling, transduction, and inference each introduce their own sources of error.

The **measurand** is the quantity you intend to measure ([International Vocabulary of Metrology](https://www.iso.org/sites/JCGM/VIM/JCGM_200e_FILES/MAIN_JCGM_200e/02_e.html)). Write it as one sentence with five slots.

| Slot | Example for the reference build |
| --- | --- |
| Species | Oxygen |
| Quantity and unit | Amount fraction, in percent |
| Where | At the inlet of the flow cell |
| Averaging time | 10 s |
| Conditions | 20–30 °C, dry to 75 % relative humidity |

A request to "detect smell accurately" leaves all five slots blank. How could we design an experiment to tell whether we had succeeded?

[![Five stages from source to reported value; the measurand is defined at the inlet.](../assets/figures/m01-measurement-chain.svg)](../assets/figures/m01-measurement-chain.svg)

Some of the molecules released at the source adhere to the tubing, dissolve in condensed water or are removed by the dryer. Consequently, the fraction $$x'$$ above the film is lower than the fraction $$x$$ at the inlet. By defining the measurand at the inlet, we include these losses in the calibration of the instrument.

Three terms need care. A **vapour** is a gas that can coexist with its own liquid at the working temperature: water and ethanol, not oxygen. A **volatile organic compound** is a carbon-based vapour, which excludes oxygen, carbon dioxide, water and ammonia ([US EPA overview](https://www.epa.gov/indoor-air-quality-iaq/technical-overview-volatile-organic-compounds)). An **odour** is a percept, not a quantity ([Module 18](18-human-machine-alignment.md)).

## Four ways to state an amount

For species A in an ideal gas mixture at total pressure $$P$$ and temperature $$T$$:

$$ x_A = \frac{n_A}{n_\mathrm{total}}, \qquad p_A = x_A P, \qquad c_A = \frac{x_A P}{R T}, \qquad \rho_A = c_A M_A $$

| Quantity | Symbol | Usual units | At fixed composition |
| --- | --- | --- | --- |
| Amount fraction | $$x$$ | %, ppm (µmol/mol), ppb (nmol/mol) | Does not change |
| Partial pressure | $$p$$ | Pa | Follows $$P$$ |
| Amount concentration | $$c$$ | mol/m³ | Follows $$P/T$$ |
| Mass concentration | $$\rho$$ | mg/m³ | Follows $$P/T$$ |

Here $$R = 8.314$$ J/(mol·K) and $$M_A$$ is the molar mass. In an ideal gas, fractions by volume and by amount are the same number, so "ppm by volume" means µmol/mol. "ppm" alone can also mean a mass fraction; say which ([SI Brochure](https://www.bipm.org/en/si-brochure-9)).

**Worked example.** One ppm at 25 °C and 101.325 kPa is $$p = 0.101$$ Pa and

$$ c = \frac{10^{-6} \times 101\,325}{8.314 \times 298.15} = 4.09\times10^{-5}\ \mathrm{mol/m^3} $$

For ethanol (46.07 g/mol) this amounts to 1.88 mg/m³, or $$2.5\times10^{16}$$ molecules of ethanol in a single litre of gas. The difficulty in trace detection lies in how few of these molecules reach the electrode and react there.

[![Amount fraction from 1 ppb to 100 percent, aligned with partial pressure and concentration; the build's test gases sit at the percent level.](../assets/figures/m01-concentration-scales.svg)](../assets/figures/m01-concentration-scales.svg)

*Vapour pressures from the [NIST Chemistry WebBook](https://webbook.nist.gov/chemistry/). Trace sensing lives four to seven decades to the left of the build's test gases.*

**The film counts molecules per volume.** A sensing film responds to $$c$$, not to $$x$$. Oxygen at 21 % in air at 25 °C and 101.325 kPa is

$$ c_g = \frac{0.21 \times 101\,325}{8.314 \times 298.15} = 8.58\ \mathrm{mol/m^3} $$

Now take the instrument to 84 kPa, a typical pressure 1,600 m above sea level. We still have 21 % oxygen, yet at the same temperature we have 17 % fewer molecules per unit volume and 17 % less current. Our percentage reading presupposes the pressure and temperature at which we calibrated the instrument.

**Humidity is a ratio, not a fraction.** Relative humidity is $$p_\mathrm{water}/p_\mathrm{sat}(T)$$, where the saturation pressure $$p_\mathrm{sat}$$ is 3.17 kPa at 25 °C. Room air at 50 % relative humidity is 1.6 % water by volume. Simulated breath, at 42–91 % relative humidity and 31–35 °C, carries 1.9–5.1 %: more water than carbon dioxide.

**Wet and dry basis.** A fraction can be stated with water in the denominator or without it:

$$ x_\mathrm{dry} = \frac{x_\mathrm{wet}}{1 - x_\mathrm{water}} $$

A wet-basis reading of 2.00 ppm in a gas containing 4 % water becomes 2.08 ppm dry. In our calculation we removed only the water. A dryer also removes some of the analyte, a loss we must measure.

## A map of gas-sensor technologies

Six families cover almost every gas sensor you will meet ([Röck et al. 2008](https://doi.org/10.1021/cr068121q)). They differ in what produces the signal, and so in what they can and cannot see.

| Family | The signal is | Responds to | Main weakness |
| --- | --- | --- | --- |
| Electrochemical | Current from oxidising or reducing the gas at an electrode | Electroactive gases, such as oxygen | Electrolyte ages; other electroactive gases interfere ([Silvester 2019](https://doi.org/10.1016/j.coelec.2019.03.001)) |
| Metal oxide | Resistance of an oxide heated to 200–400 °C | Most reducing and oxidising gases, with little discrimination | Humidity and drift ([Vergara et al. 2012](https://doi.org/10.1016/j.snb.2012.01.074); [Dennler et al. 2022](https://doi.org/10.1016/j.snb.2022.131668)) |
| Photoionisation | Ion current after an ultraviolet lamp ionises the gas | Molecules that a 10.6 eV photon can ionise: most organic vapours; not oxygen, carbon dioxide or water | No selectivity; humidity lowers the signal; the lamp window fouls |
| Optical absorption | Infrared light absorbed at wavelengths set by the molecule | Molecules with an infrared band, such as carbon dioxide; not oxygen or nitrogen | Sensitivity needs path length, hence size |
| Mass-sensitive | Frequency of a coated quartz or surface-wave resonator | Any vapour that the coating absorbs | The coating sets selectivity, and ages |
| Biological | Electrical or optical response from receptors, cells or tissue | Odorants that interact with the biological preparation | Stability and reproducibility depend on the preparation ([Deng & Nakamoto 2023](https://doi.org/10.3390/bios13121000)) |

An electrical output alone does not make a sensor electrochemical. The resistance of a hot oxide and the current across an electrode–electrolyte interface arise from different physical processes.

**Alignment.** Which of the physical quantities in the table tells us what coffee smells like? To relate any of them to the words we use to describe an odour, we need a model whose agreement with human perception we can test ([Module 18](18-human-machine-alignment.md#two-readers-of-one-molecule)).

[![Response time and sensing-element power of six sensor families and the reference build.](../assets/figures/m01-technology-ranges.svg)](../assets/figures/m01-technology-ranges.svg)

*Indicative ranges for packaged parts in each class, from vendor datasheets and the reviews cited. Check the datasheet of the part you buy.*

Speed is partly a property of the package and the processing, not only of the physics. Metal-oxide sensors that take seconds as sold have classified odour pulses tens of milliseconds long under fast heater control ([Dennler et al. 2024](https://doi.org/10.1126/sciadv.adp1764); [Drix & Schmuker 2021](https://doi.org/10.1021/acssensors.0c02006)).

## The reference build on the map

In the electrochemical reference build we cover a gold electrode with a film of ionic liquid, here a salt that is liquid at room temperature. By measuring current at a fixed potential (amperometry) we detect only electroactive gases. By measuring the film's response to a small alternating voltage (impedance) we can detect any vapour that alters the film.

| Property | Reference build | Set by | Module |
| --- | --- | --- | --- |
| Responds to | Oxygen by amperometry; water, ethanol, acetone and isopropanol by impedance | Electrode potential; film chemistry | [02](02-thermodynamics-and-redox.md), [05](05-ionic-liquids-and-materials.md) |
| Speed | 1 to 7 s for a 27 µm film | Thickness squared over diffusion coefficient | [03](03-transport-and-partitioning.md) |
| Power | Tens of microwatts in the cell: about 27 µA at about a volt, and no heater | Current times voltage | [10](10-electronics-and-embedded-systems.md) |
| Main weakness | Humidity changes the film and narrows its stable potential window ([O'Mahony et al. 2008](https://doi.org/10.1021/je800678e)) | Water uptake | [05](05-ionic-liquids-and-materials.md), [08](08-humidity-filtration-and-conditioning.md) |

The reference build responds faster than a commercial electrochemical cell because the ionic-liquid film needs no membrane ([Buzzeo et al. 2004](https://doi.org/10.1021/ac040042w)). It draws less than a thousandth of the power of a heated oxide. Once we consider how far a robot travels while awaiting a reading, however, the speed advantage of a photoionisation detector or a well-driven metal-oxide sensor becomes apparent ([Module 16](16-olfaction-and-active-sampling.md)). Since everything entering the film affects its impedance, selectivity must come from the film chemistry, an array or timing ([Module 13](13-arrays-and-selectivity.md)).

> **Did you know?**
>
> [![Two groups of three bars: the same three sensors respond to odour A and to odour B with different relative heights.](../assets/figures/fact-first-electronic-nose.svg){: .fact-art}](../assets/figures/fact-first-electronic-nose.svg)
>
> The first electronic nose tested an idea about biology. In 1982 Persaud and Dodd built a nose from a few broadly tuned semiconductor sensors and showed it could tell a wide variety of odours apart, evidence that discrimination does not need highly specific receptors. An array of unselective films rests on the same idea.
>
> Source: [Persaud & Dodd 1982](https://doi.org/10.1038/299352a0), *Nature*.
> {: .fact-source}
{: .fact-box}


> **Variants**
>
> - **Metal-oxide array.** Where speed matters more than power, as on a 27 g drone ([Burgués et al. 2019](https://doi.org/10.3390/s19030478)).
> - **Insect antenna.** A living antenna as the front end of a small aircraft ([Anderson et al. 2020](https://doi.org/10.1088/1748-3190/abbd81)).
{: .variants-box}

> **How to read a claim**
>
> Before believing a sensitivity or a detection limit, find four things: the unit and its basis (amount or mass, wet or dry); the temperature, pressure and humidity of the test; where the concentration was defined (cylinder, source or sensor); and how the limit was computed ([Burgués et al. 2018](https://doi.org/10.1016/j.aca.2018.01.062)).
{: .claim-box}

## Check yourself

1. A cylinder is certified at 5.0 % carbon dioxide. What are its partial pressure and concentration in a flow cell at 30 °C and 95 kPa?

   <details markdown="1"><summary>Answer</summary>

   $$p = 0.05 \times 95 = 4.75$$ kPa. $$c = 0.05 \times 95\,000/(8.314 \times 303.15) = 1.88$$ mol/m³, which is 8 % below the 2.04 mol/m³ of the same mixture at 25 °C and 101.325 kPa.
   </details>

2. A paper reports "a detection limit of 0.5 ppm". What do you need before comparing it with a value in µg/m³?

   <details markdown="1"><summary>Answer</summary>

   The species and its molar mass; whether ppm is by amount or by mass; temperature and pressure; wet or dry basis; and how the limit was defined. Converting units does not make two limits comparable.
   </details>

3. Simulated breath at 34 °C and 90 % relative humidity enters a flow cell at 25 °C. Saturation pressures are 5.32 kPa at 34 °C and 3.17 kPa at 25 °C. What happens?

   <details markdown="1"><summary>Answer</summary>

   The water partial pressure is $$0.9 \times 5.32 = 4.79$$ kPa, above saturation at 25 °C, so water condenses in the cell and takes soluble vapours with it. Keep the path above the dew point, about 32 °C, or dry the sample ([Module 08](08-humidity-filtration-and-conditioning.md)).
   </details>

> **Key papers**
>
> - Deng & Nakamoto (2023), [Biosensors for odor detection: a review](https://doi.org/10.3390/bios13121000), *Biosensors* 13, 1000. Compare organ, cell and receptor approaches.
> - Persaud & Dodd (1982), [Analysis of discrimination mechanisms in the mammalian olfactory system using a model nose](https://doi.org/10.1038/299352a0), *Nature* 299, 352–355.
> - Röck, Barsan & Weimar (2008), [Electronic nose: current status and future trends](https://doi.org/10.1021/cr068121q), *Chem. Rev.* 108, 705–725.
> - Burgués, Jiménez-Soto & Marco (2018), [Estimation of the limit of detection in semiconductor gas sensors through linearized calibration models](https://doi.org/10.1016/j.aca.2018.01.062), *Anal. Chim. Acta* 1013, 13–25.
> - Silvester (2019), [New innovations in ionic liquid–based miniaturised amperometric gas sensors](https://doi.org/10.1016/j.coelec.2019.03.001), *Curr. Opin. Electrochem.* 15, 7–17.
> - Dennler et al. (2024), [High-speed odor sensing using miniaturized electronic nose](https://doi.org/10.1126/sciadv.adp1764), *Sci. Adv.* 10, eadp1764.
{: .key-papers}
