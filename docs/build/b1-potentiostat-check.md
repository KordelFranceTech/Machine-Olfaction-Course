---
layout: course
title: "B1 · Potentiostat on a dummy cell"
short_title: "B1"
section: build
kicker: "Path B · Build track · Stage B1"
meta: "One lab session · needs stage B0 and Modules 06 and 10"
math: true
description: "You make a potentiostat you can trust, with its current ranges checked and its noise floor on record."
---

**You make** a potentiostat you can trust, with its current ranges checked and its noise floor on record. **You prove** that it recovers a known resistor and capacitor within 2 %, by a potential step and by impedance, before any chemistry is involved.

> **Path A · Scentience ODK (recommended)**
>
> Use this stage’s synthetic resistor and capacitor data to understand a generic readout. For the ODK, record baseline scatter and drift at [O2](../odk-track.md#o2), with units and averaging time stated. That measures the complete reported channel in your environment; it does not expose or isolate the kit’s internal electronics noise.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Why a dummy cell

A potentiostat holds an electrode at a given potential and measures the current ([Module 02](../modules/02-thermodynamics-and-redox.md)). If we connect it to a film whose properties we have yet to measure, how will we recognise an error in the instrument? We substitute a **dummy cell**, a network of known components, to isolate errors in the instrument, its settings, or its leads.

The two measurements tested here are the two the build uses. **Chronoamperometry** records current against time after a step in potential. **Impedance** applies a small alternating voltage and records the ratio of voltage to current at each frequency.

## Parts

| Part | Specification that matters |
| --- | --- |
| Potentiostat | Current ranges from nanoamps to 100 µA; impedance to at least 100 kHz. A commercial module, or an open design: [DStat](https://doi.org/10.1371/journal.pone.0140349), [CheapStat](https://doi.org/10.1371/journal.pone.0023783), [KickStat](https://doi.org/10.3390/s20082407), [ABE-Stat](https://doi.org/10.1149/2.0061909jes) |
| Resistors | 10.0 kΩ and 100 kΩ for the dummy cell; 1 kΩ and 1 MΩ for the range check. 0.1 % tolerance |
| Capacitor | 1.00 µF film type, 1 % tolerance. Not a high-capacitance ceramic: its value falls with applied voltage |
| Meter | A multimeter, or better an LCR meter, to confirm the three values |
| Shielded box | Any closed metal box wired to the instrument's ground |
| Shorting chip | A blank with the electrode's footprint and its pads bridged |
| Leads | The cable and connector you will use for the electrode |

## Steps

1. **Build the dummy cell.** Wire the 10 kΩ resistor $$R_s$$ in series with the 100 kΩ resistor $$R_p$$ and the capacitor $$C$$ in parallel. Clip the working lead to the free end of $$R_s$$, and the counter and reference leads together to the other end.
2. **Check each current range.** Connect one resistor that gives half of full scale at 50 mV: 1 MΩ on the 100 nA range, 100 kΩ on 1 µA, 10 kΩ on 10 µA, 1 kΩ on 100 µA. Read the current at −50, 0 and +50 mV. The slope gives the gain and the reading at 0 mV gives the offset.
3. **Step.** With the dummy cell on the 10 µA range, hold 0 V, step to 50 mV, and record 100 ms at 10 kHz.
4. **Fit the step.** Fit $$i(t) = i_\infty + a\,e^{-t/\tau}$$ from 0.5 ms onward and convert the three numbers to $$R_s$$, $$R_p$$ and $$C$$.
5. **Sweep.** Record impedance from 100 kHz to 0.1 Hz at 10 mV amplitude and 0 V bias. Fit the model below.
6. **Record the noise.** At 0 V on the 100 µA range, record 2 s at 500 Hz three times: cable open at the cell end; dummy cell in the closed box; dummy cell with the box open. Repeat on the most sensitive range you expect to use.
7. **Measure the contacts.** Fit the shorting chip in the connector and read the resistance at 1 kHz. Reseat it five times.
8. **Log it.** Gains, offsets, noise with its range and sampling rate, and contact resistance go in the build log.

[![Left: circuit of the dummy cell, a 10 kilohm resistor in series with a 100 kilohm resistor and a 1 microfarad capacitor in parallel. Right: synthetic step responses for a good record, a record on too sensitive a range and a record with a loose lead.](../assets/figures/b1-dummy-cell-step.svg)](../assets/figures/b1-dummy-cell-step.svg)

*Synthetic data. Fit the curve; do not read the peak. The first samples are blurred by the amplifier's own rise time.*

## What to expect

**Step.** A step $$\Delta E$$ charges the capacitor through the two resistors:

$$ i(t) = \frac{\Delta E}{R_s + R_p}\left[1 + \frac{R_p}{R_s}\,e^{-t/\tau}\right], \qquad \tau = C\,\frac{R_sR_p}{R_s + R_p} $$

The current starts at $$\Delta E/R_s = 5.0$$ µA, decays with $$\tau = 9.09$$ ms and settles at $$\Delta E/(R_s + R_p) = 0.455$$ µA. Start, end and time constant give the three components.

**Impedance.** With $$\omega = 2\pi f$$:

$$ Z(\omega) = R_s + \frac{R_p}{1 + j\omega R_pC} $$

The magnitude is 110 kΩ at low frequency and 10 kΩ at high frequency, and turns over at $$1/(2\pi R_pC) = 1.6$$ Hz.

[![Left: synthetic impedance magnitude of the dummy cell with fitted curves for a good record and a loose lead. Right: synthetic noise spectra with the cable open, with the dummy cell shielded and with it on the open bench, where mains peaks appear.](../assets/figures/b1-impedance-and-noise.svg)](../assets/figures/b1-impedance-and-noise.svg)

*Synthetic data. The noise values are illustrative; your instrument's own number is the one to record.*

**Noise.** The resistors' thermal noise is $$\sqrt{4k_BT\,\Delta f/R}$$: 6 pA for 110 kΩ over 250 Hz. An instrument floor of nanoamps is hundreds of times that, so what you record belongs to the electronics and the leads. Noise depends on bandwidth; in the synthetic record, 4.9 nA at 500 Hz falls about tenfold when averaged to the 5 Hz rate of stage B3.

This number bounds every detection limit that follows. With the 1.28 µA per percent of oxygen predicted at B0, a floor of 4.9 nA corresponds to $$3.3 \times 4.9\ \mathrm{nA}/1.28\ \mathrm{µA} = 0.013$$ % oxygen. The blank at stage B3 will be noisier than that. The difference is the cell and the gas flow, not the electronics.

## Acceptance test

| Check | Pass |
| --- | --- |
| Step response | $$R_s$$, $$R_p$$ and $$C$$ each within 2 % of the known values |
| Impedance | $$R_s$$, $$R_p$$ and $$C$$ each within 2 % of the known values |
| Current ranges | Gain within 2 % on every range you will use, after removing the offset; offsets recorded |
| Noise floor | RMS current recorded with the cable open and with the dummy cell, with range and sampling rate; no mains peak with the box closed |
| Contacts | Contact resistance recorded; five reseatings agree within 0.5 Ω |

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Flat-topped transient | Range too sensitive: the current amplifier overloads | Choose a range above $$\Delta E/R_s$$ |
| $$R_s$$ high; ragged record with dropouts | Loose or oxidised lead adds series resistance | Reseat or re-solder; confirm with the shorting chip |
| Sharp peaks at 50 or 60 Hz and multiples | Mains pickup on unshielded leads | Close the box; ground it; shorten and twist the leads |
| Gain wrong on one range only | That range is out of calibration | Run the instrument's calibration, or log a correction factor |
| Reading at 0 V not zero on the lowest range | Input offset or leakage across the board | Subtract it; clean flux residue from the connector |
| $$C$$ low, and lower at higher bias | Ceramic capacitor | Fit a film capacitor |
| Phase lag that grows above 10 kHz | Cable capacitance | Shorten the cable; note the usable frequency limit |

## Without a bench

- [`b1-step.csv`](../assets/data/build/b1-step.csv): three step records. Fit each and decide which pass.
- [`b1-impedance.csv`](../assets/data/build/b1-impedance.csv): two spectra of the dummy cell and one of the shorting chip. Fit the first two; read the contact resistance from the third.
- [`b1-noise.csv`](../assets/data/build/b1-noise.csv): four noise records. Compute each RMS value and spectrum, then average into 0.2 s bins and compute the RMS again.
- [`b1-range-check.csv`](../assets/data/build/b1-range-check.csv): three readings on each of four ranges. Find each gain and offset. One range fails.

> **Variants**
>
> - **Low-impedance dummy.** 10 Ω in series with 1 µF sits closer to the 9 Ω film of stage B2. Use it to check accuracy at 100 kHz.
> - **Constant-phase behaviour.** A real film is not an ideal capacitor ([stage B2](b2-electrode-and-film.md)). The dummy cell tests the instrument, not that model.
> - **An open design.** If you build one of the four open potentiostats, run this stage on every unit you make.
{: .variants-box}

> **Safety**
>
> Low voltages only. Keep a mains-powered instrument earthed and do not open its case. Solder in a ventilated place and wash your hands afterwards.
{: .safety-box}
