---
layout: course
title: "B5 · Sampling path"
short_title: "B5"
section: build
kicker: "Path B · Build track · Stage B5"
meta: "Two lab sessions · needs stage B4 and Modules 07 and 08"
math: true
description: "You make the gas path: inlet, particle filter, dryer with bypass, flow cell, flow meter and pump."
---

**You make** the gas path: inlet, particle filter, dryer with bypass, flow cell, flow meter and pump. **You prove**, with a number for each of four benign vapours, what the filter and the dryer keep, and that nothing condenses on the way.

> **Path A · Scentience ODK (recommended)**
>
> At [O3](../odk-track.md#o3), compare the ODK’s observed response with and without an external path component, using a supervised controlled sample change and unchanged settings. Preserve the temperature and humidity readings. State whether the test measures timing, repeatability or independently referenced analyte recovery; a change in channel amplitude alone does not establish a recovery fraction.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

| Part | Specification that matters |
| --- | --- |
| Tubing | PTFE, 2 mm bore, about 0.2 m in all; no soft tubing in the sample path |
| Particle filter | PTFE membrane, about 1 µm, 25 mm disc in a low-volume holder |
| Dryer | Tube holding about 8 g of silica gel, gas volume about 5 mL |
| Two three-way valves | Switch between dryer and bypass without opening the path |
| Flow cell and cartridge | From stage B4 |
| Flow meter and diaphragm pump | Last in line; 100 mL/min, read to 1 mL/min |
| Two humidity and temperature sensors | One before the dryer, one after |
| Test gases | Dry air; a CO₂ blend; headspace of ethanol, acetone and isopropanol |
| Gas-sampling bags | 3 L, fluoropolymer; one for each vapour and one blank |
| Simulated-breath source | Bubbler in a water bath and a warmed line ([Module 08](../modules/08-humidity-filtration-and-conditioning.md)) |

## Steps

1. **Assemble and leak-check.** Order: inlet, filter, dryer with bypass, cell, flow meter, pump. Repeat the leak-down from stage B4 on the whole path.
2. **Set the flow.** Adjust to 100 mL/min on bypass. Switch to the dryer and record the flow again.
3. **Make the test atmospheres.** Fill a bag with 3 L of dry air. With a gas-tight syringe add 5 mL of headspace from a closed vial of the liquid (1 mL for acetone), giving of order 100 ppm. Leave it ten minutes to mix. Make one bag for each vapour and one of dry air alone. Use them the same day ([Module 09](../modules/09-sample-storage-and-modularity.md)).
4. **Run the steps.** For each vapour and each of three paths, feed 20 s of dry air, 120 s of the vapour and 180 s of dry air. The paths are: bag direct to the cell; through the filter with the dryer bypassed; through filter and dryer. Read the film with whichever method from stages B2 and B3 responds to that vapour.
5. **Compute recovery.** The plateau is the mean response over the last 20 s of the exposure, less the baseline. Filter recovery is the filter plateau over the direct one. Dryer recovery is the dryer plateau over the bypass one. Record $$t_{90}$$ and what remains 180 s after the exposure.
6. **Log the dryer.** Feed simulated breath at 34 °C and 90 % relative humidity through the dryer, with the inlet and filter warmed to 37 °C. Log both humidity sensors once a minute until the dew point after the dryer passes 12 °C. Weigh the dryer before and after.
7. **Check for condensation.** Switch to bypass with the inlet, filter and cell at 37 °C and repeat the ethanol step in simulated breath. Watch the humidity at the filter.

Step 4 uses dry air on purpose. The humidity at the film is then the same on every path, so a difference between paths is the element and not the water.

[![Three test paths drawn as straight rows of blocks ending at the flow cell, flow meter and pump: bag direct to the cell; bag, filter and bypass; bag, filter and dryer. Filter recovery is the filter plateau over the direct one, and dryer recovery is the dryer plateau over the bypass one.](../assets/figures/b5-three-routes.svg)](../assets/figures/b5-three-routes.svg)

*Each ratio compares two paths that differ by one element. The limits are the starting points of the acceptance test below.*

## Stored-sample check

This extension validates a detachable sample as part of the path. Use the purchased gas-sampling bags already in the parts list, with a documented inlet, outlet and compatible closures. Add commercial low-pressure check valves only if their cracking pressure and flow range suit the bag and pump. Follow the bag's rated filling method; never connect an unregulated compressed-gas supply or force a rigid volume into a full bag.

1. **Document the sampler.** Give each bag an identifier; draw the inlet, outlet, valve directions and closures. Record bag material, useful fill volume and manufacturer pressure limits. Check forward flow and reverse sealing by the supplier's procedure using clean test gas. A loose bag must not be subjected to the rigid flow cell's 2 kPa leak-down unless its rating explicitly allows it.
2. **Fill and seal.** Fill from the prepared test atmosphere with the outlet closed. Close the inlet, isolate both ports and record fill time, volume, temperature and humidity. Prepare a matched blank with the same bag type and history. Start with a short holding time and declare the maximum time you intend to use before measuring the result.
3. **Reconnect and deliver.** Keep the inlet closed. Connect the outlet to the same conditioned measurement path used for the fresh sample, with the pump downstream. Open the outlet and record actual flow, delivery start, cartridge identity and measurement time. Let the bag collapse as gas is withdrawn; squeezing it by hand would create a different flow history.
4. **Bracket the measurement.** Run a fresh reference, stored sample, matched blank and another fresh reference. Keep flow, humidity and temperature matched at the sensor. Use a fresh bag for each holding time where repeated withdrawals would change fill fraction appreciably.
5. **Test reuse separately.** After the specified cleaning procedure, fill the used sampler with clean test gas and compare it with a new blank. Retain a sampler only if its carry-over meets the declared blank criterion; do not conceal carry-over by adjusting the baseline after seeing the sample.

Compare baseline-corrected signals first. Call their ratio a concentration recovery only within an independently established calibration and under matched conditions. If the fresh references disagree beyond their repeatability, the storage result is unresolved until instrument drift is addressed. Bag materials, water and fill fraction can all affect sample stability ([Mochalski et al. 2013](https://doi.org/10.1039/C2AN36193K)); no single holding time applies to every gas.

[![Two bar charts of synthetic data, each with a fresh reference, the stored sample, a matched blank and a second fresh reference. Left: the two references agree within the declared repeatability, so stored over fresh can be read. Right: the second reference has fallen outside it, so the result is unresolved.](../assets/figures/b5-bracketed-storage.svg)](../assets/figures/b5-bracketed-storage.svg)

*Synthetic data. The stored sample reads much the same in both cases. Only the second fresh reference shows whether the difference came from the bag or from the instrument.*

**Sampler checkpoint:** the closures and flow-direction checks pass within component ratings; the sample history is complete; the matched blank and reused-bag blank meet a limit set before the test; and the fresh references agree within their declared repeatability. Report recovery with uncertainty over the intended holding time. If storage preservation fails the application's stated requirement, shorten the hold or change the sampler and repeat. [Module 09](../modules/09-sample-storage-and-modularity.md#from-capture-to-replay) shows the workflow.

## Breath-inlet extension

This optional extension puts the side-stream inlet of [Module 07](../modules/07-sampling-and-fluidics.md#a-breath-inlet-is-a-sampling-system) in front of the path and tests it with a machine, never a person.

| Added part | Specification that matters |
| --- | --- |
| Mouthpiece tube with one-way valve | Purchased single-use spirometry part, 20–25 mm bore |
| In-line filter | Purchased bacterial–viral filter for spirometry, with a stated resistance |
| Tee with side-stream port | Port on the tube axis; 2 mm PTFE line to the stage B5 path, as short as it can be |
| Differential pressure sensor | 0–2.5 kPa, across the in-line filter |
| Breath simulator | The simulated-breath source feeding a 3 L calibration syringe or a second pump, able to deliver 20–100 mL/s for 6 s |

1. **Characterise the resistance.** Drive 20, 50 and 100 mL/s through the tube and record the pressure across the filter. Fit pressure against flow; this is the curve the firmware will use to turn pressure into flow.
2. **Show the side stream is independent.** With the pump at 100 mL/min, record the cell flow while the main flow steps through 0, 20, 50 and 100 mL/s.
3. **Time the chain.** Switch the simulator from dry air to the CO₂ blend at the mouthpiece and record the delay to the film. Compare with line volume over flow.
4. **Test the validity rule.** Write the rule first: for example, pressure within 10 % of the 50 mL/s value for at least 6 s. Deliver five valid exhalations, two short ones and two weak ones. The log must flag every short or weak one and no valid one.
5. **Check for water.** Run simulated breath at 34 °C through ten exhalations a minute for ten minutes. Inspect the tee and the side-stream line, and read the humidity at the stage B5 filter.
6. **Read the label.** Scan the inlet's code into the record before each run. A reused code must raise a flag.

[![Three synthetic exhalation flow records against the accepted band, and the exhaled volume of each.](../assets/figures/m12-breath-validity.svg)](../assets/figures/m12-breath-validity.svg)

*Synthetic data. What step 4 should look like: one valid exhalation, one too short, one too weak.*

**Inlet checkpoint:** cell flow stays within 5 % of 100 mL/min at every main flow; the delay is within 0.5 s of prediction; every invalid exhalation is flagged and no valid one is; and no liquid is visible downstream of the trap. The inlet is still never connected to a person.

## Acceptance test

| Check | Pass |
| --- | --- |
| Leak and flow | The whole path passes the B4 leak-down; flow within 5 % of 100 mL/min on both paths |
| Filter recovery | Measured for all four vapours; each at least 0.95 |
| Dryer recovery | Measured for all four vapours after 120 s, against the bypass, and reported with $$t_{90}$$ |
| Path for each vapour | A vapour with dryer recovery below 0.90, $$t_{90}$$ above 10 s, or more than 5 % left after 180 s is measured on bypass |
| Dryer life | Water taken up when the dew point after the dryer passes 12 °C, recorded |
| No condensation | Relative humidity at the filter below 85 % throughout the simulated-breath run |

The thresholds are starting points. The requirement that does not move is that each recovery is a measured number.

[![Four panels of synthetic step responses, one for each vapour, on three paths: direct, filter with the dryer bypassed, and filter with dryer.](../assets/figures/b5-step-responses.svg)](../assets/figures/b5-step-responses.svg)

*Synthetic data. The retention factors are invented; a fresh bed of silica gel may hold alcohols far longer. Only carbon dioxide would stay on the dryer path here: acetone recovers fully but takes 37 s to do it.*

## What to expect

**Timing.** [Module 07](../modules/07-sampling-and-fluidics.md) predicts 0.5 s of delay on the direct path and about 2.5 s for the film: 90 % in roughly 3.5 s. The filter housing adds 0.3 s. The dryer adds $$3\ \mathrm{s} \times (1 + k')$$, where $$k'$$ is the vapour's retention factor on the gel.

**Delay or loss.** A vapour that is only delayed comes out later, so the area under the whole record matches the bypass. A vapour that is lost never comes out. Compare areas as well as plateaus.

**Dryer life.** Simulated breath at 100 mL/min carries 3.37 mg of water a minute. If the gel takes up 0.2 g per gram, 8 g lasts about 8 h.

**Condensation.** The sample's dew point is 32.1 °C. If the inlet is at 22 °C, the sensor at the filter reads 100 % at 22 °C, which is 2.64 kPa of water against the 4.78 kPa supplied: 45 % of the water has stayed in the line as liquid. That liquid holds 4,700 times the gas-phase concentration of ethanol, so the step is slow to rise and slow to clear, with a time constant $$\tau = K V_\mathrm{liquid}/Q$$.

[![Left: dew point before and after the dryer over ten hours on simulated breath, with breakthrough after 7.5 hours. Right: an ethanol step with a warm inlet and with a cold inlet, the latter half the height with a long tail.](../assets/figures/b5-humidity-and-condensation.svg)](../assets/figures/b5-humidity-and-condensation.svg)

*Synthetic data. Do not run the cold case on a film you mean to keep; the dataset shows it for you.*

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Filter recovery low for one vapour | The membrane or its holder sorbs it; the filter is wet | Change the membrane; keep it warm and dry |
| Every recovery low by the same factor | A leak drawing room air; flow differs between paths | Leak-down; log the flow on each path |
| Recovery above 1 | Carry-over from the exposure before | Purge longer; run the blank bag between vapours |
| Dryer recovery changes between sessions | The bed is partly spent, and water competes with the vapour | Fresh gel each session; log its mass |
| Humidity at the filter reads 100 % | Condensation upstream | Warm inlet, filter and cell above the dew point, or dilute with dry air |
| Slow tail on every vapour, carbon dioxide included | Dead volume in a valve, fitting or holder | Shorten the path; replace the part |
| A bag reads lower as the session goes on | Loss in storage | Make it fresh; keep the blank bag beside it |

## Without a bench

- [`b5-step-responses.csv`](../assets/data/build/b5-step-responses.csv): four vapours on three paths. For each, find filter and dryer recovery, $$t_{90}$$, the fraction left at 280–300 s and the ratio of areas. Assign each vapour to a path.
- [`b5-humidity.csv`](../assets/data/build/b5-humidity.csv): ten hours on simulated breath. Convert both sensors to water partial pressure and dew point. Find when the dew point after the dryer passes 12 °C, and the mass of water the 8 g bed had taken up by then. Explain why the reading after the dryer levels at 100 %.
- [`b5-condensation.csv`](../assets/data/build/b5-condensation.csv): the ethanol step with a warm and a cold inlet. Find the water lost before the filter, the ethanol recovery, and the time constant of the tail. From $$K = 4700$$, estimate the volume of liquid in the line.

> **Variants**
>
> - **Membrane dryer.** No bed to replace, but water-soluble vapours are lost through the membrane ([Lee et al. 2023](https://doi.org/10.3390/chemosensors11030188)).
> - **Dilution.** One part sample to two of dry air brings simulated breath below a room-temperature dew point with no dryer, at a third of the signal.
> - **PFA tubing.** Shorter delays than other polymers in one comparison ([Deming et al. 2019](https://doi.org/10.5194/amt-12-3453-2019)).
{: .variants-box}

> **Safety**
>
> Ethanol, acetone and isopropanol are flammable. Keep a few millilitres in closed vials, away from heat and flames, and work in a ventilated room. Vent the CO₂ blend and the pump outlet away from the bench. Discard silica gel that has taken up solvent vapour; do not bake it. The inlet is never connected to a person.
{: .safety-box}
