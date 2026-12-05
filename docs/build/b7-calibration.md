---
layout: course
title: "B7 · Calibration"
short_title: "B7"
section: build
kicker: "Path B · Build track · Stage B7"
meta: "Two sessions on different days · needs stages B3, B5 and B6 and Module 11"
math: true
description: "You make a calibration for oxygen by amperometry and for ethanol by impedance, each with a critical value and a detection limit."
---

**You make** a calibration for oxygen by amperometry and for ethanol by impedance, each with a critical value and a detection limit. **You prove** that both limits come from blanks, and that they hold on a different day with freshly prepared standards.

> **Path A · Scentience ODK (recommended)**
>
> The core ODK exercise at [O3](../odk-track.md#o3) is repeatability and recovery. Extending it to calibration requires independently established concentrations at the sensor and the blank, replicate and second-day checks below. A liquid dose in a closed box is only a nominal preparation calculation until evaporation, mixing, losses and concentration are verified. Without that reference, use this stage’s synthetic datasets for detection-limit calculations and do not claim an ODK detection limit.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

| Part | Specification that matters |
| --- | --- |
| Oxygen element | Three-electrode chip and film from B3, at its operating potential, on the 100 µA range |
| Vapour element | Interdigitated chip and film from B2, series resistance tracked at one high frequency |
| Zero gas | Dry nitrogen for oxygen; dry cylinder air for ethanol |
| Oxygen standards | Dry air blended into nitrogen with the two flow meters of B3, plus a low-range meter (0–20 mL/min) for the lowest level |
| Ethanol standards | A small flow of air bubbled through a few millilitres of ethanol in a capped vial, then diluted with dry air; a thermometer reading to 0.1 °C in the liquid |
| Sampling path and base | From B5 and B6. Standards enter at the inlet, so path losses are inside the calibration |

The ethanol level follows from the liquid temperature $$T$$ and the dilution. Between 20 and 93 °C the saturated vapour pressure is

$$ \log_{10}\!\left(\frac{p_\mathrm{sat}}{\mathrm{bar}}\right) = 5.24677 - \frac{1598.673}{T/\mathrm{K} - 46.424} $$

([NIST Chemistry WebBook](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Mask=4)). At 25 °C that is 7.87 kPa, or 7.8 % by volume, so one part of saturated stream in 39 gives 2,000 ppm.

## Steps

1. **Define one reading.** Give 60 s of zero gas, then 60 s of sample. Average the last 20 s of each. The reading is sample minus zero. Fix this before you take data and do not change it.
2. **Twenty blanks.** Zero gas as the sample, each a complete exposure, spread through the session.
3. **Calibration series.** Five levels, three exposures each, in random order: 1 to 21 % oxygen; 500 to 4,000 ppm ethanol.
4. **Fit a line** to the calibration readings. Plot the residuals against level and against run order.
5. **Compute the critical value and detection limit** from the blank mean $$\bar y_B$$, the blank standard deviation $$s_B$$ and the slope $$s$$ ([Module 11](../modules/11-calibration-and-uncertainty.md)):

   $$ y_C = \bar y_B + 1.729\, s_B \sqrt{1 + \tfrac{1}{20}}, \qquad c_D = \frac{2\,(y_C - \bar y_B)}{s} $$

6. **Twenty low-level readings** of a standard prepared close to $$c_D$$. Count how many exceed $$y_C$$ and compare their scatter with $$s_B$$.
7. **Day 2.** Prepare everything afresh: new blend settings, fresh ethanol, a new thermometer reading. Take ten blanks, ten low-level readings and three readings of a mid-range check standard. Apply the day-1 line and the day-1 $$y_C$$ unchanged.
8. **Write the budget** of Module 11 and state the expanded uncertainty $$U$$ beside every result.

## Acceptance test

| Check | Pass |
| --- | --- |
| Blanks | Twenty independent exposures with no trend against run order |
| Calibration | Residuals show no curvature; intercept within two standard errors of the blank mean |
| Detection limit | $$y_C$$ and $$c_D$$ computed from blank scatter, stated with $$\alpha = \beta = 0.05$$ and the number of blanks |
| Low level, day 1 | At least 17 of 20 readings above $$y_C$$ |
| Blanks, day 2 | No more than 2 of 10 above the day-1 $$y_C$$ |
| Low level, day 2 | At least 8 of 10 above the day-1 $$y_C$$ |
| Check standard, day 2 | Each reading within $$U$$ of the prepared value |

If the 5 % error rates hold, each of the three counts fails by chance less than 2 % of the time.

[![Day-1 blanks and low-level replicates for the oxygen and ethanol elements, with the critical value and the detection limit drawn as horizontal lines.](../assets/figures/b7-detection-limit.svg)](../assets/figures/b7-detection-limit.svg)

*Synthetic data. One blank in twenty lies above each critical value and one low-level reading in twenty lies below it: the two 5 % error rates, made visible.*

## What to expect

The synthetic set gives:

| | Oxygen | Ethanol |
| --- | --- | --- |
| Blank standard deviation | 0.044 µA | 5.2 mΩ |
| Slope | 1.279 µA per % | 89 µΩ per ppm |
| Critical value | 0.061 % | 103 ppm |
| Detection limit | 0.12 % | 207 ppm |
| Low level detected, day 1 | 19 of 20 at 0.12 % | 19 of 20 at 250 ppm |
| Blanks above $$y_C$$, day 2 | 1 of 10 | 0 of 10 |
| Low level detected, day 2 | 10 of 10 | 9 of 10 |
| Check standard, day 2 | 9.4 % for 10 %, $$U$$ = 0.31 %: **fails** | 1,640 to 1,820 ppm for 1,779 ppm, $$U$$ = 11 %: passes |

- **The quick estimate at B3 was 0.26 %.** It used the scatter of raw samples inside one trace. This one uses whole readings from separate exposures, which is what a decision rests on.
- **The limits survived day 2 because readings are paired.** The ethanol element's resistance in clean air had moved by 0.39 Ω, 75 blank standard deviations. A threshold on the raw resistance would have called every day-2 blank ethanol.
- **The oxygen check failed.** Sensitivity had fallen 6 %, and blanks cannot see a change of slope. Add a day-to-day term to the budget, which widens $$U$$ to 0.8 %, or measure one span standard every session.
- **The day-2 bubbler was 2 °C cooler,** so the same flows delivered 11 % less ethanol. The levels in the file are already corrected. Without the thermometer the difference would have passed for sensor drift.

[![Left: resistance of the ethanol element in clean air on day 1 and day 2, 0.39 ohm apart. Right: day-2 check standards as a percentage of prepared value; oxygen lies outside its uncertainty band, ethanol inside.](../assets/figures/b7-day2-check.svg)](../assets/figures/b7-day2-check.svg)

*Synthetic data. A baseline shift is harmless to paired readings. A sensitivity shift is invisible to blanks.*

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Blanks trend with run order | Film still settling, or carry-over from the last exposure | Wait; lengthen the zero phase |
| Low-level scatter well above blank scatter | Blend not repeatable at low flow | Take the scatter from the low-level readings and say so |
| Residuals curve | Film saturating, or the range limit is near | Narrow the range or fit a curve; never extrapolate |
| Day-2 blanks above $$y_C$$ | Readings not paired; baseline follows humidity or temperature | Pair every sample with its own zero |
| Day-2 check standard off | The standard, or sensitivity drift | Remake the standard first; then widen $$U$$ or add a span check |

## Without a bench

- [`b7-oxygen.csv`](../assets/data/build/b7-oxygen.csv): both days for the oxygen element. Compute $$y_C$$ and $$c_D$$ from the day-1 blanks, fit the calibration, and apply every row of the acceptance test.
- [`b7-ethanol.csv`](../assets/data/build/b7-ethanol.csv): the same for ethanol. Repeat the day-2 test with a threshold on `r_sample_ohm` alone and see what pairing bought.

> **Variants**
>
> - **Another vapour.** Acetone or isopropanol by the same method, with its own vapour-pressure equation.
> - **A curved response.** Linearise the calibration before computing the limit ([Burgués et al. 2018](https://doi.org/10.1016/j.aca.2018.01.062)).
{: .variants-box}

> **Safety**
>
> Saturated ethanol, acetone and isopropanol headspace is flammable. Use a few millilitres in a capped vial, keep flames and sparks away, and vent the outlet outdoors or into a fume hood. Use compressed nitrogen only in a ventilated room. Standards go into the instrument, never to a person.
{: .safety-box}
