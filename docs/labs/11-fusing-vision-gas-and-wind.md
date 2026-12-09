---
layout: course
title: "Fusing vision, gas and wind"
section: labs
kicker: "Lab 11 · goes with stage B9"
meta: "About 3 hours · needs Modules 17 and 19"
math: true
description: "Lab 11: fuse a camera's candidate sources with gas readings and wind, and measure what each cue adds when another is missing, wrong or late."
---

**Question.** A camera proposes where a source could be, a gas reading says that vapour was here, and the wind says where it came from. What does each add to a belief about the source, and what happens when one of them is missing, wrong or late?

> **Path A · ODK application · O6–O7 · gas, vision and model comparison**
>
> Use one ODK with separately logged camera, pose and wind data, if available. Document each clock and its uncertainty before joining records; keep unmatched observations missing. Compare gas-only, vision-only and combined decisions on held-out trials. For OVLM, record the interface, model version when available, inputs, prompt and output; use the app's edge model or an explicitly chosen cloud endpoint with a key. Cloud requests send their inputs off the device. Do not assume a response contains calibrated source probabilities or the grid fields used by this notebook. **Hand in:** the ablation, latency and failure cases. See [O6](../odk-track.md#o6) and [O7](../odk-track.md#o7).
{: .odk-box}

[![Top: four maps of the belief about the source position on a 5 m by 3 m lane: the prior from the camera, then after each of three crosswind passes. Bottom: the probability on the true cell against the number of readings, with the hits marked.](../assets/figures/lab11-belief-sweep.svg)](../assets/figures/lab11-belief-sweep.svg)

