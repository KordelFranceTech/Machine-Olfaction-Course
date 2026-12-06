---
layout: course
title: "B4 · Cartridge and contacts"
short_title: "B4"
section: build
kicker: "Path B · Build track · Stage B4"
meta: "One lab session · needs stages B1 and B2 and Module 09"
math: true
description: "You make a removable cartridge that seats on spring-loaded pins under a flow lid with one straight channel."
---

**You make** a removable cartridge that seats on spring-loaded pins under a flow lid with one straight channel. **You prove** that twenty insertions change neither the contact resistance nor the insulation, and that the gasket does not leak.

> **Path A · Scentience ODK (recommended)**
>
> The ODK needs no cartridge construction. At [O2](../odk-track.md#o2), record a stationary baseline, handle and reposition the kit as planned for use, and record again. Log airflow and environmental changes so a handling effect is not mistaken for a chemical response. This check does not test the reference build’s contact resistance or seal.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

| Part | Specification that matters |
| --- | --- |
| Carrier | Printed or machined; holds the chip flat; two gold-plated pads underneath, joined to the chip's contact pads |
| Rim | The well from stage B2: 6.9 mm inside diameter, at least 0.3 mm high |
| Spring-loaded pins | Gold-plated; about 1 N; contact resistance and cycle life from the datasheet |
| Flow lid | One straight channel, 8 mm wide, 1 mm high, 20 mm long, with inlet and outlet at opposite ends |
| Gasket | Soft sheet cut to the channel outline, compressed against a fixed stop |
| Shorting cartridge | A carrier with its two pads joined by a soldered link. Measures the contacts alone |
| Blank cartridge | A carrier with a bare chip and no film. Measures the insulation alone |
| Syringe and gauge | 60 mL syringe; pressure gauge reading 0–5 kPa to 10 Pa |
| Potentiostat | From stage B1, with a nanoamp range |

## Steps

1. **Assemble.** Fix the chip in the carrier and join its pads to the carrier's pads, well away from the rim. Wear gloves and hold parts by the edges.
2. **Set the stop.** Adjust the lid so that the gasket is compressed by a fixed amount and each pin sits near the middle of its travel. The clamp, not your hand, sets the force.
3. **Contacts.** Seat the shorting cartridge and read the loop resistance. Remove it. Repeat for twenty insertions.
4. **Insulation.** At each insertion also seat the blank cartridge, apply 1.00 V between adjacent pins, wait 60 s and read the current.
5. **Leak-down.** Cap the outlet. Connect the syringe and gauge to the inlet, push the plunger about 1.2 mL to reach 2 kPa, clamp it, and record the pressure for 90 s. Do this at insertions 1 and 20.
6. **Film check.** Seat the film cartridge from stage B2 and repeat its impedance fit.
7. **Label.** Give the cartridge an identifier and log its cell constant, chip lot, liquid lot and dates.

[![Four panels, one for each check of stage B4: a shorting cartridge isolates the contacts, a blank cartridge isolates the insulation, the film cartridge checks the film, and a capped cell with a syringe and gauge isolates the gasket seal. Each panel gives its pass limit.](../assets/figures/b4-four-checks.svg)](../assets/figures/b4-four-checks.svg)

*Each test piece leaves one fault in the circuit, so a failure names its cause. The limits are those of the acceptance test below.*

## Make replacement repeatable

Write a small interface drawing for the purchased chip and readout module you actually use. The two-terminal cartridge below carries only its electrode connections; a three-electrode development fixture needs its separately identified working, reference and counter connections. Copy actual pin numbers and voltage limits from the selected components' datasheets. A connector's shape does not define its electrical assignment.

| Record | What another group needs |
| --- | --- |
| Mechanical drawing | Datum, insertion direction, lid stop, gasket compression and contact travel |
| Electrical table | Each contact's number, electrode role, mating connection and allowed test conditions |
| Fluidic drawing | Inlet, outlet, cell volume, seal and the flow direction |
| Cartridge record | Identifier, material and chip lots, cell constant, allowed temperature and calibration version |
| Replacement procedure | Stop acquisition, disable excitation and heater, allow cooling, replace, verify identity and rerun the checks |

Practise the procedure with the shorting and blank cartridges before using a film. The base must distinguish a missing cartridge from a zero response. At B6, test both a known identifier and an unrecognised one: the latter stays invalid until its record is supplied and checked. A manual identifier entered by the operator is sufficient for this build; store how it was entered.

After the twentieth insertion, compare the film response with its pre-insertion reference under matched conditions. Contact and seal tests can pass while a film is contaminated or displaced. Keep the physical checks and the response comparison as separate results; restore or replace a failed cartridge before proceeding.

## Acceptance test

| Check | Pass |
| --- | --- |
| Contact resistance | Twenty insertions, every reading within 0.5 Ω of the first |
| Insulation | Above 1 GΩ between adjacent pins at every insertion: below 1 nA at 1 V |
| Gas seal | Gauge pressure falls by less than 5 % between 5 s and 65 s, at insertions 1 and 20 |
| Film | After twenty insertions, film resistance still within 15 % of 9.0 Ω |
| Replacement record | Drawings and contact assignments match the assembled parts; every insertion is tied to a cartridge identifier |
| Response after handling | Reference response stays within the repeatability bound declared from pre-insertion runs, or the cartridge is rejected |

[![Loop resistance and insulation resistance over twenty insertions for new pins, worn pins and a smeared carrier.](../assets/figures/b4-contact-resistance.svg)](../assets/figures/b4-contact-resistance.svg)

*Synthetic data. One set fails on contacts and another on insulation. Neither fault shows in the other measurement.*

## What to expect

**Contacts.** The loop reads about 2 Ω and stays flat. Almost all of it is leads and the pins' internal joints: clean gold on gold contributes about a milliohm ([Module 09](../modules/09-sample-storage-and-modularity.md)). A reading that moves by tenths of an ohm between insertions means a surface film or worn plating.

**Leak-down.** A small leak passes a flow proportional to the pressure across it, $$Q = C\,\Delta p$$. For a trapped volume $$V$$ near atmospheric pressure $$P$$, the gauge pressure then decays as

$$ \Delta p(t) = \Delta p_0\, e^{-t/\tau}, \qquad \tau = \frac{V}{P\,C} $$

Fit $$\tau$$, solve for $$C$$, and multiply by the suction the cell sees in use, about 200 Pa from the filter and tubing ([Module 07](../modules/07-sampling-and-fluidics.md)). The result is the room air drawn in.

| Record | $$\tau$$ | Leak at 200 Pa | Share of 100 mL/min |
| --- | --- | --- | --- |
| Pass limit, 5 % in 60 s | 1,170 s | 0.006 mL/min | 0.006 % |
| Nicked gasket | 12 s | 0.6 mL/min | 0.6 % |

The 60 mL ballast sets the sensitivity. Without it the trapped volume is a few millilitres, and even a harmless leak empties it in a second.

[![Gauge pressure against time for five leak-down runs: four hold within 2 percent, one decays with a 12 second time constant.](../assets/figures/b4-leak-down.svg)](../assets/figures/b4-leak-down.svg)

*Synthetic data. Start the clock at 5 s: pushing the plunger warms the gas, and the first seconds of the decay are cooling.*

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Resistance creeps or jumps between insertions | Plating worn through; dirt on pins or pads | Replace the pins; clean the pads with isopropanol |
| Resistance steady but several ohms | A pin near the end of its travel; a poor joint between chip and carrier | Reset the stop; remake the joint |
| Insulation falls with each insertion | Ionic liquid or skin salts spreading between the pads | Clean carrier and pins; find where the liquid crossed the rim |
| Insulation low only in humid air | Residue, or a carrier material that takes up water | Clean; change the material |
| Pressure will not hold | Gasket nicked or unevenly compressed; a loose fitting | Inspect and reseat; test the fittings alone |
| Pressure wanders | The syringe is warming in your hand | Clamp it |
| Film resistance has changed | The cartridge was tilted, or the lid touched the film | Keep it level; check the 1 mm clearance |

## Without a bench

- [`b4-contact-resistance.csv`](../assets/data/build/b4-contact-resistance.csv): twenty insertions of three contact sets. For each, find the largest change from the first reading and the insulation resistance $$1.00\ \mathrm{V}/i$$. Decide which pass, and at which insertion each failure first appears.
- [`b4-leak-down.csv`](../assets/data/build/b4-leak-down.csv): five records. Compute the loss between 5 s and 65 s, fit $$\tau$$, and for the gasket that fails find what share of the sampled gas would be room air.

> **Variants**
>
> - **Four-wire contacts.** Two pins on each pad remove contact resistance from the reading, at the cost of twice the pins.
> - **Flow balance.** With a flow meter at the inlet and another at the outlet, a leak is the difference between them. It is quicker than a leak-down but blind below the meters' resolution, about 1 mL/min.
{: .variants-box}

> **Safety**
>
> Gloves and eye protection when handling the film cartridge. Isopropanol is flammable: use a few millilitres, away from heat. Pressurise the cell with the syringe only, never from a gas cylinder.
{: .safety-box}
