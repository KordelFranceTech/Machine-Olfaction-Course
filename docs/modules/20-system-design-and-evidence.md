---
layout: course
title: "System design and evidence"
section: modules
kicker: "Module 20 · Part 5: olfaction for robots"
meta: "Graduate · about 4 hours · needs Modules 10, 11 and 15"
math: true
description: "Learn to write a requirement that a test can fail, split an error, time or power limit across the signal chain, tie each share to a practical test, and say how far a result, yours or a…"
---

**After this module you can** write a requirement that a test can fail, split an error, time or power limit across the signal chain, tie each share to a practical test, and say how far a result, yours or a published one, has climbed the evidence ladder.

> **Path A · Scentience ODK (recommended)**
>
> Build the application dossier from the [ODK track](../odk-track.md): usable exports, measured baseline and timing, repeat sessions, held-out evaluation and a bounded robotics or OVLM demonstration. Set requirements before collecting the evaluation data. Separate kit output, your processing and model interpretation, and state which conditions remain untested. The reference-build budgets below teach the same method with explicit hardware examples; their numerical targets are not ODK specifications.
{: .odk-box}

> **Path B · Independent reference build**
>
> Before B0, write your requirement table and budgets in the [design dossier](../design-studio.md). After B7, replace each share with its measured value and recompute. The [integrated example](../integrated-example.md) carries one reading through the whole chain. A pass at [B9](../build/b9-two-units-on-a-mobile-base.md) is rung 4 at best; report it as that.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Requirements a test can fail

What decision will we make on the basis of this reading? State each requirement in terms of a quantity, a limit, the conditions, and a test that could show the instrument failed to meet it.

If I ask a machine to alert me when something smells burnt, I have stated the requirement in terms of my own perception. We have to translate it into a condition on sensor outputs and document how we validated that correspondence against human judgements ([Module 18](18-human-machine-alignment.md)). Without this test we fail the first requirement.

For an ODK application, start with the following testable deliverables. Choose numerical thresholds for your intended task before the evaluation; these are course evidence requirements, not manufacturer specifications.