*Synthetic data. The camera alone puts 0.27 on the true cell. Three passes of gas and wind raise it to 0.92, in jumps at the hits.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab11-fusing-vision-gas-and-wind.ipynb`](../assets/notebooks/lab11-fusing-vision-gas-and-wind.ipynb). It uses numpy, pandas and matplotlib, generates its own data from fixed seeds and runs offline in seconds. The same code is in the repository as `tools/labs/lab11_fusing_vision_gas_and_wind.py`. {% include colab-badge.html notebook="lab11-fusing-vision-gas-and-wind.ipynb" %}
- [Module 19](../modules/19-multimodal-fusion.md), for the belief on a grid, the prior with its floor $$\epsilon$$ and the hit model.

Everything is synthetic. The lane, the camera's scores and every reading come from a toy model with invented parameters.

| Part | Model |
| --- | --- |
| Lane | 5 m by 3 m, as at stage B9, in cells of 0.25 m. A steady wind blows along it |
| Camera | Three objects, A, B and C, with scores 0.5, 0.3 and 0.2, and a floor $$\epsilon = 0.10$$ spread over all 240 cells |
| Gas | A hit or a miss at each of 85 readings on a three-pass sweep, drawn from the five-parameter model of Module 19 |
| Wind | The robot is told the mean direction. In each trial the true wind is a few degrees off (standard deviation 8°) |
| Estimate | The most probable cell. *Found* means within 0.3 m of the source |

The notebook uses the seed behind Module 19's figure, so its ablation prints the numbers shown there.

## Tasks

1. **One update, one trial.** Reproduce the module's worked example for a hit, then for a miss, then for the same hit counted twice. Run the update along one trial. *Hand in* the three posteriors and a plot of the probability on the true cell against reading number.
2. **Remove one sense at a time.** Run 400 trials with the source at one of the camera's objects. *Hand in* the share found, with its 95 % Wilson interval, for vision alone, gas alone, gas with wind, gas with vision and all three, and the last of these split by object.
3. **A wrong camera.** Put the source where the camera saw nothing. Compare no camera, a prior with the floor and a prior without it. Then sweep the floor from 0 to 1. *Hand in* the table, with how often the belief ends more than 90 % sure of a wrong cell, the plot, and the floor you would use if the camera misses one source in ten.
4. **A late reading.** Log each hit 0, 1, 2, 4 and 6 readings late, which is 0 to 0.75 m along the path, and pair it with the pose at which it was logged. Then repair the pairing. *Hand in* the share found before and after the repair, and the speed you would choose for stage B9 if the lag could not be corrected.

> **Did you know?**
>
> [![Three circles joined by arrows: smell, a carbon dioxide plume; sight, a visible shape; heat, close by. Smell switches on the search by sight, from far to near.](../assets/figures/fact-smell-switches-on-sight.svg){: .fact-art}](../assets/figures/fact-smell-switches-on-sight.svg)
>
> A mosquito fuses the same three kinds of cue in sequence. Detecting carbon dioxide makes it strongly attracted to visual features: the smell starts a visual search that brings it close enough to sense heat. Task 2 asks what your searcher loses when one of its senses is taken away.
>
> Source: [van Breugel et al. 2015](https://doi.org/10.1016/j.cub.2015.06.046), *Current Biology*.
> {: .fact-source}
{: .fact-box}

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** A hit moves B from 0.30 to 0.77. A miss at the same place moves it only to 0.23, and the hit counted twice gives 0.93. In the trial shown, the probability on the true cell climbs from 0.27 to 0.43 after the first pass, 0.70 after the second and 0.92 at the end. It moves in jumps: the six largest changes are all at hits, among them +0.47, +0.28 and one of −0.22, a hit at the edge of the lane that fits B poorly.

**Task 2.**

| Senses | Found | 95 % interval |
| --- | --- | --- |
| Vision alone | 50 % | 45 to 55 % |
| Gas alone | 0 % | 0 to 1 % |
| Gas and wind | 28 % | 24 to 32 % |
| Gas and vision | 70 % | 65 to 74 % |
| All three | 96 % | 94 to 98 % |

Vision helps gas more than wind does, yet neither pair comes near the three together: the wind supplies the bearing that chooses among the camera's candidates. With all three, the source is found in 99 % of trials when it is A, 95 % when it is B and 90 % when it is C. The less the camera favours the true source, the more the gas has to overturn.

**Task 3.**

| Prior | Found | Sure and wrong |
| --- | --- | --- |
| No camera | 23 % | 0 % |
| Camera, floor 0.10 | 16 % | 5 % |
| Camera, no floor | 0 % | 73 % |

Without a floor the belief can only choose among the camera's objects, and in 73 % of trials it ends more than 90 % sure of one of them. Wrong and certain is the dangerous outcome. The floor costs about one point when the camera is right (97 % at $$\epsilon = 0$$, 96 % at 0.1, 95 % at 0.3) and buys 8 to 18 points when it is wrong. With one miss in ten, overall success is 87 to 88 % for every floor from 0 to 0.3, a difference inside the noise of 400 trials. Choose the floor for what it does to certainty, not to the average. To set it on a real robot, measure the camera's miss rate on scenes like yours.

**Task 4.**

| Readings late | Displacement | Found | After repair |
| --- | --- | --- | --- |
| 0 | 0 m | 96 % | 96 % |
| 1 | 0.125 m | 95 % | 96 % |
| 2 | 0.25 m | 92 % | 96 % |
| 4 | 0.50 m | 78 % | 96 % |
| 6 | 0.75 m | 59 % | 96 % |

Half a cell costs one point; three cells cost 37. At 0.05 m/s the reference build's 2.5 s lag displaces a reading by 0.13 m, which the belief tolerates uncorrected. At 0.3 m/s it does not. Shifting the record back by the known lag restores every case, which is why stage B9 measures the lag.

[![Left: the share of trials found against the floor of the camera prior, when the source is an object the camera saw and when it is something the camera missed. Right: the share found against how late each hit is logged, as logged and after the pairing is repaired.](../assets/figures/lab11-wrong-and-late.svg)](../assets/figures/lab11-wrong-and-late.svg)

*Synthetic data. A floor of 0.10 costs one point when the camera is right and buys 16 when it is wrong. A hit logged 0.75 m late drops success from 96 to 59 %; pairing it with the right pose restores it.*

</details>

> **In the build**
>
> [Stage B9](../build/b9-two-units-on-a-mobile-base.md) logs two gas units, a wind sensor and position on one clock, and measures the lag that Task 4 corrects. It fuses them by a rule. To try the belief instead, export a lane session in the notebook's format: one row per reading, with position, wind direction and hit. A camera is a variant at that stage; its scores are the prior here.
{: .build-box}

## Going further

- **Semantics as the prior.** [Monroy et al. (2018)](https://doi.org/10.3390/s18124174) rank candidate objects from what the camera recognises and what the gas classifier reports. Replace the fixed scores with scores that depend on the kind of object and the gas detected.
- **Choose where to go.** Replace the fixed sweep with information-driven moves that use local gas and wind readings, as [Ojeda et al. (2021)](https://doi.org/10.1109/LRA.2021.3057290) do. The infotaxis-style searcher of [Lab 09](09-search-strategies.md) is a start.
- **A language model as the camera.** [Park et al. (2026)](https://doi.org/10.1109/LRA.2026.3746162) take the prior of a particle filter from a vision–language model. Compare a particle filter with the grid.
