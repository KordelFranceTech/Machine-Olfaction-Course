---
layout: course
title: "What you will build"
kicker: "Path B · The independent reference build"
meta: "One instrument, ten stages. Every module explains one decision in it."
math: true
description: "Path B is organised around one instrument, the reference build: a hand-held electrochemical vapour sensor that you assemble and test in ten stages, with a synthetic dataset for each."
---

Path B is organised around one instrument, the **reference build**: a hand-held electrochemical vapour sensor that you assemble and test in ten stages. No bench? Every stage ships a synthetic dataset, so you can do the same analysis without hardware. Most students should start with [Path A, the Scentience ODK](odk.md), which runs the same scientific progression on ready-to-use hardware with an app and APIs. Build this instrument when you want to understand, and measure, every layer yourself.

The reference build below teaches generic electrochemical methods. Its materials, geometry, operating settings and numerical targets do not describe the ODK's internal design. Use the [ODK experiment checkpoints](odk-track.md) to evaluate your kit recordings.

[![Block diagram of the reference build from sample inlet to calibrated reading, each block labelled with its build stage.](assets/figures/device-signal-chain.svg)](assets/figures/device-signal-chain.svg)

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## How it senses

A thin film of room-temperature ionic liquid covers a gold interdigitated electrode. Vapour dissolves in the film and diffuses to the gold. Two readouts are then possible.

**Amperometry.** Hold the electrode at a potential where the target is reduced or oxidised, and measure the current. Only electroactive targets respond. For a film of thickness $$L$$ over electrode area $$A$$, the diffusion-limited steady current is

$$ i_\mathrm{ss} = \frac{n F A D K c_g}{L} $$

where $$n$$ is electrons per molecule, $$F$$ the Faraday constant, $$D$$ the diffusion coefficient in the film, $$K$$ the film-to-gas partition coefficient and $$c_g$$ the gas-phase concentration.

**Impedance.** Apply a small alternating voltage and track the film's resistance and the capacitance at the gold surface. Any vapour that changes the film responds, electroactive or not. Selectivity then has to come from somewhere else: the film chemistry, an array, or timing.

