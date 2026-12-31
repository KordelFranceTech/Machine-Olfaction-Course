---
layout: course
title: "Navigation by scent"
section: modules
kicker: "Module 17 · Part 5: olfaction for robots"
meta: "Graduate · about 5 hours · needs Modules 03, 14 and 16"
math: true
description: "Choose a search strategy, decide what to do when scent disappears, map a gas plume and evaluate a source declaration. Includes the interactive scent navigation atlas."
---

**After this module you can** split an odour search into its sub-tasks, choose a recovery strategy in the [scent navigation atlas](#scent-navigation-atlas), build a gas distribution map from point readings and judge a published localisation result.

> **Path A · Scentience ODK (recommended)**
>
> At [O6](../odk-track.md#o6), combine an ODK stream with an independently recorded robot pose. First use [Lab 09](../labs/09-search-strategies.md) to compare strategies in simulation; then choose a strategy supported by the sensors actually available. Wind-driven search needs wind information, and two-unit timing needs a second device and clock checks. Set speed from measured response and allowable spatial smear, and count failed trials as well as successful ones.
{: .odk-box}

> **Path B · Independent reference build**
>
> Stage B9 mounts two calibrated units on a slow ground robot in a fan-driven plume of a benign vapour. First compare arrival times at the two units and see when that comparison misleads. Then run surge-and-cast at a speed chosen from $$d = v\tau$$.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Why the gradient is not there

How would you program a robot to find a gas source if it could measure only the concentration at its present location? In still air, close to the source, the concentration rises smoothly as we approach it, and we can follow the gradient. Usually, however, the air is moving. This complicates matters in three respects.

- **Filaments.** Turbulence stretches the odour into thin strands separated by clean air ([Crimaldi & Koseff 2001](https://doi.org/10.1007/s003480000263); [Connor et al. 2018](https://doi.org/10.1007/s00348-018-2591-3)).
- **Intermittency.** At a fixed point the signal arrives as whiffs separated by blanks, and both vary widely in length ([Celani et al. 2014](https://doi.org/10.1103/PhysRevX.4.041015)).
- **A slow average.** The smooth, widening cone of textbook plume models exists only as an average over minutes ([Murlis et al. 1992](https://doi.org/10.1146/annurev.en.37.010192.002445)).

[![A synthetic meandering plume at one instant, its four-minute average, and the bursty concentration trace seen by a point sensor.](../assets/figures/nav-plume-instant-vs-mean.svg)](../assets/figures/nav-plume-instant-vs-mean.svg)

*Synthetic puff model. The sensor at the blue point reads nothing for almost half the time, and its peaks are several times the average.*

In following the steepest local rise in concentration, our robot may have navigated directly into the middle of a passing filament. What else can it infer from a measurement? Consider *whether* a whiff arrived, *how often* whiffs arrive, and *which way the wind was blowing* at the time. In wind-tunnel recordings, the frequency of sharp rises in a metal-oxide sensor's signal helped predict source distance ([Schmuker et al. 2016](https://doi.org/10.1016/j.snb.2016.05.098)).

## Three sub-tasks

Odour-source localisation is three problems in sequence ([Kowadlo & Russell 2008](https://doi.org/10.1177/0278364908095118)), and each fails in its own way.

[![Diagram of three sub-tasks, find the plume, track it, declare the source, with typical methods for each and mapping as an alternative.](../assets/figures/nav-task-diagram.svg)](../assets/figures/nav-task-diagram.svg)

| Sub-task | Typical failure | Usual cause |
| --- | --- | --- |
| Find the plume | Never makes contact | Search pattern runs along the wind instead of across it |
| Track it | Loses contact and wanders | Sensor too slow for the robot's speed |
| Declare the source | Circles, or stops early | No stopping rule |

**Alignment.** If I ask the robot to find what smells of burning, which combination of sensor readings should prompt it to act? We have to validate this translation of my request into a detection rule before evaluating the search ([Module 18](18-human-machine-alignment.md#two-readers-of-one-molecule)). A grounding model that associates a named smell with regions of an image ([Add a model](../odk.md#add-a-model)) gives us a prior for where to look. We still have to detect the odour.

## Scent navigation atlas

**The scent disappears. Should the robot turn?** Compare *Surge and cast* with *Surge and spiral*. Both start in the same place. Watch where each robot turns after the last whiff.

{% include scent-navigation.html %}

*The white arrow is the robot. The shading sketches drifting patches of odour. The line shows the detector reading, teal for contact and orange for a blank. The paths and readings are scripted. Only you can see the source.*
{: .figure-note}

**Start with the air and the sensors you have.**

- **A smooth gradient.** With two matched inlets, steer towards the stronger reading (*tropotaxis*). With one, scan and compare successive readings (*klinotaxis*). Either can lead to a passing pocket of odour ([Macedo et al. 2019](https://doi.org/10.3390/s19102231)).
- **Short whiffs in steady wind.** Surge upwind, then cast across the wind. If the wind bearing becomes unreliable, spiral out from the last contact. A drifting plume can escape that spiral ([Ojeda et al. 2020](https://doi.org/10.1145/3378184.3378220), simulation).
- **A strong reading beside a wall.** Gas can collect far from the emitter. Sample on both sides of an opening. The wall changes both the route and the airflow ([Gongora et al. 2023](https://doi.org/10.3390/s23125387)).

### What survives a blank?

A **blank** is an interval of valid readings below threshold. If the logger drops a packet or the detector is still recovering, mark the reading as missing or unreliable.

- **Surge and cast** remembers the last hit. A short blank leaves the heading unchanged. A longer one triggers a sweep.
- **Olfactory inertial odometry (OIO)** ties each hit to the robot's pose at sampling time. During a blank the robot can still estimate its motion. A separate rule chooses the next move ([France & Daescu 2025](https://arxiv.org/abs/2506.02373), preprint).
- **Infotaxis** can learn from the blank itself. A source that would almost certainly have produced a hit here becomes less likely.

<details markdown="1">
<summary>Worked example · a blank and a lost packet</summary>

Suppose the source is equally likely to be at A or B. For one pass across a doorway, your model predicts an 80 % chance of a hit if the source is at A and 20 % if it is at B. A valid blank is four times as likely under B. Bayes' rule gives

$$ P(A\mid\text{blank}) = \frac{0.5(1-0.8)}{0.5(1-0.8)+0.5(1-0.2)} = 0.20. $$

If the logger lost the entire pass for a reason independent of the source, A stays at 50 %. Ten samples from the same gap can be highly correlated. Counting them as ten independent passes can make the robot overconfident ([Heinonen et al. 2025](https://doi.org/10.1103/9q6q-nlxc)).

</details>

> **Try it in Lab 09**
>
> After a hit, the robot travels another 0.30 m upwind. At 0.30 m/s it turns after one second. At 0.05 m/s it turns after six. [Change the surge distance](../labs/09-search-strategies.md#when-should-the-robot-turn) and see which of 60 synthetic searches end differently.
{: .learning-break}

## Strategies for tracking

| Family | Idea | Needs | Suits | Start with |
| --- | --- | --- | --- | --- |
| Gradient climbing | Move toward higher readings | A smooth field | Still air, close to the source | — |
| Reactive | Surge upwind on contact, cast crosswind on loss | Wind direction; a fast sensor | Steady wind, patchy plume | [Shigaki et al. 2018](https://doi.org/10.1109/LRA.2017.2730361); [Baker et al. 2018](https://doi.org/10.1523/JNEUROSCI.1668-18.2018) |
| Probabilistic | Keep a belief map of the source; move to learn most | A plume model; computation | Sparse hits | [Vergassola et al. 2007](https://doi.org/10.1038/nature05464); [Wiedemann et al. 2019](https://doi.org/10.1016/j.robot.2019.03.014) |
| Learned | Train a policy or predictor in simulation | A simulator that matches the site | Conditions seen in training | [Singh et al. 2023](https://doi.org/10.1038/s42256-022-00599-w); [Rigolli et al. 2022](https://doi.org/10.7554/eLife.72196) |

The [Olfactory Navigation Field Guide](../olfactory-navigation-field-guide.md) animates each method and compares its computational cost, memory requirements, and response to a blank.

**Reactive.** The moth's rule fits in three lines:

```text
if reading > threshold:        last_hit = now
if now - last_hit < T_surge:   move upwind
else:                          move crosswind, reversing after ever-longer legs
```

[![Trajectories of two search rules in one synthetic plume: surge-and-cast reaches the source, compare-and-turn wanders.](../assets/figures/nav-search-strategies.svg)](../assets/figures/nav-search-strategies.svg)

*One synthetic experiment, not a benchmark. Surge-and-cast was given the wind direction, and the mean wind was steady. Take either away and the result changes.*

**Probabilistic.** Infotaxis keeps a probability map $$P(\mathbf r_0)$$ of where the source could be and updates it after every hit or miss. It then moves to the neighbouring position $$\mathbf r_j$$ that most reduces the expected entropy $$S$$ of that map ([Vergassola et al. 2007](https://doi.org/10.1038/nature05464)):

$$ \overline{\Delta S}(\mathbf r \to \mathbf r_j) = P(\mathbf r_j)\,[-S] + \big[1 - P(\mathbf r_j)\big]\sum_k \rho_k(\mathbf r_j)\,\Delta S_k $$

The first term favours locations where we are likely to find the source. The second favours those where we expect to learn the most from our next observation, $$k$$ hits with probability $$\rho_k$$. We can thus navigate without computing a gradient.

**Learned.** Agents trained by reinforcement learning in simulated plumes rediscover surging and casting on their own ([Singh et al. 2023](https://doi.org/10.1038/s42256-022-00599-w)). What they learn depends, of course, on the assumptions we made in simulating the plume.

[![Observation updates a belief, a policy chooses movement and movement changes the next observation.](../assets/figures/m17-active-sensing-loop.svg)](../assets/figures/m17-active-sensing-loop.svg)

*The active sensing loop.*

## Map instead of seek

In a leak survey we often want to know how the gas is distributed throughout the site. Kernel DM+V estimates this distribution from readings $$r_i$$ at positions $$\mathbf x_i$$ ([Lilienthal et al. 2009](https://doi.org/10.1109/IROS.2009.5354304)). For each map cell $$k$$ we compute

$$ w_{ik} = \exp\!\left(-\frac{\lVert \mathbf x_i - \mathbf x_k \rVert^2}{2\sigma^2}\right), \qquad \Omega_k = \sum_i w_{ik}, \qquad \alpha_k = 1 - e^{-\Omega_k^2/\sigma_\Omega^2} $$

$$ \hat r_k = \alpha_k\,\frac{\sum_i w_{ik}\,r_i}{\Omega_k} + (1-\alpha_k)\,\bar r $$

The kernel width $$\sigma$$ determines how far from the robot a reading influences our estimate, and $$\sigma_\Omega$$ how much nearby data we require. Where the robot has yet to sample, the confidence $$\alpha_k$$ falls to zero and our estimate reverts to the prior, here the overall mean $$\bar r$$. We have omitted the kernel's normalising constant. [Hernandez Bennetts et al. (2014)](https://doi.org/10.3390/s140917331) give an open-access formulation of the equations. Repeating the calculation with squared residuals gives us a map of the *variance*.

[![Four panels: reference time-averaged plume, readings along one sweep, the kernel mean map and the kernel variance map.](../assets/figures/nav-gas-distribution-map.svg)](../assets/figures/nav-gas-distribution-map.svg)

*Synthetic data. One sweep through a meandering plume gives a patchy mean map. The variance map peaks at the source, because that is where readings fluctuate most.*

Mapping has been combined with gas discrimination for emergency response ([Fan et al. 2019](https://doi.org/10.3390/s19030685)). For open sites such as landfills, [Hernandez Bennetts et al. (2012)](https://doi.org/10.3389/fneng.2011.00020) argue that it is a more dependable choice than a bio-inspired search.

<details markdown="1">
<summary>Research comparison: navigation, transfer and stopping</summary>

Kordel Kade France and collaborators connect three questions that a deployed searcher must answer:

| Question | Reading | Compare in your experiment |
| --- | --- | --- |
| How does scent inform motion? | [France & Daescu (2025), *Olfactory Inertial Odometry*](https://arxiv.org/abs/2506.02373), preprint | What the reported robot-arm setting establishes, and what would require a mobile field test |
| Does the policy transfer? | [France, Daescu, Khan & Peddi (2026), *Chasing Ghosts*](https://doi.org/10.3390/s26092849), *Sensors* | Compare simulation and indoor quadrotor trials separately. What does vision add under matched conditions? |
| When should search stop? | [France (2026), *The German Tank Problem & Navigating by Scent*](https://arxiv.org/abs/2610.34583), preprint | Assumptions behind the proposed bound; empirical false declarations and timeouts |

Compare each study with the search baselines above. A source declaration needs its own evidence, even when the path looks plausible.

</details>

> **Case study · Gas-leak localisation**
>
> A robot or drone must find a leak, or map the gas, before anyone walks in. The plume is intermittent, rotors stir the air, and a slow sensor smears the map by $$d = v\tau$$. [Read the case](../applications.md#leak-localisation): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

## The platform changes the problem

| Platform | Gains | Costs | Example |
| --- | --- | --- | --- |
| Ground robot | Carries an anemometer and larger sensors | Slow; samples one height | [Lilienthal & Duckett 2004](https://doi.org/10.1016/j.robot.2004.05.002) |
| Nano-drone | Reaches any point in three dimensions | Rotors stir the air it samples; payload of a few grams | [Burgués et al. 2019](https://doi.org/10.3390/s19030478) |
| Quadrotor with optional vision | Uses a camera to help decide when to stop searching by scent | Onboard computing limits how fast the vision model can run | [France et al. 2026, *Chasing Ghosts*](https://doi.org/10.3390/s26092849) |
| Drone swarm | Several readings at once | Coordination and collision avoidance on tiny processors | [Duisterhof et al. 2021](https://doi.org/10.1109/IROS51168.2021.9636217) |
| Bio-hybrid | A moth antenna as the sensor: fast and sensitive | Lives for hours | [Anderson et al. 2020](https://doi.org/10.1088/1748-3190/abbd81) |

A drone can also estimate the wind from its own attitude, without an anemometer ([Neumann et al. 2012](https://doi.org/10.1109/MRA.2012.2184671)).

> **Did you know?**
>
> [![A wavy band marks a scent trail; two dots, one on each edge of it, mark the two nostrils, about 3.5 cm apart.](../assets/figures/fact-two-nostrils.svg){: .fact-art}](../assets/figures/fact-two-nostrils.svg)
>
> People can follow a scent trail, improve with practice, and track better with two nostrils than with one; the two nostrils sample air about 3.5 cm apart. Stage B9 asks the same of a robot: what does a second inlet add?
>
> Source: [Porter et al. 2007](https://doi.org/10.1038/nn1819), *Nature Neuroscience*.
> {: .fact-source}
{: .fact-box}

## The sensor sets the speed limit

A sensor with response time $$\tau$$ on a robot moving at speed $$v$$ smears the plume over a distance

$$ d = v\,\tau $$

**Worked example.** The reference build's 27 µm film has $$t_{90} \approx 2.5$$ s for a vapour with $$D = 3\times10^{-10}$$ m²/s (stage B2). At 0.3 m/s the robot travels 0.75 m in that time, more than the width of a filament a few metres from the source. Two whiffs merge into one and the robot infers it is still in the plume after leaving it.

We can slow the robot down or, since $$\tau \propto L^2$$, speed up the sensor by thinning the film. We can also recover the timing of whiffs in software by detecting onsets in the derivative of the signal ([Schmuker et al. 2016](https://doi.org/10.1016/j.snb.2016.05.098), [Drix & Schmuker 2021](https://doi.org/10.1021/acssensors.0c02006)).

[![Top: two filaments of vapour, each 0.1 m wide, along a robot path. Bottom: the reading of a sensor that needs 2.5 s to reach 90 percent, at two speeds. At 0.05 m/s there are two separate peaks; at 0.3 m/s they run together and the reading lasts 0.75 m past the plume.](../assets/figures/m17-smear.svg)](../assets/figures/m17-smear.svg)

*Synthetic data. Two invented filaments read through the first-order film model of [Module 14](14-signal-processing-and-features.md), with $$t_{90} = 2.5$$ s. Driving six times slower separates them, and the robot no longer reads contact after it has left.*


> **Variants**
>
> - **Three dimensions.** Repeat the search with a drone and account for rotor wash.
> - **Wind as a second sense.** Use local wind readings in the belief update ([Ojeda et al. 2021](https://doi.org/10.1109/LRA.2021.3057290)).
> - **Several robots.** Share one belief map across a team ([Wiedemann et al. 2019](https://doi.org/10.1016/j.robot.2019.03.014)).
> - **Simulation first.** Test in [GADEN](https://doi.org/10.3390/s17071479) or [GSL-Bench](https://doi.org/10.1109/ICRA57147.2024.10610755), or replay a [measured plume](https://doi.org/10.5061/dryad.g27mq71).
{: .variants-box}

> **How to read a claim**
>
> Five questions for any localisation paper. What were the wind and obstacles? How far away, and inside or outside the plume, did the robot start? What counted as success, and who declared it? How many trials, against which baseline, including a plain sweep? How does the sensor's response time compare with the robot's speed? For simulation results, add a sixth: what evidence shows the simulator matches a real site?
{: .claim-box}

## Check yourself

1. A robot moves at 0.5 m/s with a sensor whose response time is 4 s. The plume is 0.5 m wide. What goes wrong, and what are two fixes?

   <details markdown="1"><summary>Answer</summary>

   Smear is $$0.5 \times 4 = 2$$ m, four plume widths. The robot registers contact long after leaving the plume and surges in clean air. Slow to about 0.1 m/s, or shorten the response time; a film half as thick is four times faster.
   </details>

2. Why does the variance map peak near the source?

   <details markdown="1"><summary>Answer</summary>

   Near the source filaments are narrow and concentrated, so a reading is either very high or zero. Far downwind mixing has evened the concentration out and readings vary less.
   </details>

3. Compare-and-turn reached the source in 8 % of runs. Name a setting in which it would beat surge-and-cast.

   <details markdown="1"><summary>Answer</summary>

   Still air within centimetres of the source, where transport is by diffusion, the field is smooth and there is no wind direction to surge along.
   </details>

4. The robot loses contact near a wall. Would a map that keeps its wheels out of the wall also make the source estimate trustworthy?

   <details markdown="1"><summary>Answer</summary>

   Only if the observation model also accounts for how the wall diverts the plume. A planner can route perfectly around a partition while the estimator wrongly predicts hits through it. Test the prediction on both sides of the opening.
   </details>

> **Key papers**
>
> - Kowadlo & Russell (2008), [Robot odor localization: a taxonomy and survey](https://doi.org/10.1177/0278364908095118), *Int. J. Robot. Res.* 27, 869–894.
> - Vergassola, Villermaux & Shraiman (2007), ['Infotaxis' as a strategy for searching without gradients](https://doi.org/10.1038/nature05464), *Nature* 445, 406–409.
> - Lilienthal, Reggente, Trincavelli, Blanco & Gonzalez (2009), [A statistical approach to gas distribution modelling with mobile robots: the Kernel DM+V algorithm](https://doi.org/10.1109/IROS.2009.5354304), *IROS 2009*, 570–576.
> - Baker et al. (2018), [Algorithms for olfactory search across species](https://doi.org/10.1523/JNEUROSCI.1668-18.2018), *J. Neurosci.* 38, 9383–9389.
> - Burgués, Hernández, Lilienthal & Marco (2019), [Smelling nano aerial vehicle for gas source localization and mapping](https://doi.org/10.3390/s19030478), *Sensors* 19, 478.
> - Duisterhof, Li, Burgués, Reddi & de Croon (2021), [Sniffy Bug: a fully autonomous swarm of gas-seeking nano quadcopters in cluttered environments](https://doi.org/10.1109/IROS51168.2021.9636217), *IROS 2021*, 9099–9106.
> - Francis, Li, Griffiths & Sienz (2022), [Gas source localization and mapping with mobile robots: a review](https://doi.org/10.1002/rob.22109), *J. Field Robot.* 39, 1341–1373.
> - Singh, van Breugel, Rao & Brunton (2023), [Emergent behaviour and neural dynamics in artificial agents tracking odour plumes](https://doi.org/10.1038/s42256-022-00599-w), *Nat. Mach. Intell.* 5, 58–70.
> - France, Daescu, Khan & Peddi (2026), [Chasing Ghosts: A Simulation-to-Real Olfactory Navigation Stack with Optional Vision Augmentation](https://doi.org/10.3390/s26092849), *Sensors* 26, 2849.
{: #key-papers .key-papers}
