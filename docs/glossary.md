---
layout: course
title: "Glossary"
kicker: "Study tools · One line per term"
meta: "Each entry links the module or page that develops it"
math: true
description: "Terms as the course uses them. For formal wording see the IUPAC Gold Book and the International Vocabulary of Metrology."
---

Terms as the course uses them. For formal wording see the [IUPAC Gold Book](https://goldbook.iupac.org/) and the [International Vocabulary of Metrology](https://jcgm.bipm.org/vim/en/).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## A to C

- **Acceptance test.** The numbers a build stage must meet before the next one starts. [Build track](build-ladder.md)
- **Activity.** Effective concentration; equal to concentration only in dilute solution. [Module 02](modules/02-thermodynamics-and-redox.md)
- **Aliasing.** A frequency above half the sampling rate appearing as a lower one. [Module 10](modules/10-electronics-and-embedded-systems.md)
- **Allan deviation.** Noise left after averaging for a time $$T$$; shows where drift takes over. [Module 20](modules/20-system-design-and-evidence.md)
- **Amperometry.** Holding a potential and reading the current of the reaction it drives. [Module 06](modules/06-electrochemical-methods.md)
- **Analyte.** The species a measurement is about. [Module 01](modules/01-molecules-and-measurement.md)
- **Baseline.** The signal with no analyte, removed before features are computed. [Module 14](modules/14-signal-processing-and-features.md)
- **Blank.** The whole measurement with no analyte in it; its scatter sets the detection limit. [Module 11](modules/11-calibration-and-uncertainty.md)
- **Bout.** A large, consistent rise in a sensor record as a plume crosses. [Module 16](modules/16-olfaction-and-active-sampling.md)
- **Calibration.** The measured relation between reading and reference value, under stated conditions. [Module 11](modules/11-calibration-and-uncertainty.md)
- **Calibration transfer.** Rescaling a model for a new day or device from a few standards. [Module 15](modules/15-machine-learning-and-domain-shift.md)
- **Cartridge.** The removable carrier that holds chip and film and seats on spring contacts. [Module 09](modules/09-sample-storage-and-modularity.md)
- **Cell constant.** Geometric factor $$K_\mathrm{cell}$$, in m⁻¹, with film resistance $$K_\mathrm{cell}/\kappa$$. [Module 04](modules/04-electrode-interfaces.md)
- **Charging current.** Current that charges the double layer, $$C\,dE/dt$$, with no reaction. [Module 04](modules/04-electrode-interfaces.md)
- **Chronoamperometry.** Stepping the potential and recording current against time. [Module 06](modules/06-electrochemical-methods.md)
- **Condition number.** Largest singular value over smallest; how strongly an array amplifies noise. [Module 13](modules/13-arrays-and-selectivity.md)
- **Constant-phase element.** Impedance $$1/(Q(j\omega)^\alpha)$$: a capacitor when $$\alpha = 1$$, a non-uniform interface when less. [Module 06](modules/06-electrochemical-methods.md)
- **Counter electrode.** The electrode that carries the balancing current. [Module 10](modules/10-electronics-and-embedded-systems.md)
- **Critical value.** The net reading above which you report "detected". [Module 11](modules/11-calibration-and-uncertainty.md)
- **Cyclic voltammetry.** Sweeping the potential there and back while recording current. [Module 06](modules/06-electrochemical-methods.md)

[![A calibration line of net reading against reference value with five terms marked: blank readings scattered about zero, the calibration line, its slope as the sensitivity, the critical value as a dashed horizontal line and the detection limit as a dashed vertical line.](assets/figures/glossary-calibration.svg)](assets/figures/glossary-calibration.svg)

*Synthetic data. Blank, calibration, critical value, detection limit and sensitivity on one plot. The blanks scatter by 0.20 nA and the slope is 0.10 nA/ppb, so the critical value is 0.33 nA and the detection limit 6.6 ppb.*

## D to H

- **Dead volume.** A pocket beside the flow that exchanges by diffusion alone and causes slow tails. [Module 07](modules/07-sampling-and-fluidics.md)
- **Detection limit.** The true level detected with stated probability, here 95 %, computed from blank scatter. [Module 11](modules/11-calibration-and-uncertainty.md)
- **Dew point.** The temperature at which the water already in a gas would saturate it. [Module 08](modules/08-humidity-filtration-and-conditioning.md)
- **Diffusion.** Net drift of randomly moving molecules towards lower concentration. [Module 03](modules/03-transport-and-partitioning.md)
- **Domain shift.** A difference between the data a model learned from and the data it meets. [Module 15](modules/15-machine-learning-and-domain-shift.md)
- **Double layer.** The layer of charge where an electrode meets an electrolyte. [Module 04](modules/04-electrode-interfaces.md)
- **Drift.** Slow change of baseline or sensitivity with time. [Module 15](modules/15-machine-learning-and-domain-shift.md)
- **Electrochemical window.** The potential range in which the liquid itself is inert; water narrows it. [Module 05](modules/05-ionic-liquids-and-materials.md)
- **Evidence ladder.** Five rungs from simulation to independent replication; the rung limits the claim. [Module 20](modules/20-system-design-and-evidence.md)
- **Faradaic current.** Current from electron transfer in a reaction, as distinct from charging. [Module 04](modules/04-electrode-interfaces.md)
- **Gas distribution map.** A map of mean concentration, and of its variance, built from point readings. [Module 17](modules/17-navigation-by-scent.md)
- **Half-wave potential.** The potential at which the current is half its plateau. [Module 02](modules/02-thermodynamics-and-redox.md)
- **Henry's law.** Dissolved concentration proportional to partial pressure; state the convention. [Module 03](modules/03-transport-and-partitioning.md)

[![Left: a signal on a slowly drifting baseline rises while the analyte is present and reaches 90 percent of its final value after 23 seconds, the response time. Right: the same step on bypass and through a dryer, where it reaches 80 percent of the bypass response, a recovery of 0.80.](assets/figures/glossary-step-response.svg)](assets/figures/glossary-step-response.svg)

*Synthetic data. Analyte, baseline, drift, response time and recovery on one step. Recovery compares two paths; it is not the return to baseline.*

## I to O

- **Identifiability.** Whether the data could have fixed a fitted parameter at all. [Module 06](modules/06-electrochemical-methods.md)
- **Impedance.** Complex ratio of a small alternating voltage to its current, against frequency. [Module 06](modules/06-electrochemical-methods.md)
- **Infotaxis.** Search that moves to reduce the expected entropy of a belief about the source. [Module 17](modules/17-navigation-by-scent.md)
- **Interdigitated electrode.** Two interleaved metal combs on a chip, bridged by the film. [Module 04](modules/04-electrode-interfaces.md)
- **Interferent.** Anything other than the analyte that changes the reading. [Module 13](modules/13-arrays-and-selectivity.md)
- **Intermittency.** The fraction of time a point in a plume reads above threshold. [Module 16](modules/16-olfaction-and-active-sampling.md)
- **Ionic liquid.** A salt that melts below 100 °C; a room-temperature one is liquid in use. [Module 05](modules/05-ionic-liquids-and-materials.md)
- **Likelihood.** The probability of the reading obtained, as a function of the hypothesis. [Module 19](modules/19-multimodal-fusion.md)
- **Measurand.** The quantity you intend to measure: species, unit, place, time, conditions. [Module 01](modules/01-molecules-and-measurement.md)
- **ODK.** The Scentience Olfactory Development Kit (ODK-1), a ready-made research instrument with several chemical sensors. [ODK route](odk.md)
- **Ohmic drop.** Voltage lost across the film's resistance, $$iR$$. [Module 02](modules/02-thermodynamics-and-redox.md)
- **Overpotential.** Departure of the electrode potential from its equilibrium value. [Module 02](modules/02-thermodynamics-and-redox.md)

## P to R

- **Partition coefficient.** Equilibrium ratio $$K$$ of concentration in the film to concentration in the gas. [Module 03](modules/03-transport-and-partitioning.md)
- **Perceptual descriptor.** A word, such as "fruity", against which a panel scores a smell. [Module 18](modules/18-human-machine-alignment.md)
- **Plateau.** The diffusion-limited current: every arriving molecule reacts. [Module 02](modules/02-thermodynamics-and-redox.md)
- **Plume.** Vapour downwind of a source: filaments at any instant, a cone only on average. [Module 16](modules/16-olfaction-and-active-sampling.md)
- **Posterior.** Belief after a reading: prior times likelihood, normalised. [Module 19](modules/19-multimodal-fusion.md)
- **Potentiostat.** The instrument that holds an electrode at a set potential and measures its current. [Module 10](modules/10-electronics-and-embedded-systems.md)
- **Quasi-reference.** A bare metal pad, silver here, used as reference; its potential moves with the liquid. [Module 04](modules/04-electrode-interfaces.md)
- **Recovery.** Response through a path element divided by response on bypass. [Module 08](modules/08-humidity-filtration-and-conditioning.md)
- **Reference build.** The course's instrument: an ionic-liquid film on a gold interdigitated electrode. [What you will build](the-device.md)
- **Reference electrode.** An electrode of stable potential, carrying almost no current, that others are set against. [Module 02](modules/02-thermodynamics-and-redox.md)
- **Relative humidity.** Water's partial pressure over its saturation pressure at the same temperature. [Module 08](modules/08-humidity-filtration-and-conditioning.md)
- **Representational similarity.** Rank correlation between two systems' pairwise distances over the same stimuli. [Module 18](modules/18-human-machine-alignment.md)
- **Response matrix.** Entry $$S_{ij}$$ is the response of element $$i$$ per unit of vapour $$j$$. [Module 13](modules/13-arrays-and-selectivity.md)
- **Response time.** Time to reach 90 % of the final value after a step, $$t_{90}$$. [Module 03](modules/03-transport-and-partitioning.md)
- **Reynolds number.** Inertia over viscous drag; tube flow is laminar below about 2,000. [Module 07](modules/07-sampling-and-fluidics.md)

[![Left: seen from above, vapour leaves a source as thin wandering filaments inside a dashed cone, with a sensor marked. Right: the record at the sensor is a run of brief whiffs above a dashed threshold; it is above threshold 35 percent of the time.](assets/figures/glossary-plume.svg)](assets/figures/glossary-plume.svg)

*Synthetic data. Plume, whiff and intermittency on one picture: nine whiffs in 20 s and an intermittency of 0.35.*

## S to Z

- **Selectivity.** The ability to report one vapour in the presence of others. [Module 13](modules/13-arrays-and-selectivity.md)
- **Semantic prior.** A prior on source location from the objects a camera recognises. [Module 19](modules/19-multimodal-fusion.md)
- **Sensitivity.** In calibration, the slope; in classification, the fraction of true cases found. [Module 11](modules/11-calibration-and-uncertainty.md)
- **Sensor fusion.** Combining readings of different kinds into one estimate. [Module 19](modules/19-multimodal-fusion.md)
- **Simulated breath.** Test gas at 4–6 % CO₂, 42–91 % relative humidity and 31–35 °C. Never a person. [Module 08](modules/08-humidity-filtration-and-conditioning.md)
- **Smear.** The distance a robot travels during the sensor's response time, $$d = v\tau$$. [Module 17](modules/17-navigation-by-scent.md)
- **Specificity.** The fraction of unaffected cases correctly called negative. [Module 12](modules/12-breath-sensing-and-clinical-evidence.md)
- **Standard uncertainty.** Uncertainty expressed as a standard deviation. [Module 11](modules/11-calibration-and-uncertainty.md)
- **Surge–cast.** Search rule: drive upwind after a hit, sweep crosswind after losing the plume. [Module 17](modules/17-navigation-by-scent.md)
- **Synthetic data.** Data made by a model plus noise and labelled so; never a measurement. [Build track](build-ladder.md#data-only-route)
- **Transimpedance amplifier.** A circuit that turns current into voltage through a feedback resistor. [Module 10](modules/10-electronics-and-embedded-systems.md)
- **Uncertainty budget.** A table of every error source and its contribution, combined in quadrature. [Module 11](modules/11-calibration-and-uncertainty.md)
- **Volatile organic compound.** A carbon-based vapour; excludes oxygen, carbon dioxide and water. [Module 01](modules/01-molecules-and-measurement.md)
- **Whiff.** One encounter with a plume filament: a brief excursion above threshold. [Module 16](modules/16-olfaction-and-active-sampling.md)
- **Working electrode.** The electrode at which the reaction of interest happens. [Module 04](modules/04-electrode-interfaces.md)