Separate what happens at the interface from what a recorded pattern lets you conclude. [Module 04](modules/04-electrode-interfaces.md#four-claims-that-need-different-tests) gives a test for each step: interfacial rearrangement, uptake, charge transfer and classification. None of these is established merely by observing the others.

[![Cross-section: gold fingers on a substrate under an ionic-liquid film held by a rim; vapour partitions in, diffuses down and reacts.](assets/figures/device-sensing-element.svg)](assets/figures/device-sensing-element.svg)

## Design values and where they come from

Each value below is derived in the module listed and tested in the stage listed. Where the literature gives no number for this exact arrangement, the value is a starting point that you confirm by measurement.

| Decision | Reference build | Basis | Module · stage |
| --- | --- | --- | --- |
| Electrode | Purchased gold interdigitated chip; a three-electrode gold chip for finding potentials | Vendor datasheet; [Silvester 2019](https://doi.org/10.1016/j.coelec.2019.03.001) | [04](modules/04-electrode-interfaces.md) · [B2](build/b2-electrode-and-film.md) |
| Ionic liquid | [EMIM][NTf₂] first; [EMIM][BF₄] as a contrasting second film | Property data from NIST ILThermo | [05](modules/05-ionic-liquids-and-materials.md) · [B2](build/b2-electrode-and-film.md) |
| Film | 1 µL in a 37 mm² well: 27 µm. Up to 5 µL: 135 µm | Geometry; response time $$L^2/D$$ | [03](modules/03-transport-and-partitioning.md), [05](modules/05-ionic-liquids-and-materials.md) · [B2](build/b2-electrode-and-film.md) |
| Operating potential | Not fixed in advance. Found by voltammetry in nitrogen, in air, then with the target | [Buzzeo 2003](https://doi.org/10.1021/jp0304834); [O'Mahony 2008](https://doi.org/10.1021/je800678e) | [06](modules/06-electrochemical-methods.md) · [B3](build/b3-choose-the-potential.md) |
| Readout | Chronoamperometry and impedance, picoamps to microamps | Commercial module, or an open design: [DStat](https://doi.org/10.1371/journal.pone.0140349), [CheapStat](https://doi.org/10.1371/journal.pone.0023783), [KickStat](https://doi.org/10.3390/s20082407), [ABE-Stat](https://doi.org/10.1149/2.0061909jes) | [10](modules/10-electronics-and-embedded-systems.md) · [B1](build/b1-potentiostat-check.md) |
| Sensor module | Removable cartridge on spring contacts; a rim retains the film | Contact resistance, leakage and capillary retention, worked from first principles | [09](modules/09-sample-storage-and-modularity.md) · [B4](build/b4-cartridge-and-contacts.md) |
| Gas path | Inlet, particle filter (about 1 µm), dryer with bypass, straight-through flow cell | [Horváth 2017](https://doi.org/10.1183/13993003.00965-2016); recovery measured, not assumed | [07](modules/07-sampling-and-fluidics.md), [08](modules/08-humidity-filtration-and-conditioning.md) · [B5](build/b5-sampling-path.md) |
| Breath inlet (optional) | Purchased single-use mouthpiece, one-way valve and in-line filter; side-stream port; pressure sensor for breath validity | [ATS/ERS 2005](https://doi.org/10.1164/rccm.200406-710ST); tested with a breath simulator only | [07](modules/07-sampling-and-fluidics.md#a-breath-inlet-is-a-sampling-system) · [B5](build/b5-sampling-path.md#breath-inlet-extension) |
| Stored sample | Purchased low-pressure sampling bag with identified ports, closures and a complete sample history | Material, humidity and fill fraction affect storage; test a matched blank and fresh references | [09](modules/09-sample-storage-and-modularity.md#from-capture-to-replay) · [B5](build/b5-sampling-path.md#stored-sample-check) |
| Test atmospheres | Dry gas, humid air, and simulated breath: 4–6 % CO₂, 42–91 % relative humidity, 31–35 °C | [Mansour 2020](https://doi.org/10.1016/j.snb.2019.127371) for humidity and temperature; clinical capnography for CO₂ | [08](modules/08-humidity-filtration-and-conditioning.md), [12](modules/12-breath-sensing-and-clinical-evidence.md) · [B5](build/b5-sampling-path.md) |
| Base | Microcontroller, radio, data log, low-power heater to speed film recovery | Datasheets | [10](modules/10-electronics-and-embedded-systems.md) · [B6](build/b6-base-electronics.md) |
| Systems around the base | Store-and-forward log, encrypted records, operator signals, self-check on a dummy cell, a measured power budget | Each block is tested by breaking it | [10](modules/10-electronics-and-embedded-systems.md#the-rest-of-the-base-unit) · [B6](build/b6-base-electronics.md#systems-checks) |
| Decision output | Separate acquisition, validity and event states; thresholds fixed before evaluation | Timestamped replay, held-out event counts and recovery checks | [10](modules/10-electronics-and-embedded-systems.md#acquisition-and-decisions-are-separate-state-machines) · [B6](build/b6-base-electronics.md#test-the-decision-and-recovery-workflow) |
| Calibration | Blanks and low-level replicates; detection limit from the blank distribution | [Burgués 2018](https://doi.org/10.1016/j.aca.2018.01.062) | [11](modules/11-calibration-and-uncertainty.md) · [B7](build/b7-calibration.md) |
| Array | Four elements: one redundant pair, one diverse pair | Rank and shared-error analysis | [13](modules/13-arrays-and-selectivity.md) · [B8](build/b8-four-element-array.md) |
| On a robot | Two units; compare arrival times, then search | [Schmuker 2016](https://doi.org/10.1016/j.snb.2016.05.098); [Kowadlo & Russell 2008](https://doi.org/10.1177/0278364908095118) | [16](modules/16-olfaction-and-active-sampling.md), [17](modules/17-navigation-by-scent.md), [19](modules/19-multimodal-fusion.md) · [B9](build/b9-two-units-on-a-mobile-base.md) |

[![Four panels of design values from the table: film thickness against film volume, 27 micrometres at 1 microlitre and 135 at 5; response time growing as thickness squared, 25 times longer at 5 microlitres; the simulated-breath window of temperature and humidity; and the four-element array as a redundant pair and a diverse pair.](assets/figures/device-design-values.svg)](assets/figures/device-design-values.svg)

*Calculated from the table. Film thickness is volume over well area, and response time goes as thickness squared: five times the film is 25 times slower. Below: the test atmospheres and the four-element array.*

## Parts by class

Buy by class, not by brand. Each stage page gives the specification that matters.

| Class | What to look for | First used |
| --- | --- | --- |
| Electrodes | Gold interdigitated chip; screen-printed or thin-film gold three-electrode chip with a silver quasi-reference | B2, B3 |
| Ionic liquids | [EMIM][NTf₂] and [EMIM][BF₄], at least 98 % pure, low halide, with a water-content certificate | B2 |
| Dispensing | Positive-displacement pipette, 0.5–10 µL. Air-displacement pipettes under-deliver viscous liquids | B2 |
| Potentiostat | Current ranges from nanoamps to 100 µA; impedance to at least 100 kHz | B1 |
| Cartridge and cell | Printed or machined carrier, gasket, spring-loaded pins, flow lid with one straight channel | B4 |
| Gas handling | Diaphragm pump, flow meter, PTFE tubing, particle filter, silica-gel dryer, humidity and temperature sensor | B5 |
| Sample storage | Purchased gas-sampling bags, compatible rated closures and valves, sample labels | B5 |
| Electronics | Microcontroller with radio, heater driver, battery and charger | B6 |
| Test gases | Dry nitrogen, dry air, a CO₂ blend, saturated-salt humidity jars; ethanol, acetone and isopropanol headspace | B3–B7 |

[![Exploded side view: flow lid with a straight channel, gasket, removable cartridge with electrode chip and film, spring contacts, base electronics.](assets/figures/device-exploded-view.svg)](assets/figures/device-exploded-view.svg)

## Ten stages

<ul class="stage-grid">
  <li><span class="stage-id">B0</span><strong><a href="{{ '/build/b0-model-and-parts.html' | relative_url }}">Model and parts</a></strong><p>Predict the oxygen current within a factor of two before buying anything.</p></li>
  <li><span class="stage-id">B1</span><strong><a href="{{ '/build/b1-potentiostat-check.html' | relative_url }}">Potentiostat on a dummy cell</a></strong><p>Recover a known resistor and capacitor within 2 %. Record the noise floor.</p></li>
  <li><span class="stage-id">B2</span><strong><a href="{{ '/build/b2-electrode-and-film.html' | relative_url }}">Electrode and film</a></strong><p>A film of known thickness whose resistance and response time match prediction.</p></li>
  <li><span class="stage-id">B3</span><strong><a href="{{ '/build/b3-choose-the-potential.html' | relative_url }}">Choose the potential</a></strong><p>Three blanks, one operating potential, one oxygen calibration.</p></li>
  <li><span class="stage-id">B4</span><strong><a href="{{ '/build/b4-cartridge-and-contacts.html' | relative_url }}">Cartridge and contacts</a></strong><p>Twenty insertions without a change in contact resistance or a leak.</p></li>
  <li><span class="stage-id">B5</span><strong><a href="{{ '/build/b5-sampling-path.html' | relative_url }}">Sampling path</a></strong><p>Measured recovery of each vapour through filter and dryer.</p></li>
  <li><span class="stage-id">B6</span><strong><a href="{{ '/build/b6-base-electronics.html' | relative_url }}">Base electronics</a></strong><p>An eight-hour unattended log with timestamps and fault flags.</p></li>
  <li><span class="stage-id">B7</span><strong><a href="{{ '/build/b7-calibration.html' | relative_url }}">Calibration</a></strong><p>A detection limit from blanks, checked on a different day.</p></li>
  <li><span class="stage-id">B8</span><strong><a href="{{ '/build/b8-four-element-array.html' | relative_url }}">Four-element array</a></strong><p>Separate two vapours from humidity on a day the model has not seen.</p></li>
  <li><span class="stage-id">B9</span><strong><a href="{{ '/build/b9-two-units-on-a-mobile-base.html' | relative_url }}">Two units on a mobile base</a></strong><p>Reach a source in a fan-driven plume in repeated trials.</p></li>
</ul>

The [build track](build-ladder.md) gives every stage's acceptance test.

## What stays out

Labs use oxygen, carbon dioxide, water vapour, ethanol, acetone and isopropanol. The reference build is not a medical device and is never tested on people; its sampling path is validated with simulated breath. Read [scope and safe use](responsible-innovation.md) before you order anything.

> **Key papers**
>
> - Silvester (2019), [New innovations in ionic liquid–based miniaturised amperometric gas sensors](https://doi.org/10.1016/j.coelec.2019.03.001), *Curr. Opin. Electrochem.* 15, 7–17.
> - Buzzeo, Hardacre & Compton (2004), [Use of room temperature ionic liquids in gas sensor design](https://doi.org/10.1021/ac040042w), *Anal. Chem.* 76, 4583–4588.
> - Rehman & Zeng (2012), [Ionic liquids as green solvents and electrolytes for robust chemical sensor development](https://doi.org/10.1021/ar200330v), *Acc. Chem. Res.* 45, 1667–1677.
> - Wang et al. (2016), [Highly sensitive capacitive gas sensing at ionic liquid–electrode interfaces](https://doi.org/10.1021/acs.analchem.5b04677), *Anal. Chem.* 88, 1959–1964.
{: .key-papers}
