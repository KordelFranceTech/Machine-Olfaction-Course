---
layout: course
title: "Design variants"
section: projects
kicker: "Projects · After the reference build works"
meta: "Eight ways to change the build, each with a first test"
---

Change one thing at a time, and only after the stage it touches has passed. Every variant here keeps the envelope of the [reference build](the-device.md): one purchased chip on a removable cartridge, a straight-through flow cell, continuous pumped flow, battery power and benign vapours. Record each attempt in a [design dossier](design-studio.md).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

[![Grid of the eight variants against the part of the build each one changes, with the stage to repeat first.](assets/figures/proj-variant-map.svg)](assets/figures/proj-variant-map.svg)

> **With the ODK**
>
> Variants 1 to 5 and 7 change the film, the readout or the heater, and need the bench build. Variant 8 needs only a sensor on a robot: a kit will do. A kit also makes a second, independent instrument beside the reference build: give both the same steps and compare what each reports. See the [ODK route](odk.md).
{: .odk-box}

## 1 · Other anions and cations

**Changes.** The liquid only: for example [EMIM][OTf], or a pyrrolidinium cation with the [NTf₂]⁻ anion.

**Why.** A different ion pair dissolves the same vapours to a different degree, which is what an array needs. Some cations also widen the stable potential window, at a cost in conductivity. [Wang et al. (2014)](https://doi.org/10.1039/C4AN00839A) built a methane and oxygen sensor on a pyrrolidinium liquid.

**First test.** [Stage B2](build/b2-electrode-and-film.md) with the new density and conductivity, then the three blanks of [stage B3](build/b3-choose-the-potential.md). Water moves the window of every liquid ([O'Mahony et al. 2008](https://doi.org/10.1021/je800678e)).

## 2 · Ionogel films

**Changes.** The film becomes a gel: ionic liquid held in a polymer scaffold such as PVDF-HFP, drop-cast on the same chip.

**Why.** A gel does not flow when a robot tilts or shakes. [Lee et al. (2020)](https://doi.org/10.1039/C9AN02153A) cast gels about 6 µm thick, saw no significant resistance penalty, and measured 1–20 % oxygen with a response under 10 s.

**First test.** B2 impedance on the gel, and again after an hour on its edge. Then the B3 oxygen calibration beside a neat film. Lee et al. used tetrafluoroborate liquids; start with [EMIM][NTf₂], and never heat a wet [BF₄]⁻ gel.

## 3 · Porous-framework composites

**Changes.** The film becomes a purchased porous powder, such as a metal–organic framework, loaded with ionic liquid and pressed into the well.

**Why.** Pores add sorption capacity and can favour molecules by size, while the liquid still carries the current. Ionic liquid inside framework pores stayed conductive at low temperature, with no marked freezing ([Fujie et al. 2015](https://doi.org/10.1039/C5SC01398D)), and such composites change the framework's gas affinities ([Kinik et al. 2017](https://doi.org/10.1002/cssc.201700716)).

**First test.** Those sources report conductivity and separation, not a vapour sensor, so you start on rung 1 of the [evidence ladder](modules/20-system-design-and-evidence.md). Look for a continuous ionic path by impedance (B2), then compare the humidity-step time with a neat film. Weigh the powder in a ventilated enclosure.

## 4 · Capacitive readout

**Changes.** Nothing physical. You track the capacitance of the liquid–gold interface at a set bias, instead of a steady current.

**Why.** Vapours that are neither reduced nor oxidised still change the interface. [Wang et al. (2016)](https://doi.org/10.1021/acs.analchem.5b04677) found that the change in differential capacitance peaks at a potential specific to each gas, and detected sulfur dioxide at parts per billion with under 1.8 % of that signal from each interferent.

**First test.** Inside the window found at B3, record capacitance at five bias potentials in dry nitrogen, during a humidity step, then with ethanol headspace. Do water and ethanol give different patterns across potential?

## 5 · Stepped potential as a virtual array

**Changes.** Firmware only. The electrode cycles through two or three potentials, and you sample at the end of each hold.

**Why.** Each potential acts as a different sensing element in the same film. Double-potential-step chronoamperometry has quantified two gases with one ionic-liquid sensor ([Wang et al. 2014](https://doi.org/10.1039/C4AN00839A)).

**First test.** Hold on the oxygen plateau and at the foot of the wave while stepping oxygen, then carbon dioxide, which reacts with superoxide and reshapes the wave ([Buzzeo et al. 2004](https://doi.org/10.1021/jp031121z)). Check the rank of the two-potential response as in stage B8. The elements share one film, so they share its drift, and each hold must outlast the charging transient.

## 6 · Mixed arrays

**Changes.** One purchased metal-oxide or photoionisation module in the same straight gas path, downstream of the flow cell.

**Why.** A second physical principle can add information that a second film does not. Metal-oxide sensors respond broadly to organic vapours and can be read fast ([Drix & Schmuker 2021](https://doi.org/10.1021/acssensors.0c02006)). A photoionisation detector responds to organic vapours and not to the main gases of air. Robots already carry such electronic noses ([Fan et al. 2019](https://doi.org/10.3390/s19030685)).

**First test.** Add the channel to the B8 rank analysis: does it add a direction, or repeat humidity? Keep it downstream, because a hot oxide surface consumes some of the vapour. Add its heater to the [power budget](modules/20-system-design-and-evidence.md).

## 7 · Warm operation

**Changes.** The heater holds the film above room temperature during measurement, not only during recovery.

**Why.** Viscosity falls on warming, so diffusion and response speed up, and the liquid does not evaporate. [Module 10](modules/10-electronics-and-embedded-systems.md) estimates a 2.3-fold gain at 50 °C. [Jin et al. (2006)](https://doi.org/10.1021/ac0608669) ran seven ionic liquids on quartz microbalances at 120 °C and still saw reversible, proportional responses to organic vapours.

**First test.** Response time and signal at 25, 35 and 45 °C with an [NTf₂]⁻ film. Vapours dissolve less in a warm film, so check that the speed gained exceeds the signal lost. Repeat the B3 blanks at temperature. Never warm a tetrafluoroborate film, and stay under the 50 °C limit in [Scope and safe use](responsible-innovation.md).

## 8 · Active sniffing on a robot

**Changes.** How the robot samples: where the inlet points, how fast the robot moves, and the pump rate. The flow stays continuous.

**Why.** In a plume the information is in the timing of whiffs, and the sampler shapes that timing ([Crimaldi et al. 2022](https://doi.org/10.1007/s10827-021-00798-1); [Module 16](modules/16-olfaction-and-active-sampling.md)). Electronic noses are now built for speed ([Dennler et al. 2024](https://doi.org/10.1126/sciadv.adp1764)), and a 27 g drone has mapped an ethanol source in three dimensions ([Burgués et al. 2019](https://doi.org/10.3390/s19030478)).

**First test.** On the bench, measure response time at two flow rates (stage B5): the gas-path share should fall and the film share should not. Then at stage B9, compare a fixed inlet with one swept across the wind, over repeated trials from the same starts ([Module 17](modules/17-navigation-by-scent.md)).

## After any change

Repeat every stage downstream of the change. Then say which rung of the evidence ladder the variant has reached, and what the next rung would take.
