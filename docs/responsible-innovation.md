---
layout: course
title: "Scope and safe use"
section: projects
kicker: "Projects · Read before you order anything"
meta: "Five minutes · applies to every stage and every variant"
description: "The reference build is a teaching instrument for benign vapours. Your institution's safety rules and each supplier's safety data sheet come before anything on this page."
---

The reference build is a teaching instrument for benign vapours. Your institution's safety rules and each supplier's safety data sheet come before anything on this page.

## What the build is not

- **Not a medical device.** It is never tested on people. Breath work uses simulated breath: 4–6 % CO₂, 42–91 % relative humidity, 31–35 °C. No reading is a diagnosis.
- **Not safety equipment.** Do not rely on it to warn of low oxygen, a leak or a fire.
- **Benign analytes only.** Oxygen, carbon dioxide, water vapour, ethanol, acetone and isopropanol. Do not prepare or test toxic, explosive or narcotic vapours.

> **Did you know?**
>
> [![A concentration scale for hydrogen sulfide: the smell is first noticed between 0.01 and 1.5 parts per million and is lost within minutes at 100.](assets/figures/fact-smell-switch-off.svg){: .fact-art}](assets/figures/fact-smell-switch-off.svg)
>
> A nose is not safety equipment either. Hydrogen sulfide smells of rotten eggs from about 0.01 ppm, yet at 100 ppm the sense of smell is lost within 2 to 15 minutes. The warning stops at the level where it matters most, which is why industry uses certified gas detectors and why this course never asks you to make the gas.
>
> Source: [OSHA, Hydrogen sulfide: hazards](https://www.osha.gov/hydrogen-sulfide/hazards).
> {: .fact-source}
{: .fact-box}

## If you use a kit

The same limits hold on the [ODK route](odk.md). Begin with ordinary ambient observations and follow the supplied operating guidance. The ODK represents gases in the environment; it is not a laboratory analytical instrument, a medical device or safety equipment for this course. Its compound list is not an instruction to generate those gases.

Use a supervised, approved protocol for any deliberately introduced vapour. A nominal concentration calculated from a liquid dose and a container volume is not a measured concentration or a safety guarantee. The [ODK track](odk-track.md) provides data-only alternatives when suitable facilities or independent reference measurements are unavailable.

Local recording and the app's edge model are sufficient to begin. Keep raw exports local unless you deliberately share them; a cloud-model request sends its selected inputs to a remote service. Record the inference mode and avoid including personal information in shared recordings or images.

## Chemicals and gases

| Hazard | Rule |
| --- | --- |
| Imidazolium ionic liquids irritate skin and eyes | Gloves and eye protection; no skin contact; work over a tray |
| Tetrafluoroborate films can release hydrogen fluoride when wet or heated ([Freire et al. 2010](https://doi.org/10.1021/jp903292n)) | Store dry; never heat; discard a film that has been wet |
| Ethanol, acetone and isopropanol vapours are flammable | Small volumes, closed containers, a ventilated room, away from the heater |
| Compressed nitrogen and carbon dioxide displace air | Cylinder secured upright; a regulator made for the gas; leak-check; ventilated room; vent the cell outlet away from the bench |

## Heat and electricity

- **Heater.** The film stays at or below 50 °C, held there by a cut-out that does not depend on the firmware ([stage B6](build/b6-base-electronics.md)). The heater never warms a tetrafluoroborate film.
- **Battery.** Use a single lithium cell with a built-in protection circuit and a charger made for it. Fuse the supply. Do not charge unattended. The voltage is too low to shock, but a shorted cell can start a fire.

## Waste

Ionic liquids are harmful to aquatic life. Collect used films, wipes, pipette tips and rinse solvent in labelled containers and dispose of them through your institution's chemical waste service. Nothing goes down the drain.

Commercial use needs your own legal and regulatory review.