| Application requirement | Evidence | ODK stage |
| --- | --- | --- |
| A recording can be interpreted and reproduced | Original export, units, timestamp meaning, session notes and software versions | [O1](../odk-track.md#o1) |
| Environmental changes are visible | Compound channels plotted beside temperature and relative humidity, with baseline scatter and drift | [O2](../odk-track.md#o2) |
| A response repeats under stated conditions | Separate repeats, observed response and recovery, reference conditions and limitations | [O3](../odk-track.md#o3) |
| A model works on a new session | Whole-session split, preprocessing fitted only on training data, declared score and baseline | [O4](../odk-track.md#o4) |
| An integration tolerates incomplete data | Documented SDK version, missing-data handling, timing audit and recorded connection events | [O5](../odk-track.md#o5) |
| A robot or OVLM workflow supports its claimed decision | Timing budget, held-out trials, failed cases and comparison with a simpler baseline | [O6](../odk-track.md#o6), [O7](../odk-track.md#o7) |

The reference build makes the same method concrete with hardware requirements:

| Wish | Requirement | Tested at |
| --- | --- | --- |
| Fast | After a step at the inlet, the reading reaches 90 % of its final value within 6 s, at 20–30 °C | B2, B5 |
| Accurate | Oxygen from 5 to 21 %, in air of 20–80 % relative humidity, is reported with a relative standard uncertainty of 10 % or less | B3, B5, B7 |
| Sensitive | The detection limit, $$3.3\,\sigma_\mathrm{blank}/\mathrm{slope}$$ with 1 s averaging, is below 0.5 % oxygen on two different days | B7 |
| Portable | Eight hours of unattended logging on one charge, with no missed samples | B6 |
| Honest about faults | A lifted cartridge, a clipped input or a low battery raises a flag, never a number | B6 |

The first three limits are examples; set your own. The method is systems engineering scaled to one bench ([NASA handbook](https://www.nasa.gov/reference/systems-engineering-handbook/)).

Every reading is then a value with its uncertainty, "below the detection limit", or "invalid". A failed check must never appear as a low reading.

## Budgets across the signal chain

The requirement applies to the entire instrument. How much error, delay, or power consumption can we afford at each stage? A budget allocates each stage a share of the limit to verify in its acceptance test.

[![Three stacked bars: shares of the error, time and power budgets of the reference build, each drawn against its limit.](../assets/figures/m20-budgets.svg)](../assets/figures/m20-budgets.svg)

*Synthetic data. Example allocations: replace each share with a datasheet value or your own stage result.*

**Error.** Independent errors add as variances, so relative standard uncertainties $$u_k$$ combine as

$$ u = \sqrt{u_1^2 + u_2^2 + \dots + u_m^2} $$

| Source | Share (%) | Checked at |
| --- | --- | --- |
| Humidity correction | 6 | B3, B5 |
| Recovery through filter and dryer | 4 | B5 |
| Calibration fit and day-to-day slope | 4 | B7 |
| Gas standard blended with two flow meters | 3 | B3, B7 |
| Readout gain | 2 | B1 |

The total of $$\sqrt{36+16+16+9+4} = 9.0$$ % falls within our 10 % limit. Humidity alone accounts for 44 % of the variance. Halving the readout contribution brings the total to 8.8 %, whereas halving the humidity contribution brings it to 7.4 %. We gain the most by addressing the largest contributor first.

At stage B7, [Module 11](11-calibration-and-uncertainty.md) measures two of these, 1.5 % for the standard and about 3.5 % for the slope from day to day. Both fit their shares.

We have assumed independence. If we use the same temperature reading to correct for recovery and humidity, the errors vary together. Adding them before squaring gives $$\sqrt{(4+6)^2+16+9+4} = 11.4$$ %, which exceeds our limit.

**Time.** The 27 µm film needs $$1.03\,L^2/D = 2.5$$ s to reach 90 % for a vapour with $$D = 3\times10^{-10}$$ m²/s. On bypass the gas path adds 0.8 s ([Module 07](07-sampling-and-fluidics.md)). Allow 0.5 s for a moving-average filter and 0.5 s for processing and radio: 4.3 s against 6 s. Through the dryer the path takes 3.8 s and the total is 7.3 s, so this requirement decides the path. Delays add, but 90 % times do not: simulated in series, the bypass chain reaches 90 % in 4.1 s. Treat the sum as the budget and a step test through the whole instrument as the proof.

**Power.** Averaged over their duty cycles, the loads in the figure consume 200 mW. A 3.7 V, 1 Ah cell stores 3.7 Wh. With 80 % usable we have 2.96 Wh, or $$2.96/0.200 = 14.8$$ h against the 8 h required. Since the pump consumes three quarters of the power, even halving the potentiostat's 12 mW extends runtime by only 3 %.

## Verification against acceptance tests

*Verification* asks whether the instrument meets its requirements. *Validation* asks whether those requirements fit the use. The ODK stages above form one verification plan. For the reference build, the ten B stages form another. Each checks a share of a budget, and each must be able to fail.

| Stage | Verifies | Must be able to show |
| --- | --- | --- |
| [B1](../build/b1-potentiostat-check.md) | Readout error; noise floor | Gain wrong by more than 2 % |
| [B2](../build/b2-electrode-and-film.md) | Film response time | Time not scaling as thickness squared |
| [B3](../build/b3-choose-the-potential.md) | Potential; humidity error | A potential on the water current |
| [B4](../build/b4-cartridge-and-contacts.md) | Contacts and seal | Contact resistance creeping over twenty insertions |
| [B5](../build/b5-sampling-path.md) | Recovery; gas-path time | A dryer that removes the analyte |
| [B6](../build/b6-base-electronics.md) | Power; fault flags | An open contact logged as zero |
| [B7](../build/b7-calibration.md) | Detection limit; calibration | A limit that fails on a second day |
| [B8](../build/b8-four-element-array.md) | Selectivity | Accuracy that collapses on an unseen day |
| [B9](../build/b9-two-units-on-a-mobile-base.md) | The system on a robot | A search that fails from a new start |

- **Test the refusals.** Lift the cartridge, clip the input, turn the supply down. Each must raise its flag ([Module 10](10-electronics-and-embedded-systems.md)).
- **Test the joins.** Stages that pass alone can fail together. Repeat the B1 noise check with pump, heater and radio switched on.
- **Fix the limit first.** A threshold chosen after seeing the data describes the data. It tests nothing.

> **Case study · Environmental monitoring**
>
> Landfills, livestock houses and smouldering fires are large, outdoor and unattended. Weather moves the baseline more than the instrument does, so the requirement has to say which change counts. [Read the case](../applications.md#environment): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

## An evidence ladder for claims

[![Five rungs of evidence, from model or simulation up to independent replication, each with the claim it supports and the build stage that reaches it.](../assets/figures/m20-evidence-ladder.svg)](../assets/figures/m20-evidence-ladder.svg)

The magnitude of an effect tells us little about how far we can generalise it. For that we have to examine the evidence.

- **Rung 1 is not rung 2.** A search policy that works in a simulated plume inherits the simulator's assumptions. [Gumaste et al. (2020)](https://doi.org/10.1523/ENEURO.0212-19.2019) compared plume navigation by mice, simulated agents and a robot, and found advantages in the mice.
- **"Consistent with" is not "shows".** A current change consistent with the analyte may also be consistent with humidity, temperature or a drifting reference. Rung 3 separates them: blanks, a humidity-only control, and chemical neighbours of the target.
- **Rung 5 belongs to someone else.** [Dennler et al. (2024)](https://doi.org/10.1038/s42256-024-00952-1) replicated parts of a neuromorphic odour-learning study ([Imam & Cleland 2020](https://doi.org/10.1038/s42256-020-0159-4)) and reported that a simple hash table matched its accuracy on the same task; the original authors [replied](https://doi.org/10.1038/s42256-024-00951-2). A replication is possible only when data and methods are published.

**Make the comparison reusable.** [France, Peddi, Dennler & Daescu (2025)](https://arxiv.org/abs/2506.00398) argue for shared olfactory tasks and evaluation standards in a position preprint. [Parma, Mainland and colleagues (2026)](https://doi.org/10.1016/j.tifs.2026.105545) make the complementary case for FAIR chemosensory data in a commentary. Apply those recommendations with the [benchmark card](../benchmark-card.md): record provenance, independent test units, references, conditions and failures so another group can repeat the comparison.

## Compare definitions before numbers

Two papers reporting the same quantity have often measured different things.

| Reported number | Compare first |
| --- | --- |
| Detection limit | The formula, the blank, the averaging time, and whether anything was measured near the limit ([Burgués et al. 2018](https://doi.org/10.1016/j.aca.2018.01.062)) |
| Response time | Sensor alone, or with its gas path; how fast the step itself was |
| Classifier accuracy | What was held out: rows, exposures, days or devices; how many independent devices |
| Search success | Start position, wind, who declared success, and the baseline ([Module 17](17-navigation-by-scent.md)) |

**Averaging time.** White noise averages down as $$1/\sqrt{T}$$, so averaging for 100 s instead of 1 s promises a detection limit ten times lower from the same sensor. Drift stops it. Take the synthetic blank of stage B3: white noise $$\sigma_s = 0.10$$ µA per sample every $$\Delta t = 0.2$$ s, and a drift $$r = 0.0006$$ µA/s. The *Allan deviation*, the root-mean-square difference between successive $$T$$-second averages divided by $$\sqrt{2}$$, is the noise that matters at each $$T$$:

$$ \sigma(T) = \sqrt{\sigma_s^2\,\frac{\Delta t}{T} + \frac{(rT)^2}{2}} $$

[![Detection limit of one synthetic sensor against averaging time: it falls, reaches a minimum near 18 seconds, then rises as drift takes over.](../assets/figures/m20-averaging-time.svg)](../assets/figures/m20-averaging-time.svg)

*Synthetic data. The detection limit is* $$3.3\,\sigma(T)$$ *over a slope of 1.28 µA per percent oxygen.*

The limit falls from 0.12 % at 1 s to 0.034 % near 18 s, then rises to 0.11 % at 100 s. White noise alone would have led us to predict 0.012 %. Before comparing detection limits, check both the averaging times and the lengths of the blanks.

**What was held out.** [Dennler et al. (2022)](https://doi.org/10.1016/j.snb.2022.131668) found that in a widely used wind-tunnel dataset the gases were recorded in batches clustered in time, so the sensor baseline before exposure was often enough to predict the gas. They conclude that earlier studies on it very likely overestimate accuracy. Hold out the unit you claim to generalise over: the day in B8, then the device.


> **Variants**
>
> - **Monte Carlo budget.** When terms are correlated or non-linear, propagate by simulation instead of the root-sum-of-squares.
> - **A shared benchmark.** For search, test in a public simulator before any field claim ([Erwich et al. 2024](https://doi.org/10.1109/ICRA57147.2024.10610755)).
{: .variants-box}

> **How to read a claim**
>
> Find the rung. Then ask: which number, under which definition, over what averaging time? How many independent devices and days? What was held out? Which blank or interferent could have given the same result? Has anyone else repeated it?
{: .claim-box}

## Check yourself

1. A better correction cuts the humidity share from 6 % to 3 %, but swapping cartridges adds a new 5 % term. What is the combined uncertainty?

   <details markdown="1"><summary>Answer</summary>

   $$\sqrt{9+16+16+9+4+25} = \sqrt{79} = 8.9$$ %. It still passes, and the new term is now the largest.
   </details>

2. Stage B9 runs two units from one battery. Each has its own pump, potentiostat, heater and humidity sensor; they share one microcontroller and radio. Does the eight-hour requirement hold?

   <details markdown="1"><summary>Answer</summary>

   $$2\times(150+12+10+3) + 18 + 7 = 375$$ mW, so $$2.96/0.375 = 7.9$$ h. It fails, narrowly. Fit a larger cell, or lower the pump power and repeat the B5 checks, because the gas path has changed.
   </details>

3. A paper reports 98 % accuracy separating ethanol from acetone: 5,000 traces from one array in one week, split 80/20 at random. Which rung is it on, and what moves it up?

   <details markdown="1"><summary>Answer</summary>

   Rung 2: one device, and a random split shares days between training and test. Add blanks and humidity-only exposures (rung 3). Then hold out whole days and test a second array (rung 4).
   </details>

> **Key papers**
>
> - Burgués, Jiménez-Soto & Marco (2018), [Estimation of the limit of detection in semiconductor gas sensors through linearized calibration models](https://doi.org/10.1016/j.aca.2018.01.062), *Anal. Chim. Acta* 1013, 13–25.
> - Dennler, Rastogi, Fonollosa, van Schaik & Schmuker (2022), [Drift in a popular metal oxide sensor dataset reveals limitations for gas classification benchmarks](https://doi.org/10.1016/j.snb.2022.131668), *Sens. Actuators B* 361, 131668.
> - Dennler, van Schaik & Schmuker (2024), [Limitations in odour recognition and generalization in a neuromorphic olfactory circuit](https://doi.org/10.1038/s42256-024-00952-1), *Nat. Mach. Intell.* 6, 1451–1453.
> - Gumaste et al. (2020), [A comparison between mouse, in silico, and robot odor plume navigation reveals advantages of mouse odor tracking](https://doi.org/10.1523/ENEURO.0212-19.2019), *eNeuro* 7, ENEURO.0212-19.2019.
> - France, Peddi, Dennler & Daescu (2025), [Position: Olfaction Standardization is Essential for the Advancement of Embodied Artificial Intelligence](https://arxiv.org/abs/2506.00398), position preprint.
{: .key-papers}
