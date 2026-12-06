---
layout: course
title: "Design variants"
section: projects
kicker: "Projects · After the reference build works"
meta: "A design-space map and thirteen examples, each with a first test"
description: "Change one thing at a time, and only after the stage it touches has passed. The variants below extend the reference build using purchased electrodes or sensor modules, planar cartridges, a…"
---

Change one thing at a time, and only after the stage it touches has passed. The variants below extend the [reference build](the-device.md) using purchased electrodes or sensor modules, planar cartridges, a straight-through flow cell per unit, continuous pumped flow and benign test atmospheres. Record each attempt in a [design dossier](design-studio.md). These are independent teaching instruments; the material, electronic and mechanical variants are not instructions for modifying or reproducing the ODK.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

[![Grid of the eight variants against the part of the build each one changes, with the stage to repeat first.](assets/figures/proj-variant-map.svg)](assets/figures/proj-variant-map.svg)

*The figure maps Variants 1–8. Variants 9–13 below extend sample collection, packaging, distributed measurement, a breath inlet and self-checking nodes.*

> **Path A · With the Scentience ODK**
>
> Variants 1 to 5 and 7 change the reference build's film, readout or heater; they are not ODK modifications. Adapt Variant 8 through external placement and robot motion within the kit's documented operating conditions, measuring the effect. A comparison with another instrument needs its own alignment, units and reference measurements; neither device is ground truth by default. See [O6](odk-track.md#o6).
{: .odk-box}

## A map of the design space

A list of examples cannot exhaust every useful derivative. Use these axes to propose another one, then state which physical assumption it changes and which observation could reject it. Combining two improvements can also combine their errors; verify each change separately before testing the combination.

| Axis | Alternatives to compare | First evidence needed |
| --- | --- | --- |
| Chemistry | Cation, anion, neat liquid, gel or porous composite | Phase state, conductivity, stability and independently referenced response |
| Geometry | Purchased electrode spacing, film area, thickness and support | Cell constant, dose reproducibility and response time |
| Readout | Current, impedance, capacitance or a sequence of operating potentials | Blanks, noise bandwidth and identifiable parameters |
| Sampling | Direct flow, conditioned flow, a side-stream breath inlet or a separately stored sample | Delay, analyte recovery, background and holding time |
| Conditioning | Filter material, drying, dilution or a warmed external path | What is removed, what is delayed and whether condensation occurs |
| Array | Redundant elements, diverse materials or another sensing principle | Shared error, rank and performance on held-out conditions |
| Recovery | Passive purge or permitted temperature-controlled regeneration | Baseline **and** reference response after cooling |
| Packaging and placement | Bench, hand-held, worn, fixed mount, vehicle, ground robot or drone | Air access, temperature, vibration and spatial/temporal sampling |
| Fabrication | Drop-cast, spin-coated or dispensed films; printed or machined carriers | Dose and thickness repeatability across a batch |
| Power and link | Battery, USB, vehicle supply or solar; Bluetooth, Wi-Fi, cellular or mesh | Measured average and peak current; records that survive a lost link |
| Computation | Threshold, statistical classifier, distributed map or active search | A simpler baseline, independent ground truth and a held-out trial |

The numbered examples supply starting points, not promised performance. The [modules](modules/index.md) provide the models; each proposed variant needs its own measurements.

## 1 · Other anions and cations

**Changes.** The liquid only: for example [EMIM][OTf], or a pyrrolidinium cation with the [NTf₂]⁻ anion.

**Why.** A different ion pair dissolves the same vapours to a different degree, which is what an array needs. Some cations also widen the stable potential window, at a cost in conductivity. [Wang et al. (2014)](https://doi.org/10.1039/C4AN00839A) built a methane and oxygen sensor on a pyrrolidinium liquid.

**First test.** [Stage B2](build/b2-electrode-and-film.md) with the new density and conductivity, then the three blanks of [stage B3](build/b3-choose-the-potential.md). Water moves the window of every liquid ([O'Mahony et al. 2008](https://doi.org/10.1021/je800678e)).

## 2 · Ionogel films

**Changes.** The film becomes a gel: ionic liquid held in a polymer scaffold such as PVDF-HFP, drop-cast on the same chip.

**Why.** A gel does not flow when a robot tilts or shakes. [Lee et al. (2020)](https://doi.org/10.1039/C9AN02153A) cast gels about 6 µm thick, saw no significant resistance penalty, and measured 1–20 % oxygen with a response under 10 s.

**First test.** B2 impedance on the gel, and again after an hour on its edge. Then the B3 oxygen calibration beside a neat film. Lee et al. used tetrafluoroborate liquids; start with [EMIM][NTf₂], and never heat a wet [BF₄]⁻ gel.

[![Side-view sketch of a film on a flat chip: a neat ionic liquid and an ionogel look alike lying flat; on edge the neat liquid gathers at the lower end and the gel keeps its even thickness.](assets/figures/proj-gel-on-edge.svg)](assets/figures/proj-gel-on-edge.svg)

*Sketch, not to scale. The first test asks whether the film on its edge is still the film you measured flat.*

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

[![Curve of the estimated speed of diffusion in a warmed film relative to 25 °C: 1.4 times at 35 °C, 2.0 times at 45 °C and 2.3 times at the 50 °C limit.](assets/figures/proj-warm-speed.svg)](assets/figures/proj-warm-speed.svg)

*Calculated from the two viscosities in Module 10, joined by an Arrhenius curve, with diffusion taken as proportional to temperature over viscosity. An estimate to test, not a measurement.*

**First test.** Response time and signal at 25, 35 and 45 °C with an [NTf₂]⁻ film. Vapours dissolve less in a warm film, so check that the speed gained exceeds the signal lost. Repeat the B3 blanks at temperature. Never warm a tetrafluoroborate film, and stay under the 50 °C limit in [Scope and safe use](responsible-innovation.md).

## 8 · Active sniffing on a robot

**Changes.** How the robot samples: where the inlet points, how fast the robot moves, and the pump rate. The flow stays continuous.

**Why.** In a plume the information is in the timing of whiffs, and the sampler shapes that timing ([Crimaldi et al. 2022](https://doi.org/10.1007/s10827-021-00798-1); [Module 16](modules/16-olfaction-and-active-sampling.md)). Electronic noses are now built for speed ([Dennler et al. 2024](https://doi.org/10.1126/sciadv.adp1764)), and a 27 g drone has mapped an ethanol source in three dimensions ([Burgués et al. 2019](https://doi.org/10.3390/s19030478)).

**First test.** On the bench, measure response time at two flow rates (stage B5): the gas-path share should fall and the film share should not. Then at stage B9, compare a fixed inlet with one swept across the wind, over repeated trials from the same starts ([Module 17](modules/17-navigation-by-scent.md)).

## 9 · Capture now, measure later

**Changes.** Add the detachable, purchased sampler from [Module 09](modules/09-sample-storage-and-modularity.md#from-capture-to-replay). The instrument stays at the bench while labelled test samples are collected elsewhere.

**Why.** Separating collection from analysis makes location easier to vary, but introduces a storage experiment. [Mochalski et al. (2013)](https://doi.org/10.1039/C2AN36193K) tested how bag material, humidity and fill fraction affect sample stability. Those variables must travel with the sample record.

**First test.** Complete the [B5 stored-sample check](build/b5-sampling-path.md#stored-sample-check) with a short holding time, a matched blank and fresh references. Vary one storage condition and repeat. Reject a holding time that fails the application's predeclared recovery or background requirement; do not transfer a result from one vapour to another.

## 10 · Portable and fixed enclosures

**Changes.** Place the independent build in an ordinary purchased enclosure with a defined inlet and outlet, or mount the same unit at a known fixed position. Retain access for cartridge exchange and strain relief for electrical and fluidic connections.

| Form | What changes most | Check first |
| --- | --- | --- |
| Hand-held | Grip heat and motion reach the cell | Blank while held and while moved |
| Worn | The unit samples the wearer's own air and warmth | Blank on a mannequin, then worn |
| Fixed mount | Months unattended; dust and weather | Filter loading and drift against a reference |
| Vehicle | Vibration, a noisy supply, its own exhaust | Noise floor with the engine running |
| Drone | Rotor wash dilutes and redirects the plume ([Burgués et al. 2019](https://doi.org/10.3390/s19030478)) | Response with rotors on and off at a fixed source |

**Why.** Packaging is another part of the sampling path and thermal budget. The residence-time model in [Module 07](modules/07-sampling-and-fluidics.md) and the power model in [Module 10](modules/10-electronics-and-embedded-systems.md) predict effects that can be checked without changing the sensing chemistry.

**First test.** Repeat a blank and reference step before and after enclosure installation. Log internal and inlet temperature, actual flow and the delay of the complete chain. Repeat at each orientation intended for use and after ordinary handling. Then redo B4 contacts/seal and B6 power/fault checks. A convenient enclosure passes only if it preserves the experiment's requirements.

## 11 · A network of known sampling positions

**Changes.** Use two or more complete independent units at surveyed positions, or replay recordings with known positions into a shared map. Keep each unit's identity, calibration, clock and response-time estimate.

[![Position against time: three fixed units are vertical lines, one moving unit is a zigzag across the site, and three short events are caught by one design, by the other, or by neither.](assets/figures/proj-network-space-time.svg)](assets/figures/proj-network-space-time.svg)

*Schematic. A fixed unit samples one place at all times; a moving unit samples every place, each at a different time. A short event is caught only where a line passes through it.*

**Why.** A network observes several places at once, while a moving instrument samples them at different times. Distributed mapping methods address this aggregation problem ([Zhu et al. 2019](https://doi.org/10.3390/s19071524)). A gas map and chemical identification are separate inference tasks ([Hernandez Bennetts et al. 2014](https://doi.org/10.3390/s140917331)).

**First test.** Compare one unit with the combined network on the same held-out source locations and time budget. Include a no-source run, a missing node and a deliberately shifted clock. Measure map error or localisation error against independently known test conditions, with uncertainty for unsampled regions. The strongest channel or shortest delay alone is not a unique position estimate. Use the [Module 17](modules/17-navigation-by-scent.md#map-instead-of-seek) baseline before a more complex model. The [fixed-network case study](applications.md#industrial-networks) works one synthetic example, with a cross-check that flags a drifting node.

## 12 · A side-stream breath inlet

**Changes.** Put the inlet of [Module 07](modules/07-sampling-and-fluidics.md#a-breath-inlet-is-a-sampling-system) in front of the gas path: purchased single-use mouthpiece, one-way valve, in-line filter, pressure sensor and a side-stream port. Nothing downstream changes.

**Why.** The person, not the pump, sets the exhalation flow. A side stream gives the film its calibrated flow, and the pressure record says whether each exhalation was valid ([ATS/ERS 2005](https://doi.org/10.1164/rccm.200406-710ST)).

**First test.** The [B5 breath-inlet extension](build/b5-sampling-path.md#breath-inlet-extension), with a breath simulator. Use with people is a study that needs an approved protocol ([Module 12](modules/12-breath-sensing-and-clinical-evidence.md)).

## 13 · A fixed node that looks after itself

**Changes.** Add the systems of [Module 10](modules/10-electronics-and-embedded-systems.md#the-rest-of-the-base-unit) to one unit: store-and-forward logging, encrypted records, a self-check on a dummy cell, a small solar panel and a surveyed position.

**Why.** A network is only as good as its least-attended node. A node that reports its own faults turns silent drift into a logged event.

**First test.** The [B6 systems checks](build/b6-base-electronics.md#systems-checks), then a week outdoors beside a second unit that is serviced daily. Compare their blanks and reference steps.

## After any change

Repeat every stage downstream of the change. Then say which rung of the evidence ladder the variant has reached, and what the next rung would take.
