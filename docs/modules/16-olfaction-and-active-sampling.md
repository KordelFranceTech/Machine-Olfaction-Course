---
layout: course
title: "Plumes and fast sensing"
section: modules
kicker: "Module 16 · Part 5: olfaction for robots"
meta: "Graduate · about 4 hours · needs Modules 03 and 14"
math: true
description: "Learn to describe what a turbulent plume delivers to one point in time, compute how much of it a sensor of given response time keeps, detect bouts in a slow record, and say what the…"
---

**After this module you can** describe what a turbulent plume delivers to one point in time, compute how much of it a sensor of given response time keeps, detect bouts in a slow record, and say what the reference build can and cannot learn from a plume.

> **Path A · Scentience ODK (recommended)**
>
> Start with the recorded or simulated plume analysis in [Lab 07](../labs/07-plume-and-timing.md). At [O6](../odk-track.md#o6), use an approved supervised plume setup only after measuring the ODK’s observed response and record timing. Compare bouts and contact fraction at stated locations. Separate the sampling interval from chemical response time, and report features the complete measurement system is too slow to resolve.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B9](../build/b9-two-units-on-a-mobile-base.md) puts two units on a robot. It matches their lags on a common step, compares arrival times with the inlets in line with the wind, uses bouts rather than levels as the contact signal, and sets the robot's speed from the film's response time. The diffusion coefficient behind every number here comes from the thickness series of [stage B2](../build/b2-electrode-and-film.md). [Lab 07](../labs/07-plume-and-timing.md) rehearses the timing analysis.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What a plume delivers

Even if we hold a sensor perfectly still downwind of a source, the vapour reaching it varies considerably. Turbulence draws the vapour into thin filaments separated by clean air. We record **whiffs**, intervals above a signal threshold, interspersed with **blanks**. Laser-induced fluorescence resolves this structure in space and time ([Crimaldi & Koseff 2001](https://doi.org/10.1007/s003480000263)), including in airborne odour plumes ([Connor et al. 2018](https://doi.org/10.1007/s00348-018-2591-3)).

| Quantity | Definition | Why it matters |
| --- | --- | --- |
| Intermittency $$\gamma$$ | Fraction of time above threshold | How often a reading says anything |
| Whiff duration | About $$w/U$$ for a filament of width $$w$$ in wind $$U$$ | The bandwidth a sensor needs |
| Blank duration | Time between whiffs | How long a searcher must wait |

A 2 cm filament in a 0.5 m/s wind passes in 40 ms. Whiffs and blanks both vary widely in length; [Celani et al. (2014)](https://doi.org/10.1103/PhysRevX.4.041015) derive the probability distributions of whiff intensity, duration and spacing from the physics of turbulent transport.

[![Top: a concentration trace of isolated spikes with whiff onsets and a 2.4 second blank marked. Bottom: the same trace after a 27 micrometre film, a slow curve near the mean.](../assets/figures/m16-whiffs-and-blanks.svg)](../assets/figures/m16-whiffs-and-blanks.svg)

*Synthetic data. Puff model, 2 m from the source in a 0.5 m/s wind. Sixty-five whiffs in 20 s reach the electrode of the reference build as a handful of slow swells.*

The mean converges slowly. If whiffs arrive at random at rate $$r$$ with exponentially distributed sizes, the average over a time $$T$$ has relative standard error

$$ \frac{\sigma}{\mu} = \sqrt{\frac{2}{rT}} $$

At one whiff every 2 s, a robot needs 100 s for a relative standard error of 20 %. It cannot wait that long at every step.

## Where the information is

Averaging out the fluctuations costs our robot information about the source.

- **Distance.** The farther the source, the more intermittent the encounters. In wind-tunnel recordings the rate of *bouts*, large and consistent rises in the signal, predicted source distance using ordinary metal-oxide sensors, and the variance of the bout count indicated crosswind offset from the centreline ([Schmuker et al. 2016](https://doi.org/10.1016/j.snb.2016.05.098)). The estimate is largely independent of concentration, so the source strength need not be known.
- **Direction.** The order in which an onset reaches two sensors gives a bearing, if onsets can be timed precisely enough ([Drix & Schmuker 2021](https://doi.org/10.1021/acssensors.0c02006)).
- **Which source.** Odours from one source fluctuate together; odours from separate sources do not ([Ackels et al. 2021](https://doi.org/10.1038/s41586-021-03514-2)).

To detect bouts: smooth the record, differentiate it, and keep each run of steady rise whose total exceeds a threshold set from the noise.

[![Bouts per minute against distance from the source: a sensor with no lag falls from about 360 to 80; the 27 micrometre film stays between 12 and 18.](../assets/figures/m16-bout-rate-distance.svg)](../assets/figures/m16-bout-rate-distance.svg)

*Synthetic data. Puff model on the plume axis. The fast sensor's bout rate falls more than fourfold between 0.5 m and 6 m; the film's changes 1.5-fold. The size of the relation depends on the flow, so calibrate it where you use it.*

## The sensor as a filter

A sensor does not report the concentration $$c(t)$$ at its inlet. To a linear approximation it reports

$$ y(t) = \int_0^\infty h(s)\,c(t-s)\,ds + b(t) + n(t) $$

where $$h$$ is the impulse response of the sampling path and sensing element together, $$b$$ a drifting baseline and $$n$$ noise. In frequency, the plume's spectrum $$S_c(f)$$ is multiplied by $$\lvert H(f)\rvert^2$$. A fluctuation survives only where the product stands above the noise.

[![Five short input pulses fall between coarse samples; a slow sensor merges their responses.](../assets/figures/m16-plume-sampling-response.svg)](../assets/figures/m16-plume-sampling-response.svg)

*Synthetic pulses show why event duration, sample interval and chemical response time must be considered separately. [Plotted data](../assets/data/learning/m16-plume-sampling-response.csv).*

For the film of the reference build, $$H$$ follows from diffusion ([Module 03](03-transport-and-partitioning.md)). With vapour at the top face of a film of thickness $$L$$ that does not consume it, the concentration at the electrode plane has

$$ H(f) = \frac{1}{\cosh\sqrt{j\,2\pi f L^2/D}}, \qquad f_c = 0.39\,\frac{D}{L^2} $$

where $$f_c$$ is the half-power corner. For $$L = 27$$ µm and $$D = 3\times10^{-10}$$ m²/s, $$L^2/D = 2.4$$ s and $$f_c = 0.16$$ Hz.

| Sensor | Reaches | Basis |
| --- | --- | --- |
| Reference build, 27 µm film | 0.16 Hz | Derived above; $$D$$ to confirm by measurement |
| Same film at one third the thickness | 1.4 Hz | Same formula |
| Metal-oxide sensor read as a level | Seconds | Datasheets; described as slow by [Drix & Schmuker (2021)](https://doi.org/10.1021/acssensors.0c02006) |
| Metal-oxide sensor, onsets extracted | Onset times good enough to compare two sensors | Kalman filtering and deadband sampling ([Drix & Schmuker 2021](https://doi.org/10.1021/acssensors.0c02006)) |
| Miniature electronic nose with fast heater modulation | Pulses of tens of milliseconds classified; patterns to 60 Hz | [Dennler et al. 2024](https://doi.org/10.1126/sciadv.adp1764) |

[![Top: power spectrum of a synthetic plume trace, flat to 1 hertz, and the much smaller part that passes a 27 micrometre film. Bottom: bars showing how far up in frequency five sensors reach.](../assets/figures/m16-spectrum-and-passbands.svg)](../assets/figures/m16-spectrum-and-passbands.svg)

*Synthetic data in the top panel. Half the plume's variance lies above 3 Hz; the 27 µm film keeps 9 % of the total. Film bars are derived; the mouse and electronic-nose bars are published values.*

We can increase the effective bandwidth in two ways.

**Thin the film.** The corner scales as $$1/L^2$$. One third of the dose gives nine times the bandwidth and three times the steady current ([Module 05](05-ionic-liquids-and-materials.md)), until the flow cell's flush time takes over as the slowest step.

**Undo the filter in software.** Dividing by $$H$$ restores the waveform while amplifying noise by $$1/\lvert H(f)\rvert$$. This factor is 8 at 1 Hz, 25 at 2 Hz and about 3,000 at 10 Hz for the 27 µm film. Deconvolution can therefore increase bandwidth only a fewfold. In practice we can often limit ourselves to recovering *events* such as bouts or onset times. [Dennler et al. (2025)](https://doi.org/10.1088/2634-4386/add0dc) argue that event-driven processing suits odour signals, which are sparse in time and not band-limited by turbulence.

[![Noise gain against frequency on logarithmic axes: for the 27 µm film it is 8 at 1 Hz, 25 at 2 Hz and about 3,000 at 10 Hz; for a film one third as thick it is 9 at 10 Hz.](../assets/figures/m16-deconvolution-cost.svg)](../assets/figures/m16-deconvolution-cost.svg)

*Calculated from $$H(f)$$ above with $$D = 3\times10^{-10}$$ m²/s. Software pays steeply for each hertz beyond the corner. The film one third as thick reaches 10 Hz for about the price the 27 µm film pays at 1 Hz.*

## What animals do

Mammals sniff, insects sweep their antennae, and both move through a plume. In sampling actively, they influence the very stimulus they perceive ([Crimaldi et al. 2022](https://doi.org/10.1007/s10827-021-00798-1)).

Their receptors are fast enough to use the fine structure. Odour pulse patterns ten milliseconds long produce distinct responses in mouse olfactory receptor neurons, and mice discriminate correlated from uncorrelated odour pairs at fluctuation rates up to 40 Hz ([Ackels et al. 2021](https://doi.org/10.1038/s41586-021-03514-2)).

In a similar manner, a robot's pump, tubing and flow cell influence what it perceives. All three contribute to $$h$$ ([Module 07](07-sampling-and-fluidics.md)). The electronic nose of [Dennler et al. (2024)](https://doi.org/10.1126/sciadv.adp1764) illustrates the value of bandwidth. Designed to match animal time scales, it resolves faster fluctuations than those reported for mice. What animals *do* upon encountering a whiff, surging and casting, is the subject of [Module 17](17-navigation-by-scent.md).

## A case study in reading claims

Neuromorphic chips compute with spikes, making them of interest for fast, event-based olfaction. Consider what one such system learned.

| Step | What was reported |
| --- | --- |
| Claim: [Imam & Cleland (2020)](https://doi.org/10.1038/s42256-020-0159-4) | A spiking algorithm modelled on the mammalian olfactory bulb, run on a neuromorphic chip, learned odours from one presentation and identified them under strong interference, using recordings from chemosensor arrays in a wind tunnel |
| The data: [Dennler et al. (2022)](https://doi.org/10.1016/j.snb.2022.131668) | In a standard wind-tunnel benchmark, gases had been recorded in separate batches clustered in time. The sensor baseline *before any gas arrived* was largely enough to infer the gas |
| Critique: [Dennler, van Schaik & Schmuker (2024)](https://doi.org/10.1038/s42256-024-00952-1) | A partial replication. The dataset suffers from drift and a non-randomised protocol; the model generalises poorly across repeated presentations of one gas; a hash table solves the stated task with equal or better accuracy and runtime |
| Reply: [Moyal, Imam & Cleland (2024)](https://doi.org/10.1038/s42256-024-00951-2) | Published beside the critique. Read both before taking a side |

> **How to read a claim**
>
> Four questions for any recognition result on gas-sensor data. What does a trivial baseline score: nearest neighbour, or a lookup table? Can the label be predicted from something other than the stimulus, such as the time of recording or the baseline before exposure? Were the test presentations recorded on a different day from the training ones ([Module 15](15-machine-learning-and-domain-shift.md))? Does "identify" mean recognising a new presentation, or restoring a stored one from a corrupted copy?
{: .claim-box}

[![Two panels of a drifting sensor baseline against day of recording. With three gases recorded in batches, the baseline alone names the gas in 27 of 30 recordings; with the gases in random order, in 10 of 30, which is chance.](../assets/figures/m16-batch-confound.svg)](../assets/figures/m16-batch-confound.svg)

*Synthetic data. An invented sensor whose baseline drifts over 30 days, and three gases with ten recordings each. This is an illustration of the mechanism, not the benchmark's data: when gases are recorded in batches, the calendar carries the label.*

## The reference build on this axis

Given that a whiff lasts tens of milliseconds and our film responds in seconds, what can a robot infer with a sensor this slow?

| A 27 µm film allows | and forbids |
| --- | --- |
| Detecting within seconds that a plume is present | Resolving single whiffs: one 75 ms long reads 6 % of its height |
| A time-averaged level for mapping ([Module 17](17-navigation-by-scent.md)) | Estimating distance from whiff rate |
| Slow bouts, as the plume wanders on and off the inlet | Separating sources by correlations at tens of hertz |
| Comparing arrival times at two units, with lags matched and many bouts pooled | Timing one whiff between two nearby inlets |
| Surge-and-cast at a speed chosen from $$d = v\tau$$ | Fast driving |


> **Variants**
>
> - **Thinner film.** The first upgrade; dose control and the electrode's finger pitch set the limit.
> - **Metal-oxide sensor with bout detection.** Off-the-shelf parts and an analysis light enough for a microcontroller ([Schmuker et al. 2016](https://doi.org/10.1016/j.snb.2016.05.098)).
> - **Fast electronic nose.** High-bandwidth readout and tightly controlled sensing parameters ([Dennler et al. 2024](https://doi.org/10.1126/sciadv.adp1764)). A 2026 preprint pairs such a nose with optical ground truth in turbulent plumes ([arXiv:2604.19626](https://arxiv.org/abs/2604.19626)).
> - **Event-based encoding.** Transmit only changes; a review of neuromorphic principles for olfaction covers event generation, encoding and learning ([Dennler et al. 2025](https://doi.org/10.1088/2634-4386/add0dc)).
{: .variants-box}

## Check yourself

1. A filament 3 cm wide crosses the inlet in a 0.4 m/s wind. How long is the whiff, and roughly what fraction of its height does the 27 µm film report? The film's impulse response peaks at $$1.85\,D/L^2$$.

   <details markdown="1"><summary>Answer</summary>

   $$0.03/0.4 = 75$$ ms, far shorter than $$L^2/D = 2.4$$ s. The film reports about duration times peak impulse response: $$0.075 \times 1.85/2.43 = 0.057$$, or 6 %.
   </details>

2. Whiffs arrive at random, one every 2 s on average, with exponentially distributed sizes. How long must a parked robot average to know the mean within 20 %? How well does it know the bout rate after the same time?

   <details markdown="1"><summary>Answer</summary>

   $$T = 2/(r\,\epsilon^2) = 2/(0.5 \times 0.04) = 100$$ s. In 100 s it counts about 50 bouts, a relative error of $$1/\sqrt{50} = 14$$ %, and the count does not depend on source strength.
   </details>

3. A paper reports 97 % accuracy in identifying ten gases with a new spiking network on a public dataset recorded over many months. Name three checks.

   <details markdown="1"><summary>Answer</summary>

   Were the gases recorded in batches clustered in time? Does a classifier given only the baseline before exposure beat chance? What does a lookup table or nearest-neighbour baseline score? A fourth: was the test set recorded on different days from the training set?
   </details>

> **Key papers**
>
> - Crimaldi & Koseff (2001), [High-resolution measurements of the spatial and temporal scalar structure of a turbulent plume](https://doi.org/10.1007/s003480000263), *Exp. Fluids* 31, 90–102.
> - Celani, Villermaux & Vergassola (2014), [Odor landscapes in turbulent environments](https://doi.org/10.1103/PhysRevX.4.041015), *Phys. Rev. X* 4, 041015.
> - Schmuker, Bahr & Huerta (2016), [Exploiting plume structure to decode gas source distance using metal-oxide gas sensors](https://doi.org/10.1016/j.snb.2016.05.098), *Sens. Actuators B* 235, 636–646.
> - Drix & Schmuker (2021), [Resolving fast gas transients with metal oxide sensors](https://doi.org/10.1021/acssensors.0c02006), *ACS Sens.* 6, 688–692.
> - Ackels et al. (2021), [Fast odour dynamics are encoded in the olfactory system and guide behaviour](https://doi.org/10.1038/s41586-021-03514-2), *Nature* 593, 558–563.
> - Dennler et al. (2024), [High-speed odor sensing using miniaturized electronic nose](https://doi.org/10.1126/sciadv.adp1764), *Sci. Adv.* 10, eadp1764.
> - Dennler, van Schaik & Schmuker (2024), [Limitations in odour recognition and generalization in a neuromorphic olfactory circuit](https://doi.org/10.1038/s42256-024-00952-1), *Nat. Mach. Intell.* 6, 1451–1453.
> - Dennler, True, van Schaik & Schmuker (2025), [Neuromorphic principles for machine olfaction](https://doi.org/10.1088/2634-4386/add0dc), *Neuromorph. Comput. Eng.* 5, 023001.
{: .key-papers}
