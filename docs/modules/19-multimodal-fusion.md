---
layout: course
title: "Multimodal fusion"
section: modules
kicker: "Module 19 · Part 5: olfaction for robots"
meta: "Graduate · about 5 hours · needs Modules 16 and 17"
math: true
description: "Learn to say what wind, vision and position each add to a gas reading, write a Bayesian update of a source-location belief that uses all of them, work one step by hand, and design a test…"
---

**After this module you can** say what wind, vision and position each add to a gas reading, write a Bayesian update of a source-location belief that uses all of them, work one step by hand, and design a test that shows whether fusion helped.

> **Path A · Scentience ODK (recommended)**
>
> At [O6](../odk-track.md#o6), combine the ODK with separately measured pose, wind or images as available, retaining the source and clock of every input. Multiple devices need identity, clock-offset and lag checks before their records can be aligned. At [O7](../odk-track.md#o7), compare a documented OVLM workflow with gas-only and vision-only baselines on the same held-out cases. Record whether inference was on the app’s edge model or the optional cloud service; use only outputs the selected interface actually returns.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B9](../build/b9-two-units-on-a-mobile-base.md) already carries three senses on one clock: two gas units, a wind sensor and logged position. It fuses them with a rule, surge upwind after a bout, and measures the lag that a belief update needs. A camera is a variant there. [Lab 11](../labs/11-fusing-vision-gas-and-wind.md) builds the grid belief on synthetic lane data, adds a camera prior and runs the ablation.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Gas alone is weak evidence

When a robot registers a whiff, it has learned that vapour reached its sensor some time ago. What else does it need to know to find the source?

- **Continuity.** A plume arrives in whiffs, and a point sensor reads nothing much of the time ([Module 17](17-navigation-by-scent.md)).
- **Timeliness.** The vapour left the source a transit time ago, and the film adds about 2.5 s of its own.
- **Bearing.** One number does not say where the vapour came from.

[![Three panels: a minute of vapour at one point as a few short whiffs; a reading that arrives a transit time plus about 2.5 s after the vapour left its source; and a single hit with question marks in every direction.](../assets/figures/m19-what-gas-lacks.svg)](../assets/figures/m19-what-gas-lacks.svg)

*Synthetic data. The three gaps in a gas reading: blanks between whiffs, a delay of transit plus film (the 4 s transit is an example), and no direction.*

Consider what we can infer by combining this reading with the robot's other observations.

| Sense | Adds | Cannot | Shown by |
| --- | --- | --- | --- |
| Wind | A bearing: the source is upwind of a hit | Say how far; indoors, flow bends round obstacles | A drone estimating wind from its own flight controller ([Neumann et al. 2012](https://doi.org/10.1109/MRA.2012.2184671)) |
| Vision | Candidate sources, seen from metres away | Say which candidate is emitting | A robot searching by camera and gas sensor together ([Ishida et al. 2006](https://doi.org/10.1007/s10514-006-7100-5)) |
| Semantics | Which kinds of object emit which gas | Allow for the unusual source | Recognised objects and classified gases in one Bayesian ranking of candidates ([Monroy et al. 2018](https://doi.org/10.3390/s18124174); [2019](https://doi.org/10.3390/s19163488)) |
| Position | A place for every reading | Anything alone | Every map in [Module 17](17-navigation-by-scent.md) |
| A second gas unit | Arrival order along the wind; a check on false hits | Replace the wind sensor | [Stage B9](../build/b9-two-units-on-a-mobile-base.md) |

On a real robot among obstacles, switching between vision-led and odour-led behaviour cut mean search time by 54 % against vision alone and 30 % against olfaction alone ([Hassan et al. 2024](https://doi.org/10.3390/s24072309)).

## What insects do

Insects fuse the same senses.

- **Fruit flies** in free flight turn upwind about 190 ms after entering a plume, using vision to find the wind direction. About 450 ms after losing it they cast, holding a crosswind heading by vision. After an attractive odour they are drawn to small visual features ([van Breugel & Dickinson 2014](https://doi.org/10.1016/j.cub.2013.12.023)).
- **Mosquitoes** that detect carbon dioxide become strongly attracted to visual features, which brings them close enough to sense heat. The responses are controlled independently and linked only by the layout of the world ([van Breugel et al. 2015](https://doi.org/10.1016/j.cub.2015.06.046)).
- **Silkmoths** in virtual reality found the source most often when odour, wind and vision were all supplied correctly. When the wind disagreed with the odour, success fell and the moths moved more cautiously ([Yamada et al. 2021](https://doi.org/10.7554/eLife.72001)). A robot given that rule, fast when odour and wind agree and slow when they do not, beat earlier moth-inspired rules in three environments ([Shigaki et al. 2023](https://doi.org/10.3390/s23031475)).

For a robot, as for an insect, a smell can determine which visual features merit attention. Even disagreement between senses gives us information on which to act. In this instance it prompts the robot to slow down.

[![Block diagram: camera, two gas units, wind sensor and odometry each feed one belief update on a grid, then a planner; the robot moves and all senses read again.](../assets/figures/m19-fusion-architecture.svg)](../assets/figures/m19-fusion-architecture.svg)

## One formalism: a belief on a grid

Divide the floor into $$N$$ cells. The belief $$b_t(k)$$ is the probability that the source is in cell $$k$$, given everything sensed up to step $$t$$, as in infotaxis ([Vergassola et al. 2007](https://doi.org/10.1038/nature05464)). Each sense enters in one place.

**Prior, from the camera.** Let $$q_o$$ be the probability that object $$o$$, seen in cell $$k_o$$, is the source: detector confidence times how plausibly that kind of object emits the gas, normalised over objects. Keep a floor $$\epsilon$$ for sources the camera missed:

$$ b_0(k) = \frac{\epsilon}{N} + (1-\epsilon)\sum_o q_o\,[k = k_o] $$

**Likelihood, from gas and wind.** A reading $$z_t$$ is a hit (a bout, as in stage B9) or a miss. If the source were in cell $$k$$, with the robot a distance $$d$$ downwind of it and $$c$$ to the side, a simple model of the chance of a hit is

$$ P(z_t = 1 \mid k) = p_f + (p_0 - p_f)\,e^{-d/\lambda}\exp\!\left(-\frac{c^2}{2(\sigma_0 + \beta d)^2}\right) \quad \text{for } d > 0 $$

and $$p_f$$, the false-hit rate, for $$d \le 0$$. The examples below use $$p_f = 0.02$$, $$p_0 = 0.60$$, $$\lambda = 4$$ m, $$\sigma_0 = 0.15$$ m and $$\beta = 0.15$$. These are design values to confirm by measurement; fit them to the parked-robot records of stage B9.

**Movement, from odometry.** Since the source is stationary, its location requires no prediction step. The robot, however, moves. Its pose $$\mathbf x_t$$ determines $$d$$ and $$c$$. If we are uncertain of that pose, we average the likelihood over possible poses, giving $$P(z_t \mid k) = \sum_{\mathbf x} P(z_t \mid k, \mathbf x)\,P(\mathbf x_t = \mathbf x)$$.

**Update.**

$$ b_t(k) = \frac{P(z_t \mid k)\,b_{t-1}(k)}{\sum_j P(z_t \mid j)\,b_{t-1}(j)} $$

In logarithms each reading adds one term per cell. The sum is valid only if the readings are independent given the source.

**Worked example.** The camera sees three objects. The robot records a hit. A lies downwind of the robot, so its likelihood is $$p_f$$. B is 2.25 m straight upwind: $$0.02 + 0.58\,e^{-2.25/4} = 0.35$$. C is 2.0 m upwind and 0.75 m to the side: 0.11.

| | A | B | C | Sum |
| --- | --- | --- | --- | --- |
| Prior | 0.5 | 0.3 | 0.2 | 1 |
| Likelihood of the hit | 0.02 | 0.35 | 0.11 | |
| Product | 0.010 | 0.105 | 0.022 | 0.137 |
| Posterior | 0.07 | 0.77 | 0.16 | 1 |

A single hit raised the probability that B was the source from 0.30 to 0.77. Why would a miss there have lowered it only to 0.23? Even in the plume, most readings are misses.

[![Three maps of a lane: the camera's prior on three objects, the chance of a hit for each possible source cell, and the posterior after one hit.](../assets/figures/m19-bayes-step.svg)](../assets/figures/m19-bayes-step.svg)

*Synthetic data. The same hit on the full grid with $$\epsilon = 0.1$$. B ends at 0.72, and 0.07 sits on empty cells upwind of the robot, where an unseen source could be.*

## Where fusion fails

| Failure | What happens | Guard |
| --- | --- | --- |
| Correlated readings counted as independent | One whiff sampled ten times a second, or seen by both units, is one event. Counted twice, the hit above puts B at 0.93, not 0.77 | One update per bout; pool the two units first |
| Unmodelled lag | The reading is filed where it was logged, not where the vapour entered. The error is $$v\tau$$: 0.13 m at 0.05 m/s, but 0.75 m, three cells of 0.25 m, at 0.3 m/s | Shift gas records by the lag measured at stage B9 before pairing them with pose and wind |
| A confident wrong prior | A cell with prior zero stays at zero whatever the gas says | Keep the floor $$\epsilon$$; add candidates as they are seen ([Monroy et al. 2018](https://doi.org/10.3390/s18124174)) |
| Wind that is not the wind | The wind at the robot differs from the wind along the plume's path | Propagate local gas and wind estimates through the map's geometry, with no straight-plume model ([Ojeda et al. 2021](https://doi.org/10.1109/LRA.2021.3057290)) |

## Olfaction, vision and language

[France’s COLIP-2 (2026)](https://arxiv.org/abs/2607.17559) is a preprint and model card proposing a shared representation of molecular structure, sensor readings, images, and language. It gives us a way to ask how much more a machine can infer about a scene if it can smell. Its description is still a prediction. Chemical identity requires independent evidence.

On Path A we can ask this question of the documented Scentience OVLM interface in [O7](../odk-track.md#o7). Record the deployed model and inference mode, since we cannot infer from the paper which model version the app runs. To measure what olfaction contributes, hold out entire sessions and compare inputs individually and together, including cases where vision is misleading or absent.

The hosted grounding call in [Add a model](../odk.md#add-a-model) returns scored image regions for a molecule or a sensor window. That makes it a test bed for this module: treat its heat map as one more likelihood on the grid above, with a false-positive rate you measure on scenes where the source is absent.

> **Case study · Scene understanding for robots**
>
> A service robot sees a kitchen but not that the milk has turned. Smell can name the event, and vision can say which object is responsible. [Read the case](../applications.md#embodied-ai): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

## Testing fusion honestly

[![Gas and vision feed a frozen model, while independent reference evidence feeds the evaluator. Separate gas, vision and fusion comparisons share test sessions.](../assets/figures/m19-independent-evaluation.svg)](../assets/figures/m19-independent-evaluation.svg)

*Evaluating fusion against independent reference evidence.*

Does the robot perform better with its senses combined than it does with each sense alone? Repeat the same trials first with each input removed in turn, then with each supplying incorrect information in turn.

[![Left: a lane with three seen objects, one unseen source and a sweep path. Right: share of trials localised within 0.3 m for eight combinations of senses.](../assets/figures/m19-ablation.svg)](../assets/figures/m19-ablation.svg)

*Synthetic data. One toy lane, not a benchmark. Without wind, the likelihood is averaged over all wind directions.*

- **Every sense earns its place.** Gas with wind localises 28 % of sources, gas with vision 70 %, all three 96 %.
- **Gas without wind has no bearing.** It never localises the source, and does worse than the camera's best guess.
- **A wrong prior costs more than no prior.** When the camera has not seen the source, the fused robot succeeds in 16 % of trials and the robot with no camera in 23 %. Without the floor it never succeeds.


> **Variants**
>
> - **Particles instead of a grid.** A particle filter whose prior comes from a vision–language model ([Park et al. 2026](https://doi.org/10.1109/LRA.2026.3746162)).
> - **A language model as arbiter.** A multimodal model reads the camera image and the gas readings and picks the next behaviour ([a second paper by Hassan et al., 2024](https://doi.org/10.3390/s24247875)).
> - **Switching, no belief.** Change behaviour by rule: when odour and wind disagree ([Shigaki et al. 2023](https://doi.org/10.3390/s23031475)), or when a target comes into view ([Hassan et al. 2024](https://doi.org/10.3390/s24072309)).
{: .variants-box}

> **How to read a claim**
>
> Six questions for any fusion paper. Was each sense also run alone, on the same trials? Was the visual target made easy: a distinctive object in open view? Was the wind measured on the robot, or supplied? What happens when one sense is wrong or missing? How is the lag between gas and pose handled? How many trials, starts and rooms, real or simulated?
{: .claim-box}

## Check yourself

1. A camera gives two candidates, P at 0.8 and Q at 0.2. The robot records a hit whose likelihood is 0.05 if P is the source and 0.40 if Q is. What is the posterior?

   <details markdown="1"><summary>Answer</summary>

   Products are 0.04 and 0.08, so P is 0.33 and Q is 0.67. One hit overturns a four-to-one prior.
   </details>

2. A robot moves at 0.2 m/s and the total lag from inlet to logged reading is 3 s. Cells are 0.25 m. How far is each hit misplaced, and what are two fixes?

   <details markdown="1"><summary>Answer</summary>

   $$0.2 \times 3 = 0.6$$ m, or 2.4 cells, ahead of where the vapour entered. Shift the gas record back by 3 s before pairing it with pose, or slow to about 0.04 m/s so that the error is half a cell.
   </details>

3. With all three senses a robot reaches the source in 19 of 20 trials. With the camera removed it does so in 18 of 20. Did the camera help?

   <details markdown="1"><summary>Answer</summary>

   You cannot tell. The 95 % Wilson intervals, 76–99 % and 70–97 %, overlap almost entirely. Run more trials, use starts where the camera should matter, and add trials in which the camera is wrong.
   </details>

> **Key papers**
>
> - Ishida et al. (2006), [Mobile robot navigation using vision and olfaction to search for a gas/odor source](https://doi.org/10.1007/s10514-006-7100-5), *Auton. Robots* 20, 231–238.
> - Neumann et al. (2012), [Autonomous gas-sensitive microdrone: wind vector estimation and gas distribution mapping](https://doi.org/10.1109/MRA.2012.2184671), *IEEE Robot. Autom. Mag.* 19, 50–61.
> - van Breugel & Dickinson (2014), [Plume-tracking behavior of flying Drosophila emerges from a set of distinct sensory-motor reflexes](https://doi.org/10.1016/j.cub.2013.12.023), *Curr. Biol.* 24, 274–286.
> - Monroy et al. (2018), [A semantic-based gas source localization with a mobile robot combining vision and chemical sensing](https://doi.org/10.3390/s18124174), *Sensors* 18, 4174.
> - Ojeda, Monroy & Gonzalez-Jimenez (2021), [Information-driven gas source localization exploiting gas and wind local measurements for autonomous mobile robots](https://doi.org/10.1109/LRA.2021.3057290), *IEEE Robot. Autom. Lett.* 6, 1320–1326.
> - Yamada et al. (2021), [Multisensory-motor integration in olfactory navigation of silkmoth, Bombyx mori, using virtual reality system](https://doi.org/10.7554/eLife.72001), *eLife* 10, e72001.
> - Shigaki et al. (2023), [Robust moth-inspired algorithm for odor source localization using multimodal information](https://doi.org/10.3390/s23031475), *Sensors* 23, 1475.
> - Hassan, Wang & Mahmud (2024), [Robotic odor source localization via vision and olfaction fusion navigation algorithm](https://doi.org/10.3390/s24072309), *Sensors* 24, 2309.
> - France, K. K. (2026), [COLIP-2: Olfaction-Vision-Language Embeddings](https://arxiv.org/abs/2607.17559), preprint/model card.
{: .key-papers}
