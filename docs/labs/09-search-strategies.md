---
layout: course
title: "Search strategies"
section: labs
kicker: "Lab 09 · goes with stage B9"
meta: "About 3 hours · needs Modules 16 and 17"
math: true
description: "Lab 9: compare three odour-source search rules in the same plume: which reach the source, at what cost in distance, and how fast the robot may drive."
---

**Question.** Three rules search the same plume with the same sensor. Which of them reach the source, at what cost in distance, and how fast may the robot drive before the sensor's response time undoes the search?

> **Path A · ODK application · O6 · from simulation to a robot**
>
> After the simulation, integrate one ODK on a slow mobile base using a documented interface. Audit time alignment with pose, measure end-to-end response under a supervised test, and choose speed from the resulting delay budget. Keep commanded pose, measured pose and chemical measurements distinct. **Hand in:** repeated trial outcomes and a Wilson interval, with simulation and physical trials labelled separately. The [ODK track](../odk-track.md#o6) links the Isaac Sim/Isaac Lab route; success in a simulator does not establish physical plume navigation.
{: .odk-box}

[![Left: the paths of three search rules in one trial, from a start 7.5 m downwind of the source. Right: the share of sixty trials in which each rule reaches the source, with 95 % Wilson intervals.](../assets/figures/lab09-three-searchers.svg)](../assets/figures/lab09-three-searchers.svg)

*Synthetic data. With a fast sensor, surge–cast and the infotaxis-style searcher arrive in all sixty trials; compare-and-turn arrives in two.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab09-search-strategies.ipynb`](../assets/notebooks/lab09-search-strategies.ipynb). It uses numpy, scipy, pandas and matplotlib, generates its own data from fixed seeds and runs offline in under a minute. The same code is in the repository as `tools/labs/lab09_search_strategies.py`. {% include colab-badge.html notebook="lab09-search-strategies.ipynb" %}
- [Module 17](../modules/17-navigation-by-scent.md), for the three sub-tasks of a search and the smear $$d = v\tau$$.
- In the [scent navigation atlas](../modules/17-navigation-by-scent.md#scent-navigation-atlas), step through *Surge and cast* and *Infotaxis*. Predict how each will respond to a long interval below threshold.

Everything in the notebook is synthetic: a toy plume, a toy sensor and point robots. No result is a measurement.

| Part | Model |
| --- | --- |
| Plume | The puff model of Module 17 in a steady 0.5 m/s wind, one independent plume per trial |
| Sensor | A first-order lag with 90 % response time $$\tau$$, plus noise. A *hit* is a reading above a threshold |
| Trial | Start 7.5 m downwind, up to 1.5 m off the axis. Success is coming within 0.25 m of the source before driving 40 m |
| Compare-and-turn | Keep the heading while the reading rises; otherwise turn at random |
| Surge–cast | After a hit drive 0.3 m upwind; otherwise cast crosswind on lengthening legs |
| Infotaxis-style | Keep a probability map of the source on a 0.5 m grid, update it by Bayes' rule, and step where the expected entropy is lowest ([Vergassola et al. 2007](https://doi.org/10.1038/nature05464)) |

The second and third searchers are told the wind direction. The third is also handed a hit-probability model fitted to the simulator, which no real robot gets.

## Tasks

1. **Compare.** Run the three searchers in the same plumes with $$\tau = 0.5$$ s at 0.3 m/s, for three seeds. *Hand in* a pooled table of success rate, its 95 % Wilson interval and median path length, and the fraction of compare-and-turn's readings that were below threshold.
2. **Lag and speed.** Sweep $$\tau$$ from 0.5 to 20 s and $$v$$ from 0.1 to 0.6 m/s for surge–cast, then for the infotaxis-style searcher. *Hand in* one plot of success against $$d = v\tau$$ for both, and the smear at which each falls below 90 %.
3. **Take a failure apart.** At $$\tau = 10$$ s and 0.3 m/s, sort each failed surge–cast trial: never made contact, lost the plume, or ended upwind of the source. Plot one failed path with its hits marked. Then change the hit rule from a level to an onset, a rise of more than 0.05 within one second, and repeat the sweep. *Hand in* the counts, the plot, the new success rates and path lengths, and one sentence on why the onset rule behaves differently.
4. **Decide.** The reference build's film has $$\tau \approx 2.5$$ s. *Hand in* a speed and a hit rule for stage B9, defended in three sentences with your numbers, and one thing the simulator leaves out that could change the choice.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** Over 180 trials each:

| Searcher | Reached | 95 % interval | Median path |
| --- | --- | --- | --- |
| Compare-and-turn | 2 of 180 | 0.3–4 % | — |
| Surge–cast | 180 of 180 | 98–100 % | 11.3 m |
| Infotaxis-style | 179 of 180 | 97–100 % | 10.5 m |

The straight line is 7.5 m. The infotaxis-style path is shorter in every seed, by 0.5 to 0.8 m, which is about the spread between seeds: not enough to call a winner. About 70 % of compare-and-turn's readings are blanks, so most of its comparisons set noise against noise.

**Task 2.** With the level rule, surge–cast arrives in every trial up to $$d = 0.5$$ m, in 85 % at 1 m, in about half at 3 m and in about a third from 6 m on. Points from the three speeds fall on one curve within their intervals: the product matters, not either factor. The infotaxis-style searcher stays above 90 % up to $$d = 3$$ m, but its median path doubles, from 10 m to about 21 m. Lag costs one searcher success and the other distance.

**Task 3.** Of 60 trials, 35 arrive and 25 end upwind of the source. None lost the plume and none failed to find it. The picture shows why: the reading is still above threshold when the robot passes the source, about 0.4 m to one side, so it never casts. A lagged reading that has climbed to $$y$$ needs a time $$\tau\log_{10}(y/\text{threshold})$$ to fall back, which is $$1.7\,\tau$$ for a peak 50 times the threshold. The blind distance is nearer $$1.7\,v\tau$$ than $$v\tau$$, and it moves with the threshold.

The onset rule arrives in all 60 trials, and in every trial of the sweep. Its median path is 6 to 43 % longer than that of the level rule's successful runs. A rise happens only while the inlet is entering a filament, so an onset marks where the plume is. A level marks where it was.

[![Left: the share of surge–cast trials that reach the source against the smear, speed times response time, for three speeds. Right: one failed trial, as a path with its hits marked and as the reading against position.](../assets/figures/lab09-smear.svg)](../assets/figures/lab09-smear.svg)

*Synthetic data. Success depends on the product of speed and response time, and falls once it passes about 0.5 m. In the failure shown, the reading is still 16 times the threshold as the robot passes the source, so it never casts.*

**Task 4.** At $$\tau = 2.5$$ s the level rule arrives in 40 of 40 trials at 0.05 m/s ($$d = 0.13$$ m) and in 38 of 40 at 0.3 m/s ($$d = 0.75$$ m, the top of the fall in Task 2). The onset rule arrives in 40 of 40 at both speeds. At 0.3 m/s its path is 13.6 m against 9.0 m, and the trial takes 45 s against 179 s. A defensible choice is the onset rule at 0.05 m/s for the acceptance test, with the speed raised only after the control trials pass. The simulator leaves out baseline drift, a wind that shifts, obstacles, and the dead time of the inlet and film.

</details>

> **In the build**
>
> [Stage B9](../build/b9-two-units-on-a-mobile-base.md) drives at 0.05 m/s and counts a hit only when a reading rises. This lab is the argument for both choices. The stage's own synthetic trials, [`b9-trials.csv`](../assets/data/build/b9-trials.csv), add what this simulator leaves out: baseline drift and a control with the source capped.
{: .build-box}

## When should the robot turn?

In the [surge-and-cast animation](../modules/17-navigation-by-scent.md#scent-navigation-atlas), the robot holds its heading through a short blank. The notebook sets that surge in metres. Slowing down reduces sensor smear but also gives the robot more time to catch another whiff before turning. Can you change one effect without changing the other?

<details markdown="1">
<summary>Optional experiment · change just the surge distance</summary>

In the notebook, run through section 4 with the original level detector. Add this cell. Each distance gets the same 60 synthetic plumes and starts. Predict which failures a shorter surge might prevent.

```python
trials = {}
for distance in (0.15, 0.30, 0.60):
    trials[distance] = run_trials(SurgeCast(surge=distance), n=60,
                                  seed=2, speed=0.3, t90=2.5)
    print(distance, summarise(trials[distance]))

short, long = trials[0.15], trials[0.60]
print(pd.crosstab(short.found, long.found,
                  rownames=["Short surge"], colnames=["Long surge"]))
```

</details>

<details markdown="1">
<summary>Check the 60 paired trials</summary>

| Surge | Reached within budget | 95 % Wilson interval | Median path among successes |
| --- | --- | --- | --- |
| 0.15 m | 56 of 60 | 84–97 % | 10.245 m |
| 0.30 m | 54 of 60 | 80–95 % | 10.140 m |
| 0.60 m | 53 of 60 | 78–94 % | 10.950 m |

The shortest and longest surges both succeeded on 51 starts. Five starts favoured the shorter surge and two favoured the longer. Both failed twice. Only seven pairs separate the rules on success. The path medians also cover different sets of starts. Repeat with fresh seeds before choosing a setting.

**Who called it a success?** The evaluator knows when the robot gets within 0.25 m of the source. A robot in a new room has no such answer key. Propose a stopping rule based on observations it can make, then describe how you would test for false declarations with the source absent.

</details>

## Going further

- **A recorded plume.** Replace `PuffPlumes.conc` with a look-up in laser-induced fluorescence frames of a plume in air ([Dryad](https://doi.org/10.5061/dryad.g27mq71)). Does the level rule fail at the same smear?
- **A dispersion simulator.** Run the same searchers among walls and furniture in [GADEN](https://doi.org/10.3390/s17071479), or score them with [GSL-Bench](https://doi.org/10.1109/ICRA57147.2024.10610755).
- **A wrong model.** Give the infotaxis-style searcher a wind direction that is 20° off and repeat Task 1.
