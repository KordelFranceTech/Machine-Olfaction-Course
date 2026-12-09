---
layout: course
title: "Plume and timing"
section: labs
kicker: "Lab 07 · goes with stage B9"
meta: "About 3 hours · needs Modules 14 and 16"
math: true
description: "Lab 7: recover the transit time between two sensing units in a wind, see what a mismatch between the units does to it, and test whether bout counts give distance."
---

**Question.** Two units sit 0.40 m apart along a 0.40 m/s wind. Can their records recover the one second between them, what does a difference between the units do to that second, and can a count of bouts tell how far away the source is?

> **Path A · ODK application · O6 · clocks and response delay**
>
> Begin with one ODK recording and the timing audit from [O1](../odk-track.md#o1). Distinguish the observed sample interval from the chemical response time. For an optional two-kit trial, verify device identities, clock offsets and drift, and characterise each unit's response to a common change before estimating transit time. Two timestamp fields alone do not establish synchronisation. **Hand in:** the timing budget, gaps and repeated lag estimates, or the synthetic analysis if no suitable supervised plume experiment is available. See [O6](../odk-track.md#o6).
{: .odk-box}

[![Top left: concentration at two inlets 0.40 m apart over 20 seconds of a plume. Bottom left: the readings of three units over the same interval. Right: the cross-correlation between units A and B from raw readings and from rising rates, peaking near the true lag of 1 second.](../assets/figures/lab07-two-units.svg)](../assets/figures/lab07-two-units.svg)

*Synthetic data. The film turns sharp whiffs into slow swells, yet the second between the two units survives: the rising rates put the correlation peak at 1.04 s.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab07-plume-and-timing.ipynb`](../assets/notebooks/lab07-plume-and-timing.ipynb). It uses numpy, scipy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab07_plume_and_timing.py`. {% include colab-badge.html notebook="lab07-plume-and-timing.ipynb" %}
- [`b9-common-step.csv`](../assets/data/build/b9-common-step.csv) and [`b9-tandem.csv`](../assets/data/build/b9-tandem.csv): the bench step and the parked-robot records of [stage B9](../build/b9-two-units-on-a-mobile-base.md). They are synthetic. The notebook also makes a toy plume with a known transit time.
- The film as a filter, from [Module 14](../modules/14-signal-processing-and-features.md) and [Module 16](../modules/16-olfaction-and-active-sampling.md), and the one line behind lag matching:

$$ t_{90} = 1.03\,\frac{L^2}{D}, \qquad y_A = h_A \ast c, \qquad y_C = h_C \ast c(t - \Delta) $$

Then $$h_C \ast y_A$$ and $$h_A \ast y_C$$ have passed through the same two filters and differ only by the transit time $$\Delta$$. The notebook runs as it stands. Lines marked `# TASK` are the ones you change.

## Tasks

1. **Fit the units.** Fit a gain, a delay and $$L^2/D$$ to each record of the common step, then to its first 3 s only. *Hand in* the fits, the half-rise times, the pairs within the stage's limit of 0.2 s, and what the short fit changed.
2. **Time the arrival.** On 240 s records 2 m downwind, cross-correlate units A and B as raw readings and as rising rates. *Hand in* the lags from four records, the width of each correlation peak, the wind speed implied, and the scatter over 20 s pieces.
3. **Mismatch.** Put unit C (1.5 µL film, longer tube) downwind of A, then upwind. With equal tubes, sweep the downwind film from 0.6 to 2.0 µL. Try to repair C's lag by subtracting one number: its extra dead time, half-rise time or mean delay, or the lag between A and C on the common step. *Hand in* the plot of lag against film volume, the volumes that keep the lag within 25 %, and the four repaired lags with a verdict.
4. **Match the lags.** Filter each record with the other unit's fitted response and correlate again, on the practice plume and at the three stations of `b9-tandem.csv`. Misstate C's $$L^2/D$$ by 10 % and 20 %. *Hand in* the table of lags, the sensitivity to the fit, what matching costs, and, at station 3, how fixed 10 s windows compare with windows grown to three bouts.
5. **Count bouts.** Count bouts per minute on the plume axis from 0.5 m to 6 m, for a sensor with no lag and for the 27 µm film. Halve and double the source. *Hand in* both curves, the distance a halved source reads as, the scatter of a 30 s count, and whether the reference build can use this cue.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.**

| Unit | Delay | $$L^2/D$$ | Half rise |
| --- | --- | --- | --- |
| A | 0.40 s | 2.44 s | 1.33 s |
| B | 0.42 s | 2.54 s | 1.39 s |
| C | 0.92 s | 5.40 s | 2.97 s |

A and B pass. C is 1.64 s behind A. Fitted to the first 3 s alone, unit C returns a gain of 0.90 and $$L^2/D = 4.9$$ s: before the plateau, gain and time scale trade against each other. Record the step until it is flat.

**Task 2.** Raw readings give 1.05 s and rising rates 1.04 s, with a peak 1.1 s wide against 1.9 s. Four records give 1.02 to 1.04 s, a wind of 0.38 to 0.39 m/s. The small excess is real: unit B's tube and slightly thicker film add about 0.04 s. All 48 pieces of 20 s fall within 25 % of the truth, with a scatter of 0.03 to 0.08 s.

**Task 3.** With C downwind the lag is 1.90 s and the wind reads 0.21 m/s. With C upwind it is 0.11 s, a wind of 3.6 m/s. With equal tubes the lag stays within 25 % only from about 0.7 to 1.3 µL; each 10 % of film volume moves it by about 8 %.

| Number subtracted | Value | Lag that remains |
| --- | --- | --- |
| Extra dead time and tube | 0.82 s | 1.09 s |
| Extra half-rise time | 1.64 s | 0.26 s |
| Extra mean delay | 2.00 s | −0.10 s |
| Lag on the common step, same processing | 1.08 s | 0.82 s |

A unit has no single delay. The correlation peak follows the onsets, so the bias of 0.90 s lies nearest the dead-time figure. It also depends on the processing: it is 1.26 s with 1.5 s of smoothing.

**Task 4.**

| Station | A then B | A then C | A then C, matched |
| --- | --- | --- | --- |
| 1, on the axis at 1 m | 1.04 s | 1.96 s | 0.99 s |
| 2, on the axis at 2 m | 1.04 s | 1.94 s | 0.99 s |
| 3, at 3 m and 0.5 m off the axis | 0.97 s | 1.88 s | 0.90 s |

On the practice plume, matching returns 1.00 to 1.02 s for any smoothing from 0.3 to 1.5 s. An error of 10 % in C's $$L^2/D$$ leaves 0.07 s and 20 % leaves 0.15 s. Matching costs bandwidth: both records now carry both films, and the correlation peak widens from 1.3 s to 1.9 s. At station 3, 15 of 24 fixed windows land within 25 % of 1.0 s and the rest scatter from −1.7 s to 4.0 s. The four windows grown to three bouts, 40 to 70 s long, all do.

[![Left: the lag at the correlation peak against the film volume on the downwind unit, with the band within 25 % of the true 1.0 s. Right: lags at three parked stations for units built alike, for a mismatched pair as logged, and for the mismatched pair after lag matching.](../assets/figures/lab07-lag-recovery.svg)](../assets/figures/lab07-lag-recovery.svg)

*Synthetic data. A thicker film downwind reads as a slower wind: 1.5 µL against 1.0 µL turns 0.40 m/s into 0.29 m/s. Filtering each record with the other unit's response brings the lag back to 0.9–1.0 s.*

**Task 5.**

| Distance | 0.5 m | 1 m | 2 m | 3 m | 6 m |
| --- | --- | --- | --- | --- | --- |
| Sensor with no lag, bouts per minute | 167 | 113 | 74 | 57 | 34 |
| 27 µm film, bouts per minute | 9.1 | 6.2 | 2.7 | 0.9 | 0 |

The fast sensor's count falls fivefold. A halved source lowers its count at 2 m to 63, which reads as 2.7 m; a doubled one reads as 1.7 m. The level changes fourfold meanwhile, so the count is the steadier cue. A 30 s count scatters by 20 %, with about twice the variance of random arrivals, because the wandering plume delivers whiffs in clusters.

The film's count follows the level: 0.1, 2.7 and 7.6 per minute at 2 m for the three source strengths. With a source eight times stronger and a threshold of one standard deviation of each record, it counts 7 to 8 per minute at every distance: the wander of the plume, not its whiffs. The reference build cannot read distance from bouts, as Module 16 says. That module's figure uses a different plume model, so its counts differ.

</details>

> **In the build**
>
> [Stage B9](../build/b9-two-units-on-a-mobile-base.md) starts with the common step. It accepts a pair whose half-rise times agree within 0.2 s and matches the lags of any other. Its tandem test asks for a lag within 25 % of boom length over wind speed, from windows holding at least three bouts per unit. A bout there is a sign of contact, not a range finder.
{: .build-box}

## Going further

- **Real sensors.** [Schmuker, Bahr & Huerta (2016)](https://doi.org/10.1016/j.snb.2016.05.098) found in a wind tunnel that the bout rate of metal-oxide sensors predicted distance to the source. A public wind-tunnel record of [72 such sensors](https://doi.org/10.24432/C5JP5N) ([Vergara et al. 2013](https://doi.org/10.1016/j.snb.2013.05.027)) is a place to try the count on real signals. Read [Module 15](../modules/15-machine-learning-and-domain-shift.md) on that dataset's drift first.
