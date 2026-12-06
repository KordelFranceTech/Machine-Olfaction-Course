---
layout: course
title: "B6 · Base electronics"
short_title: "B6"
section: build
kicker: "Path B · Build track · Stage B6"
meta: "Two sessions and one eight-hour run · needs stages B1 and B5 and Module 10"
description: "You make the base: a microcontroller with radio, a data log, a heater driver and a battery around the potentiostat."
---

**You make** the base: a microcontroller with radio, a data log, a heater driver and a battery around the potentiostat. **You prove** that it runs eight hours unattended without missing a sample, with timestamps you can trust and a flag on every fault.

> **Path A · Scentience ODK (recommended)**
>
> Use [O1](../odk-track.md#o1) and [O5](../odk-track.md#o5) to audit an app export and a documented SDK recording. Choose a recording duration relevant to your application, list gaps and missing fields, and record power source and versions. Inspect battery and fault data only where available. This does not require modifying kit electronics, and the reference build’s eight-hour battery target is not an ODK specification.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

| Part | Specification that matters |
| --- | --- |
| Potentiostat | From B1, with a digital link to the microcontroller and its measured noise floor |
| Microcontroller with radio | A hardware timer for sampling; a 32.768 kHz crystal of 20 ppm or better; a brown-out detector, which resets the processor when the supply falls too low; a watchdog timer, which restarts stalled firmware |
| Storage | Flash or card of 16 MB or more: eight hours of ten 32-byte records a second is 9.2 MB |
| Heater | Thin-film resistor under the cartridge seat, about 0.25 W; a thermistor beside it; a cut-out that opens above 50 °C without the firmware |
| Battery | Protected lithium-ion cell with charger, sized from a measured current budget plus half again |
| Dummy cell | From B1, mounted in place of the cartridge |

## Steps

1. **Sample from a timer.** A hardware timer starts each conversion and an interrupt puts the result in a buffer. Storage and radio run in the main loop, where they cannot delay a sample.
2. **Average.** Convert at 1 kHz and store the mean of each 100 conversions, ten records a second ([Module 10](../modules/10-electronics-and-embedded-systems.md)). Feed a 50 Hz or 60 Hz sine from a signal generator into the input through a 10 MΩ resistor: it should vanish from the stored record.
3. **Stamp every record.** Sample counter, the unit's clock, raw code, range, set potential, film temperature, supply voltage, cartridge identity and flag bits. Write to storage first, then send a copy by radio.
4. **Raise flags.** Implement the six flags of Module 10: range, supply, gap, contact, heater, reset. With the dummy cell fitted, cause each fault on purpose: a smaller resistor, a bench supply turned down, a blocked main loop, a lifted cartridge, a heater pulse, the reset button.
5. **Close the heater loop** on the thermistor with a limit of 50 °C. Measure the steady power and the time to cool. Confirm the cut-out, and confirm that the firmware refuses to heat a cartridge whose record does not name an [NTf₂]⁻ film.
6. **Budget the battery.** Measure the current with pump, radio and heater in every combination, then the supply voltage under the worst one.
7. **Run eight hours** on battery with the oxygen element of B3 in dried room air, two ten-minute heater pulses scheduled, and nobody present. A computer records the radio copy with its own arrival times.
8. **Audit the log from the data, not from the flags.** Check counter steps, clock steps, values against the range and supply against its limit. Only then compare with the flags.

[![Chain of blocks from a 1 kilohertz hardware timer through conversion, interrupt and buffer to the mean of 100, then storage first and a radio copy; below, one 32-byte record as a strip of nine stamped fields, and the sum that gives 288,000 records and 9.2 megabytes in eight hours.](../assets/figures/b6-record-pipeline.svg)](../assets/figures/b6-record-pipeline.svg)

*Steps 1 to 3 in order. Sampling sits on the timer, so a slow write or a radio pause cannot move a sample. The storage sum is the one in the parts table.*

## Test the decision and recovery workflow

Implement the acquisition states in [Module 10](../modules/10-electronics-and-embedded-systems.md#acquisition-and-decisions-are-separate-state-machines): check, flush/settle, measure, recover, cool/recheck. Add the acquisition state, its exit reason and the separate decision state to each record. Keep the original raw value and quality flags. A visible event indicator may report the decision, but the data record remains the evidence.

Before any exposure, write the on/off thresholds, dwell times, timeout rules and invalid-data policy. Use the dummy cell or a replay stream to check the decision transitions:

| Input case | Expected behaviour |
| --- | --- |
| Valid readings remain below the on-threshold | READY; no event |
| A brief crossing shorter than the dwell | No event; the dwell restarts when the condition fails |
| A sustained crossing | EVENT after the declared dwell, with its time recorded |
| Values fluctuate between on- and off-thresholds | The current valid decision persists |
| Values stay below the off-threshold for its dwell | Return from EVENT to READY |
| A gap, clipped value, contact fault or warm interval | INVALID immediately; break any pending dwell and retain prior event history |
| Restart or cartridge replacement | Return to identity and self-test checks before measuring |

For a decreasing response, reverse the threshold comparisons. Use the unit's acquisition time for the dwell and compare the emitted transitions against the expected sequence. A long radio pause must not be mistaken for sustained chemical evidence. After the replay passes, report false-event rate, missed-event count and invalid time on independent test recordings. Threshold tuning after viewing those recordings requires a new held-out test.

[![Synthetic replay stream against an on-threshold and an off-threshold, with the decision drawn as a strip below: a brief crossing gives no event, a sustained crossing gives an event after the dwell, the event holds between the thresholds and is released below the lower one, and a gap makes the decision invalid at once.](../assets/figures/b6-decision-replay.svg)](../assets/figures/b6-decision-replay.svg)

*Synthetic data. An invented stream with invented thresholds and a 5 s dwell, timed on the unit's clock. Draw the strip you expect first, then compare it with what the firmware emits.*

The heater also needs a **restoration test**, beyond reaching its temperature safely. Record a blank and a repeatable reference response, run the recovery procedure, cool to the original measurement conditions, then repeat both measurements. Do at least three cycles and include an otherwise matched no-heat recovery. Set the allowed baseline and reference-response changes from repeat runs before comparing the procedures. A restored baseline with a changed reference response fails: sensitivity may have changed. A failure requires investigation and, if the cartridge is retained, a new calibration. The firmware must keep the result invalid while cooling or while these checks fail.

At B6 the reference can test repeatability without supporting an absolute concentration claim; B7 supplies the calibrated comparison. Keep any recovery schedule a measured teaching parameter for the chosen film, within the existing 50 °C cut-out and film-type restriction.

## Systems checks

The rest of the base unit is specified in [Module 10](../modules/10-electronics-and-embedded-systems.md#the-rest-of-the-base-unit). Add only the blocks your application needs, and test each one by breaking it.

| Block | Test | Pass |
| --- | --- | --- |
| Store and forward | Switch the radio link off for 30 minutes of the eight-hour run | The uploaded log equals the stored log, record for record, with no reordering |
| Encryption | Read the storage chip from a computer without the key; capture the radio traffic | No reading, identifier or position is legible |
| Position | Log a satellite fix for 30 minutes at a surveyed outdoor point; then indoors | Scatter and offset reported; indoors the record says "no fix", not the last position |
| Operator signals | Replay the decision cases in the table above | Each of INVALID, READY and EVENT gives its own light, sound and display state |
| Self-check | Start with the dummy cell disconnected, then with a wrong resistor | Measurement is refused and the reason logged, both times |
| Enclosure | Repeat the stage B1 noise floor and one stage B5 step with the lid closed and the radio transmitting | Noise within 20 % of the open-bench figure; delay within 0.5 s |
| Tamper evidence | Open the lid during a run | The event is logged with its time; measurement continues or stops as you declared in advance |

## Acceptance test

| Check | Pass |
| --- | --- |
| Completeness | 288,000 records in storage; every counter step is 1 and every clock step is 100 ms ± 1 ms |
| Clock | Drift against the computer under 1 s in eight hours (35 ppm) |
| Faults caused on purpose | Each of the six raises its flag in the same record or the next |
| Faults found by the audit | None without a flag; none in the unattended run except the heater flag |
| Accuracy | Dummy-cell current within 2 % of the B1 value and noise within twice the B1 floor, with pump, radio and heater running |
| Heater | Film never above 50 °C; cut-out and film-type lock verified |
| Battery | Supply at least 0.2 V above the brown-out limit throughout |
| Decision logic | Every replay case above yields the declared transition sequence, including invalid-data priority and timestamp-based dwell |
| Recovery | Blank and reference response meet predeclared repeatability bounds after cooling on all three cycles; no-heat comparison retained |
| Identity and provenance | Restart and replacement force the check state; each result retains cartridge, calibration, acquisition state and decision state |

[![Eight-hour synthetic log: current against a 30 microampere range limit, supply voltage against a 3.30 volt limit, and the flags raised, with three faults marked A, B and C.](../assets/figures/b6-log-overview.svg)](../assets/figures/b6-log-overview.svg)

*Synthetic data. Faults A and C were flagged. Fault B was not: this firmware looked for gaps in the sample counter, and a stalled loop skips no numbers.*

## What to expect

Run 1 of the synthetic set fails three ways.

| Fault | What the data show | Flagged | Cause |
| --- | --- | --- | --- |
| A | Current at or near the 30 µA range limit for 14 minutes, starting with a heater pulse | Yes | Range chosen with 10 % headroom; a warm film passes more current |
| B | One clock step of 57 s for 100 samples, at 4.6 h | No | A storage write blocked the sampling loop for 47 s |
| C | Supply at 3.28 V during the second pulse, then a restart | Yes | Battery too small for heater, pump and radio together |

A flag does not rescue fault A. The clipped readings say only "at least 30 µA", and those minutes are lost. The cure is the 100 µA range.

Run 2 uses the 100 µA range, timer sampling and a larger cell. It has 2,880 radio records and no gap. The current peaks at 44 µA, inside the range, during each pulse, and the supply ends at 3.72 V. It passes.

[![Left: unit clock time per 100 samples, 10 seconds throughout except one 57 second step in run 1. Right: host arrival time minus unit clock for run 2, drifting by half a second over eight hours.](../assets/figures/b6-timestamp-check.svg)](../assets/figures/b6-timestamp-check.svg)

*Synthetic data. The unit's clock gains 18 ppm, 0.52 s in eight hours: inside the limit here, and far too much for comparing two units at stage B9 without synchronising them.*

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Clock steps longer than 100 ms, counter continuous | Sampling waits for storage or radio | Timer and buffer, as in step 1; raise the gap flag on clock steps too |
| Counter skips | Buffer overflows during a long write | Larger buffer; write in blocks |
| Flat-topped trace with no flag | Amplifier clips before the converter's last code | Flag at 95 % of range, not at the last code |
| Noise in bursts every few seconds | Radio transmit current on the analogue supply | Separate regulator; transmit between conversions |
| A swell lasting tens of seconds | Mains pickup, aliased | Close the shield; check the 0.1 s average |
| Restarts under load | Battery sags when loads coincide | Larger cell; stagger heater and radio |

## Without a bench

Two files hold the radio copy of an eight-hour run: one record in every hundred, with the computer's arrival time.

- [`b6-log-run1.csv`](../assets/data/build/b6-log-run1.csv): first firmware. Find the three faults from the data alone, then decide which were flagged.
- [`b6-log-run2.csv`](../assets/data/build/b6-log-run2.csv): after the fixes. Run the same audit, and estimate the clock error in parts per million from arrival time against the unit's clock.

The column `flag_bits` is a bit field. Test one flag with, for example, `flag_bits & 4`.

> **Safety**
>
> Use a lithium-ion cell with a protection circuit, charge it only with a charger made for it, and never short or puncture it. Keep the heater limit at 50 °C and test the cut-out before the unattended run. Never heat a tetrafluoroborate film.
{: .safety-box}
