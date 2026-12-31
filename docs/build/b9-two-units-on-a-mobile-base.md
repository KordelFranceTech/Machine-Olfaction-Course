---
layout: course
title: "B9 · Two units on a mobile base"
short_title: "B9"
section: build
kicker: "Path B · Build track · Stage B9"
meta: "Two or three lab sessions · needs stage B7 and Modules 16 and 17"
math: true
description: "You make a slow wheeled robot carrying two calibrated units and a wind sensor. You prove that the two units agree on when vapour arrives, and that the robot reaches a dish of solvent in a…"
---

**You make** a slow wheeled robot carrying two calibrated units and a wind sensor. **You prove** that the two units agree on when vapour arrives, and that the robot reaches a dish of solvent in a fan-driven plume in repeated trials.

> **Path A · Scentience ODK (recommended)**
>
> Follow [O6](../odk-track.md#o6) with an ODK and a separately recorded robot pose. If two kits are available, verify that the chosen app or SDK can record both, retain each identity, and check clock offsets, delivery jitter and response lag before comparing arrival times. A shared timestamp field does not prove synchrony. Use the kit’s measured response to set speed and report the spatial smear; the reference film’s 2.5 s is not an ODK response specification.
{: .odk-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Parts

| Part | Specification that matters |
| --- | --- |
| Two units | From [stage B7](b7-calibration.md), 27 µm films, impedance read ten times a second. Ethanol and isopropanol are not electroactive here ([stage B3](b3-choose-the-potential.md)) |
| Mobile base | Wheeled; holds 0.05 m/s steadily; logs its position |
| Boom | Holds the two inlets 0.40 m apart across the robot, at the height of the dish, on equal inlet tubes |
| Wind sensor | Ultrasonic or thermal, two axes, resolving 0.05 m/s, on a mast clear of the chassis |
| Source | 20 mL of ethanol or isopropanol in a shallow dish with a lid; a desk fan behind it |
| Lane | About 5 m by 3 m of clear floor, marked every 0.5 m, with a circle of radius 0.3 m around the dish |
| Tee | Equal tubes from one tee to both inlets |
| One clock | Units, wind and position on one time base ([stage B6](b6-base-electronics.md)) |

## Steps

1. **Mount.** Fix the boom across the robot. Facing upwind, the inlets sit side by side; turned a quarter turn, one is 0.40 m downwind of the other.
2. **Match the lags.** Join both inlets to the tee and switch from clean air to solvent headspace. Fit each record with a delay followed by the film response of [stage B2](b2-electrode-and-film.md). If the half-rise times differ by more than 0.2 s, filter each unit's record with the other's fitted response (below).
3. **Set the wind.** Open the dish in front of the fan. Aim for 0.3–0.5 m/s at 3 m. Log the wind for five minutes with the robot parked.
4. **Tandem test.** Park at 1, 2 and 3 m with the boom along the wind, four minutes each. For each record compute the *rising rate*: smooth over 0.5 s, differentiate, set falls to zero. Cross-correlate the two rising rates and read the lag at the peak.
5. **Abreast test.** Park at 2 m with the boom across the wind, on the plume axis and then 0.3 m to one side. Compare the two levels, then the two bout counts.
6. **Choose the speed.** With $$\tau = t_{90} \approx 2.5$$ s, pick $$v$$ so that the smear $$d = v\tau$$ is well under the plume's half-width: 0.05 m/s gives 0.13 m.
7. **Search.** Run the three-line rule of [Module 17](../modules/17-navigation-by-scent.md). A hit is a bout: the smoothed reading of either unit rising by more than five times its noise within one second. After a hit, drive 0.3 m upwind. Otherwise cast crosswind on legs that lengthen by 0.3 m at each turn, first toward the unit that was hit. Run ten trials from 3 m downwind on the axis and ten from 0.8 m to one side.
8. **Control.** Repeat ten trials with the dish capped.

Why does matching the lags work? If unit A records $$y_A = h_A \ast c$$ and the vapour reaches unit C a transit time $$\Delta$$ later, we have $$y_C = h_C \ast c(t-\Delta)$$. By filtering each record with the other unit's response, we obtain $$h_C \ast y_A$$ and $$h_A \ast y_C$$. Both have now passed through the same two filters and differ only by $$\Delta$$.

[![Three panels: step responses of three units, one slower; cross-correlation peaks at 1.0, 1.9 and, after matching, 1.0 seconds; lag estimates from short windows scattering in a patchy plume.](../assets/figures/b9-lag-matching.svg)](../assets/figures/b9-lag-matching.svg)

*Synthetic data. Unit C has a 1.5 µL film and a longer inlet tube. Unmatched, it puts the wind at 0.21 m/s instead of 0.40. Off the plume axis, wait for bouts, not for the clock.*

## Acceptance test

| Check | Pass |
| --- | --- |
| Lag match | Half-rise times on the common step within 0.2 s, as built or after matching |
| Transit time | Lag between the tandem units within 25 % of boom length divided by wind speed, at all three stations, from windows holding at least three bouts per unit |
| Search | Robot centre inside the 0.3 m circle within 10 minutes, in at least 9 of 10 trials from each start |
| Control | No arrival in 10 trials with the dish capped |

The thresholds are design values. Tighten them once you have measured your own plume.

## What to expect

**Transit time.** The inlets are 0.40 m apart and the wind is 0.40 m/s, so the downwind unit should lag by 1.0 s. A unit with a 1.5 µL film has $$t_{90} = 1.03\,L^2/D = 5.6$$ s against 2.5 s, and its correlation peak arrives 0.9 s late. Put that unit upwind instead and the lag shrinks to about 0.1 s: the wind appears ten times faster.

**Intermittency.** Off the axis, a fixed 10 s window often holds no bout, and its lag estimate is noise. Growing each window until both units have recorded three bouts restores the estimate, at the price of waiting 40 to 70 s for each one.

**Levels.** In the abreast test 0.3 m off the axis, the unit nearer the axis reads higher in 11 to 19 of 24 five-second windows across three synthetic runs. Its bout count over two minutes is higher in all three, though not by much. A side-by-side comparison can steer the first cast; it cannot replace the wind sensor.

**Search.** In the synthetic trials the bout rule at 0.05 m/s reaches the dish in 20 of 20 trials. At 0.30 m/s it also arrives, by a path 1.7 times longer from the on-axis start: in a steady wind of known direction, smear costs distance, not success. The level rule fails twice in 20. With the dish capped it still "finds" the dish 3 times in 20, because drift produces false hits and every false hit sends the robot upwind, where the dish is. That is why the control and the off-axis start are part of the test.

Ten successes in ten trials still allow a true success rate as low as 72 % (95 % Wilson bound, $$10/(10 + 1.96^2)$$).

[![Left: map of four robot paths from an off-axis start to a dish, two slow and two fast. Right: fraction of trials reaching the dish for five conditions with intervals.](../assets/figures/b9-search-trials.svg)](../assets/figures/b9-search-trials.svg)

*Synthetic data. A steady wind is the easy case; [Module 17](../modules/17-navigation-by-scent.md) lists what changes when it is not.*

## When it fails

| Symptom | Likely cause | Fix |
| --- | --- | --- |
| Lag wrong by the same amount at every station | The units respond differently: film dose, tube length or pump flow | Repeat the common step; match the lags; rebuild the odd unit |
| Lag scatters from window to window | Too few bouts in each window | Grow the window to three bouts; park nearer the axis |
| Both units rise together, with no lag | Electrical pickup or a supply dip, not vapour | Cap the dish; a signal that remains is not odour |
| Robot surges with the dish capped | A level threshold riding on baseline drift | Use bouts; re-zero while parked |
| Robot casts beside the plume and never enters | Wind direction wrong, or lane too narrow for the casts | Check the wind sensor with a thread on a stick; shorten the first leg |
| Readings never return to baseline | Vapour building up in the room | Cap the dish and ventilate between trials |

## Without a bench

- [`b9-common-step.csv`](../assets/data/build/b9-common-step.csv): one step to three units. Fit delay and $$L^2/D$$ for each. Which pair passes the lag check?
- [`b9-tandem.csv`](../assets/data/build/b9-tandem.csv): the parked robot at three stations. Find the lag for A with B and for A with C, apply lag matching to A and C, and compare fixed windows with bout-counted windows at station 3.
- [`b9-abreast.csv`](../assets/data/build/b9-abreast.csv): four runs with the boom across the wind. Compare levels and bout counts.
- [`b9-trials.csv`](../assets/data/build/b9-trials.csv) and [`b9-trajectories.csv`](../assets/data/build/b9-trajectories.csv): 100 search trials and their paths. Compute each condition's success rate with an interval, path length against speed, and explain the arrivals with the dish capped.

The generator is `tools/datasets/b9.py`; the reference analysis is in `tools/figures/part5a.py`.

> **Variants**
>
> - **Vision as a second sense.** A camera can propose candidate sources and confirm an arrival. Fusion is the subject of [Module 19](../modules/19-multimodal-fusion.md); this stage does not need it.
> - **Map instead of seek.** Drive a planned sweep and build a gas distribution map ([Module 17](../modules/17-navigation-by-scent.md)).
> - **Faster sensing.** With a thinner film, or metal-oxide sensors and onset detection, two inlets can give a bearing from onset order alone ([Drix & Schmuker 2021](https://doi.org/10.1021/acssensors.0c02006); [Module 16](../modules/16-olfaction-and-active-sampling.md)).
{: .variants-box}

> **Safety**
>
> Ethanol and isopropanol are flammable. Use no more than 20 mL, cap the dish between trials, and keep flames, heaters and sparking motors out of the lane. Stand the fan upwind of the dish so that vapour does not pass through its motor. Ventilate the room after each session. Charge the robot's battery attended. Keep people out of the lane while the robot moves.
{: .safety-box}
