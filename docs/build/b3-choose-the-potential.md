---
layout: course
title: "B3 · Choose the potential"
short_title: "B3"
section: build
kicker: "Path B · Build track · Stage B3"
meta: "One lab session · needs stage B2 and Module 06"
math: true
description: "You make three blank voltammograms and one oxygen calibration. You prove that the operating potential sits on a diffusion-limited plateau, inside the liquid's stable window, with the…"
---

**You make** three blank voltammograms and one oxygen calibration. **You prove** that the operating potential sits on a diffusion-limited plateau, inside the liquid's stable window, with the contribution of water measured.

> **Path A · Scentience ODK (recommended)**
>
> The ODK route uses the supplied instrument without setting an electrode potential. Study `b3-voltammetry.csv` as a generic electrochemistry example, then collect the environmental baseline at [O2](../odk-track.md#o2). Keep baseline and repeat-session records; do not interpret the build’s operating potential or oxygen calibration as an ODK setting.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Why the potential cannot be looked up

The right potential depends on the liquid, its water content, the electrode metal and, above all, the reference. Three facts shape this stage.

- **An interdigitated chip has two terminals.** The voltage you apply is shared between two interfaces, and neither sits at a known potential. So find potentials first on a three-electrode chip under the same film, then transfer them.
- **A silver quasi-reference drifts** with the composition of the liquid. Re-find the wave each session, or add ferrocene as an internal standard and report potentials against it.
- **Oxygen is always there.** In dry imidazolium liquids oxygen is reduced by one electron to superoxide ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)). At 21 % it gives microamps; a trace target gives far less. Any reducing potential you choose must account for it.

Oxygen is also the safest electroactive test gas, so this stage calibrates on it. Ethanol, acetone and isopropanol are not reduced inside the window on gold; the build detects those by impedance.

## Parts

| Part | Specification that matters |
| --- | --- |
| Three-electrode gold chip | For example a 4 mm working disc with a silver quasi-reference |
| Film | Same liquid and thickness as B2: 27 µm |
| Gas cell | Small, sealed, with inlet and outlet at opposite ends |
| Gases | Dry nitrogen, dry air, and air humidified through a bubbler |
| Two flow meters | To blend air into nitrogen: 0, 5, 10, 15 and 21 % oxygen |
| Potentiostat | From stage B1 |

## Steps

1. **Nitrogen blank.** Purge for 15 minutes. Sweep from +0.2 V to −1.8 V and back at 0.1 V/s. Keep the third cycle.
2. **Dry-air blank.** Repeat in dry air. The oxygen wave appears.
3. **Humid-air blank.** Repeat in humid air. Note how the wave and the negative limit move.
4. **Choose the operating potential** $$E_\mathrm{op}$$ by two rules: at least 150 mV beyond the half-wave potential in both dry and humid air, and at least 150 mV short of the point where the humid trace has fallen 1 µA below its plateau.
5. **Step the oxygen.** Hold $$E_\mathrm{op}$$. Step through 0, 5, 10, 15, 21 and 0 % oxygen in dry nitrogen, 60 s each.
6. **Calibrate.** Plot plateau current against oxygen fraction. Estimate the detection limit as 3.3 times the standard deviation of the blank divided by the slope.
7. **Transfer to the two-terminal chip.** With a fine silver wire touching the film as a temporary reference, find the applied voltage that puts the working comb at $$E_\mathrm{op}$$. That voltage is valid for this liquid, film and chip only.

[![Synthetic voltammograms in dry nitrogen, dry air and humid air, with the chosen operating potential marked on the oxygen plateau.](../assets/figures/b3-voltammograms.svg)](../assets/figures/b3-voltammograms.svg)

*Synthetic data. The potentials are placeholders: your quasi-reference will put the wave somewhere else.*

## What to expect

In a 20 s sweep, oxygen could diffuse $$\sqrt{Dt} = \sqrt{7.3\times10^{-10}\times20} \approx 120$$ µm, far more than the 27 µm film. The film is therefore resupplied from the gas throughout the sweep and the wave is a plateau, not a peak, with height

$$ i_\mathrm{ss} = \frac{n F A D\, c_\mathrm{film}}{L} $$

The oxygen-saturated solubility in [EMIM][NTf₂] is quoted as 3.9 mol/m³ ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834), as tabulated by [Tanner et al. 2014](https://doi.org/10.1016/j.jelechem.2014.05.022)). Taking that as the value under one atmosphere of pure oxygen and scaling by Henry's law, air gives $$c_\mathrm{film} = 0.21 \times 3.9 = 0.82$$ mol/m³. With $$n = 1$$, $$A = 12.6$$ mm² and $$L = 27$$ µm:

$$ i_\mathrm{ss} = \frac{96485 \times 1.26\times10^{-5} \times 7.3\times10^{-10} \times 0.82}{27\times10^{-6}} \approx 27\ \mu\mathrm{A} $$

or about 1.3 µA per percent oxygen. The solubility is the least certain input, which is why stage B0 asks only for agreement within a factor of two.

In humid air the wave grows and its return peak disappears, because water consumes superoxide and more electrons flow per oxygen molecule. That difference is the humidity error of an uncompensated sensor, and you have just measured it.

[![Synthetic current steps for 0 to 21 percent oxygen at the operating potential, and the resulting straight-line calibration.](../assets/figures/b3-oxygen-steps.svg)](../assets/figures/b3-oxygen-steps.svg)

*Synthetic data. The calibration slope matches the prediction because the same model generated both; on a bench, agreement within a factor of two is a pass.*

## Acceptance test

| Check | Pass |
| --- | --- |
| Nitrogen blank | Magnitude of current below 1 µA from +0.2 V to −1.6 V |
| Oxygen wave in dry air | Plateau within a factor of two of the 27 µA prediction |
| Operating potential | Meets both 150 mV rules |
| Calibration | Linear, with $$R^2 > 0.99$$ over 0–21 % |
| Humidity error | Current at $$E_\mathrm{op}$$ in humid air recorded beside the dry value |

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| A wave in the nitrogen blank | Leak, or purge too short | Check fittings; purge longer |
| A peak instead of a plateau | Film thicker than intended, or sweep too fast | Check the dose; sweep slower |
| The wave moves from day to day | Quasi-reference drift | Use ferrocene, or re-find the wave each session |
| The negative limit has moved in | Water in the film | Dry the film, or accept a smaller window |
| No return peak in "dry" air | The film is not dry | Dry the gas line and the film |

## Without a bench

- [`b3-voltammetry.csv`](../assets/data/build/b3-voltammetry.csv): the three blanks. Find both half-wave potentials and apply the two rules.
- [`b3-oxygen-steps.csv`](../assets/data/build/b3-oxygen-steps.csv): the oxygen steps. Fit the calibration, then compute the detection limit after removing drift from the blank.

> **Variants**
>
> - **Carbon dioxide.** Superoxide reacts with carbon dioxide, which changes the oxygen wave; the size of that change can itself be used to sense CO₂ ([Buzzeo et al. 2004](https://doi.org/10.1021/jp031121z)).
> - **Stepped potential.** Holding two or three potentials in turn gives several readings from one film.
> - **Other electrode metals.** Platinum is a more active catalyst than gold for many reactions, so it changes which vapours respond.
{: .variants-box}

> **Safety**
>
> Use compressed nitrogen only in a ventilated room and vent the cell outlet away from your bench. Gloves and eye protection when handling the film.
{: .safety-box}
