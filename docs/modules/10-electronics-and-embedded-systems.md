---
layout: course
title: "Electronics and embedded systems"
section: modules
kicker: "Module 10 · Part 3: the instrument"
meta: "Graduate · about 4 hours · needs Modules 04 and 06"
math: true
description: "Learn to draw a potentiostat as two amplifiers, budget its noise from picoamps to microamps, choose a range, a sampling rate and a filter, specify the record, flags and heater limit that…"
---

**After this module you can** draw a potentiostat as two amplifiers, budget its noise from picoamps to microamps, choose a range, a sampling rate and a filter, specify the record, flags and heater limit that make an unattended log trustworthy, and budget the radio, storage, power and operator interface around it.

> **Path A · Scentience ODK (recommended)**
>
> Audit an exported recording at [O1](../odk-track.md#o1), then repeat through a documented SDK at [O5](../odk-track.md#o5). Identify timestamp units and clock meaning, calculate the distribution of record intervals and list missing or invalid fields. Record the power source and software versions. Inspect battery or fault fields only if your interface exposes them. Packet interval, measurement time and chemical response time are different quantities.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B1](../build/b1-potentiostat-check.md) proves the potentiostat on a dummy cell and records its noise floor. [Stage B6](../build/b6-base-electronics.md) adds microcontroller, radio, storage, heater and battery, then runs eight hours unattended. Oxygen is read on the 100 µA range, each stored reading is the mean of 100 conversions, and the heater stops at 50 °C.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Two amplifiers around a cell

How do we hold an electrode at a given potential while measuring the current through it? Our potentiostat uses two operational amplifiers, each driving its output until its two inputs are at the same voltage.

[![Block diagram of a potentiostat: set potential, control amplifier, three-electrode cell, transimpedance amplifier, filter and converter.](../assets/figures/m10-potentiostat-blocks.svg)](../assets/figures/m10-potentiostat-blocks.svg)

- **Control amplifier.** Drives the counter electrode until the reference electrode sits at the set potential relative to the working electrode. The reference input draws almost no current. If its wire comes off, the loop regulates nothing, yet the trace can still look smooth.
- **Transimpedance amplifier.** Holds the working electrode at $$V_\mathrm{mid}$$ and passes the cell current $$i$$ through a feedback resistor $$R_f$$:

$$ V_\mathrm{out} = V_\mathrm{mid} - i\,R_f $$

Store the sign convention with the data: laboratories differ on which current is positive.

On a two-terminal interdigitated chip the reference and counter leads share one comb, so the set voltage spans both interfaces. That is why stage B3 finds potentials on a three-electrode chip first.

$$R_f$$ sets the range. Take 1 V of usable swing either side of $$V_\mathrm{mid}$$ and a 16-bit converter spanning 2.5 V, so that one code is 38 µV:

| $$R_f$$ | Full scale | One converter code | Thermal noise in 5 Hz |
| --- | --- | --- | --- |
| 10 kΩ | 100 µA | 3.8 nA | 2.9 pA |
| 1 MΩ | 1 µA | 38 pA | 0.29 pA |
| 100 MΩ | 10 nA | 0.38 pA | 0.029 pA |

Oxygen in air gives about 27 µA on the B3 chip, more in humid air, so it belongs on the 100 µA range.

Buy the potentiostat as a module or build an open design: [DStat](https://doi.org/10.1371/journal.pone.0140349); [CheapStat](https://doi.org/10.1371/journal.pone.0023783), made for teaching; [KickStat](https://doi.org/10.3390/s20082407), coin-sized, with a reported instrumental detection limit of 4.5 nA; or [ABE-Stat](https://doi.org/10.1149/2.0061909jes), which adds impedance spectroscopy and a radio.

## A noise budget

We can compare errors by expressing each as an equivalent current at the amplifier input. Random contributions add in quadrature and increase with measurement bandwidth $$B$$.

| Source | Expression | 1 MΩ range, $$B$$ = 5 Hz |
| --- | --- | --- |
| Thermal noise of $$R_f$$ | $$\sqrt{4 k_B T B / R_f}$$ | 0.29 pA |
| Shot noise of a 100 nA signal | $$\sqrt{2 q\, i\, B}$$ | 0.40 pA |
| Amplifier voltage noise $$e_n$$ on a cell of capacitance $$C$$ | $$2\pi e_n C \sqrt{B^3/3}$$ | 0.41 pA |
| Converter step | one code $$/\sqrt{12}$$ | 11 pA |
| Leakage, 1 V across 10 GΩ | $$V/R$$ | 100 pA, steady |
| Mains pickup, 0.1 pF to a 230 V conductor | $$2\pi f C V$$ | 7.2 nA at 50 Hz |

At 25 °C we assume $$e_n$$ = 20 nV/√Hz, a typical datasheet value that actual amplifiers exceed below a few hertz. Replace the illustrative $$C$$ = 0.5 µF with your B2 fit. The amplifier's input (bias) current, under a picoamp for a suitable part, adds a steady offset.

- **A larger $$R_f$$ is quieter.** Thermal current noise ([Johnson 1928](https://doi.org/10.1103/PhysRev.32.97); [Nyquist 1928](https://doi.org/10.1103/PhysRev.32.110)) falls as $$1/\sqrt{R_f}$$ while the signal voltage grows as $$R_f$$. Use the largest resistor that the biggest expected current will not saturate.
- **The cell is part of the amplifier.** A capacitive cell turns voltage noise into current, more so at high frequency. Narrowing the bandwidth pays as $$B^{1.5}$$.
- **Resolution is not noise.** The three analogue terms total 0.64 pA. The converter step is 17 times that, so here more bits would help and a quieter amplifier would not.
- **The largest terms are not random.** No averaging removes a steady leak. A *guard* is a conductor around the input, driven to the input's own potential, so no voltage and no current crosses the insulation. A *shield* is a grounded enclosure that intercepts electric fields. Stage B4 accepts 1 GΩ between pins: at 1 V that leaks 1 nA, harmless beside 27 µA and ruinous on the 10 nA range.

[![Calculated rms current noise against bandwidth on the 100 microampere and 10 nanoampere ranges, split into thermal, shot, amplifier and converter terms.](../assets/figures/m10-noise-budget.svg)](../assets/figures/m10-noise-budget.svg)

*Calculated, not measured. On the oxygen range the converter sets the floor. On the most sensitive range the amplifier's voltage noise takes over above about 2 Hz.*

This calculation gives us a lower bound. Stage B1 measures the actual noise, and blanks include fluctuations in flow, temperature, and the film itself ([Module 11](11-calibration-and-uncertainty.md)).

## From volts to numbers

**Resolution.** One code is the converter span divided by $$2^N$$, then by $$R_f$$: 3.8 nA on the 100 µA range, or 0.003 % oxygen. Rounding to a code acts as noise of one code$$/\sqrt{12}$$ only if the signal wanders across several codes ([Bennett 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01340.x)). A signal quieter than one code returns the same number every time, and averaging gains nothing.

**Sampling.** At a sampling rate $$f_s$$, the converter cannot distinguish a frequency $$f$$ from $$\lvert f - k f_s \rvert$$ for any whole number $$k$$ ([Shannon 1949](https://doi.org/10.1109/JRPROC.1949.232969)). We must therefore remove frequencies above $$f_s/2$$ before conversion. No subsequent digital filter can distinguish them. If we take instantaneous samples of 49.98 Hz mains interference ten times a second, we observe a 0.02 Hz oscillation with a period of 50 s, easily mistaken for drift.

**Filtering.** Averaging over a window $$T$$ multiplies a sine of frequency $$f$$ by

$$ \left\lvert \frac{\sin(\pi f T)}{\pi f T} \right\rvert $$

which is zero at every multiple of $$1/T$$. A 0.1 s window removes both 50 Hz and 60 Hz and leaves a noise bandwidth of $$1/(2T) = 5$$ Hz. The build converts at 1 kHz behind an analogue low-pass filter and stores the mean of each 100 conversions.

[![Left: 49.98 hertz interference sampled ten times a second appears as a slow wave; 0.1 second averages stay at zero. Right: gain of a 0.1 second average, with nulls at 50 and 60 hertz.](../assets/figures/m10-aliasing.svg)](../assets/figures/m10-aliasing.svg)

*Calculated example.*

## Time, records and flags

If I ask when a measurement was made, you may have four timestamps for it, one each for request, acquisition, receipt, and display. Use acquisition time for physical alignment and retain receipt time to diagnose transport latency. Measure your interface's jitter. In the reference build, stamp each sample with a counter and the unit's own clock. A 20 ppm error accumulates to 0.58 s in eight hours.

Keep the available timestamps and document their meaning. A skipped counter can indicate dropped records; a clock jump can indicate a reset, clock adjustment or acquisition pause. Resolve the cause from the event log. An ODK interface may expose only some of these fields; record that limit.

[![An invented acquisition schedule places source, receipt and display times on different rows and leaves one lost record missing.](../assets/figures/m10-observation-clocks.svg)](../assets/figures/m10-observation-clocks.svg)

*Invented timing example: source, receipt and display times differ, and a missing record remains missing. [Plotted data](../assets/data/learning/m10-observation-clocks.csv).*

For the Path B reference build, each record carries counter, time, raw code, range, set potential, film temperature, supply voltage, cartridge identity, firmware and calibration versions, and flags. Write it to local storage first; the radio sends a copy.

| Flag | Raised when | Because |
| --- | --- | --- |
| Range | Reading at or above 95 % of full scale | A clipped value is a lower bound |
| Supply | Battery below its limit | The converter's reference is suspect |
| Gap | Counter or clock step is wrong | Missing data must not look like zeros |
| Contact | Cartridge check fails | An open reference gives a smooth, meaningless trace |
| Heater | Heater on, or film still warm | Sensitivity depends on temperature |
| Reset | First record after a restart | The clock started again |

Keep the measurement, its validity and any decision drawn from it as three separate outputs. A fault is never a zero and never "no vapour".

## Acquisition and decisions are separate state machines

A valid voltage is not yet a valid chemical decision. Use one state machine to schedule the experiment and another to report what the measurements support. The following is a teaching design to implement and test, not a manufacturer specification.

[![An acquisition cycle checks, settles, measures, recovers and rechecks. A separate decision is invalid, ready or event; predefined thresholds and dwell times control event transitions.](../assets/figures/build-acquisition-decision-states.svg)](../assets/figures/build-acquisition-decision-states.svg)

| Acquisition state | Work | Condition for leaving it |
| --- | --- | --- |
| Check | Verify cartridge identity, allowed settings, contacts and supply | Self-test passes and the required calibration is available |
| Flush and settle | Deliver the reference condition; log flow, temperature and baseline | The predeclared settling checks pass before a timeout |
| Measure | Acquire, time-stamp and store observations | The trial ends or a quality check fails |
| Purge and recover | Deliver clean reference gas; use heat only for an allowed cartridge | The chosen recovery procedure ends within its limits |
| Cool and recheck | Return to measurement conditions; repeat blank and reference | Both checks pass; otherwise return a fault |

Every state has a timeout and a recorded exit reason. A fault interrupts the normal cycle and disables heating; the instrument retains the samples and fault history that explain what happened. After replacement or restart, enter **Check** again. Firmware settings for an unfamiliar cartridge must not be inherited from the last one.

The separate decision output is **INVALID** while warming, settling, missing data or failing a quality check; **READY** for valid measurements with no event; and **EVENT** when a predefined condition is met. An event indicator is a classroom experiment, not a certified warning system.

For a response that increases with the target, choose an on-threshold $$h_\mathrm{on}$$ and a lower off-threshold $$h_\mathrm{off}$$. Require the condition to persist for a declared dwell time. This hysteresis prevents a value near one threshold from switching the indicator on every sample. Reverse the inequalities for a decreasing response. Choose the thresholds, dwell and baseline rule on training/reference runs, freeze them, and report false events per recording time and missed events on held-out trials. Dwell time uses acquisition timestamps, not a count of received packets. An invalid interval breaks the dwell; it never counts as evidence that the target disappeared.

[Stage B6](../build/b6-base-electronics.md#test-the-decision-and-recovery-workflow) checks the states by replaying threshold crossings, gaps and faults before attaching a gas sample. [Module 11](11-calibration-and-uncertainty.md) explains the distinction between a decision threshold and a detection limit.

## Heat and power

Vapour leaves the film by the diffusion that brought it in, so recovery takes about $$L^2/D$$. Warming lowers the viscosity $$\eta$$: [EMIM][NTf₂] goes from 32.5 mPa·s at 25 °C to about 15 mPa·s at 50 °C (medians of the datasets in [NIST ILThermo](https://ilthermo.boulder.nist.gov)). If $$D$$ scales as $$T/\eta$$, recovery at 50 °C is about 2.3 times faster, an estimate to test at B6.

Raising the cartridge seat by $$\Delta T$$ through a thermal resistance $$R_\mathrm{th}$$ to the surroundings takes

$$ P = \frac{\Delta T}{R_\mathrm{th}} $$

Assuming $$R_\mathrm{th}$$ = 100 K/W, a design value to verify by measurement, a rise of 25 K requires 0.25 W, or 68 mA from a 3.7 V cell. Short pulses consume little energy, although continuous heating would dominate the battery budget.

- **50 °C at the film.** A design value, 10 K under the temperature at which B2 dries the same film. Check your cartridge material's softening point too.
- **Never a tetrafluoroborate film.** Its hydrolysis speeds up when warm and releases hydrogen fluoride ([Freire et al. 2010](https://doi.org/10.1021/jp903292n)). The firmware heats only when the cartridge record names an [NTf₂]⁻ film.
- **A cut-out that does not depend on the firmware.**
- **Flag warm readings.** A calibration belongs to one temperature.

Heater, pump and radio share one battery. Unless you stagger them their peaks coincide, and the supply sags.

## The rest of the base unit

Imagine receiving a measurement from an unattended instrument. We would like to know which instrument made it, where and when, whether it was working properly, and what the operator should do next. We purchase each module below with its own datasheet. The engineering lies in budgeting for their combined operation and anticipating failures.

[![Block diagram of a base unit: analogue front end and cartridge at the centre, surrounded by power, radio, position and time, storage and security, operator interface, auxiliary sensors and self-check, all inside a shielded enclosure.](../assets/figures/m10-base-unit.svg)](../assets/figures/m10-base-unit.svg)

| Block | Options | Rule that survives every option |
| --- | --- | --- |
| Radio | Bluetooth Low Energy to a phone; Wi-Fi to a network; cellular where there is neither; a mesh between fixed nodes | The radio sends a copy. Storage holds the record, and the link may drop for hours |
| Position | Satellite fix outdoors, good to a few metres under open sky; a surveyed position for a fixed node; the robot's own pose estimate | Position goes in the record with its uncertainty, like time |
| Storage and sync | Local flash first; upload when a link exists; counters make gaps visible | Never reorder or fill in. A missing record stays missing |
| Security | Authenticated encryption of stored and transmitted records (AES-GCM, with hardware support on many microcontrollers); paired, encrypted radio links; signed firmware | The key lives in protected storage, never in source code or a log |
| Operator interface | Status light, sounder, vibration motor, small display, companion app | One distinct signal for each of INVALID, READY and EVENT. INVALID never looks like "clear" |
| Auxiliary sensors | Temperature, humidity and pressure at the cell; an inertial sensor for motion; a particle counter for filter loading | They explain the chemical channel. They do not replace a blank |
| Self-check | Switch the [stage B1](../build/b1-potentiostat-check.md) dummy cell across the front end at power-up; check supply, clock, memory and each sensor's heartbeat | A failed check blocks measurement and is logged with its reason |
| Power | Lithium cell; USB; a vehicle supply through a regulator; a small solar panel for a fixed node | Budget the average and the peak separately |
| Enclosure | Shield over the analogue front end; a thermal path for the heater; a vented, splash-resistant case; mounts for bench, wall, vehicle or robot | Re-run the noise floor and the step response with the lid closed |
| Tamper evidence | Lid switch, seal label, a counter that only goes up, a signed log | Evidence only. Nothing that can injure a person or destroy the unit |

**A companion-app workflow** is the acquisition state machine with words on it: pair, scan the cartridge and inlet codes, run the self-check, prompt and count down, show quality live, then report the result with its validity and uncertainty and offer an export. If the app can show a number while the record says INVALID, the app is wrong.

**A power budget.** Average current is each load's current times the fraction of time it is on.

| Load | Current when on | Duty | Average |
| --- | --- | --- | --- |
| Microcontroller and front end | 5 mA | 100 % | 5.0 mA |
| Pump | 30 mA | 20 % | 6.0 mA |
| Heater, from the section above | 68 mA | 5 % | 3.4 mA |
| Bluetooth Low Energy | 8 mA | 5 % | 0.4 mA |
| **Total** | | | **14.8 mA** |

A 1,000 mAh cell lasts $$1000/14.8 = 68$$ h. If we substitute Wi-Fi at 120 mA and the same 5 % duty, the average rises to 20.4 mA and battery life falls to 49 h. A satellite receiver operating continuously at 25 mA would draw more than everything else combined. These currents are illustrative. Measure yours in [stage B6](../build/b6-base-electronics.md).

[![Left: stacked average current for four configurations of the base unit. Right: battery life against average current for three cell capacities.](../assets/figures/m10-power-budget.svg)](../assets/figures/m10-power-budget.svg)

*Illustrative currents, not measurements. The radio and the position fix, not the electrochemistry, decide battery life.*

**Solar check.** A 1 W panel that averages 15 % of its rating outdoors supplies 150 mW. The unit above draws $$14.8\ \mathrm{mA} \times 3.7\ \mathrm{V} = 55$$ mW, so the panel carries it with a margin of 2.7 before charger losses and dull weeks.


> **Variants**
>
> - **Single-chip front end.** One part holds both amplifiers and the range switch (datasheets: [LMP91000](https://www.ti.com/lit/ds/symlink/lmp91000.pdf), [AD5940](https://www.analog.com/en/products/ad5940.html)).
> - **Auto-ranging.** Let the firmware switch $$R_f$$. Log every switch and discard the settling time.
> - **Faster sampling.** For onset timing on a robot ([Module 16](16-olfaction-and-active-sampling.md)), store 100 readings a second and rely on the shield: a shorter average no longer nulls mains.
{: .variants-box}

> **How to read a claim**
>
> A quoted current resolution or noise floor needs five facts beside it: the bandwidth or averaging time; the range; whether a cell, a dummy load or nothing was connected; the shielding; and whether the figure is one converter code or measured scatter.
{: .claim-box}

## Check yourself

1. Oxygen gives 27 µA in dry air and up to 1.5 times that in humid air. The output can swing 1 V. What is the largest usable $$R_f$$, and what is one code worth in oxygen at 10 kΩ?

   <details markdown="1"><summary>Answer</summary>

   $$R_f \le 1/(40.4\times10^{-6}) = 24.8$$ kΩ, so choose 10 kΩ. One code is 3.8 nA. At 1.28 µA per percent that is 0.003 % oxygen.
   </details>

2. Mains at 60 Hz reaches a converter that samples instantaneously 25 times a second. Where does it appear? What if each stored reading is a 0.1 s average?

   <details markdown="1"><summary>Answer</summary>

   At $$\lvert 60 - 2\times25 \rvert = 10$$ Hz, inside the band. A 0.1 s window holds exactly six cycles of 60 Hz, so its mean is zero and nothing is left to alias.
   </details>

3. Two units on a robot must agree on arrival times within 0.1 s. Each has a 20 ppm crystal. How often must they be synchronised?

   <details markdown="1"><summary>Answer</summary>

   At worst they diverge at 40 ppm, so 0.1 s takes $$0.1/(40\times10^{-6}) = 2500$$ s. Synchronise at the start and at least every half hour.
   </details>

> **Key papers**
>
> - Dryden & Wheeler (2015), [DStat: a versatile, open-source potentiostat for electroanalysis and integration](https://doi.org/10.1371/journal.pone.0140349), *PLoS ONE* 10, e0140349.
> - Rowe et al. (2011), [CheapStat: an open-source, "do-it-yourself" potentiostat for analytical and educational applications](https://doi.org/10.1371/journal.pone.0023783), *PLoS ONE* 6, e23783.
> - Hoilett et al. (2020), [KickStat: a coin-sized potentiostat for high-resolution electrochemical analysis](https://doi.org/10.3390/s20082407), *Sensors* 20, 2407.
> - Jenkins et al. (2019), [ABE-Stat, a fully open-source and versatile wireless potentiostat project including electrochemical impedance spectroscopy](https://doi.org/10.1149/2.0061909jes), *J. Electrochem. Soc.* 166, B3056–B3065.
> - Johnson (1928), [Thermal agitation of electricity in conductors](https://doi.org/10.1103/PhysRev.32.97), *Phys. Rev.* 32, 97–109.
> - Bennett (1948), [Spectra of quantized signals](https://doi.org/10.1002/j.1538-7305.1948.tb01340.x), *Bell Syst. Tech. J.* 27, 446–472.
{: .key-papers}
