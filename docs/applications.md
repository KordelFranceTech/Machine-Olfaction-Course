---
layout: course
title: "Applications"
section: projects
kicker: "Case studies · What machine olfaction is for"
meta: "Ten case studies · each with a requirement, the evidence, and a first experiment on either path"
math: true
description: "Ten case studies in machine olfaction, from gas-leak localisation to breath analysis: the requirement, the published evidence and a first experiment for each."
---

What can a machine infer from the chemistry of its environment that it cannot infer from an image, and how soon does it need to act? In each of the ten cases below we specify a requirement, examine the published evidence, and propose a first experiment on either path. Each ends with a testable capstone idea. None is a product claim. Read [Scope and safe use](responsible-innovation.md) first.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

[![Log-log chart placing ten numbered applications by concentration scale and by the time scale that matters, with four published values drawn as dotted lines.](assets/figures/applications-requirement-map.svg)](assets/figures/applications-requirement-map.svg)

*Illustrative orders of magnitude. Bars are rough ranges chosen for teaching, not specifications of any instrument. Dotted lines are published values: carbon dioxide and methane from [NOAA](https://gml.noaa.gov/ccgg/trends/global.html), the workplace limit from [29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000), the nitric oxide cut point from [Dweik et al. 2011](https://doi.org/10.1164/rccm.9120-11ST).*

## Ten applications at a glance

How little gas must we detect, and how quickly? The table gives illustrative orders of magnitude for both quantities unless the case study cites a source.

| Application | What must be measured | Concentration scale | Time scale that matters | Hardest confounder | Modules |
| --- | --- | --- | --- | --- | --- |
| [1 · Leak localisation](#leak-localisation) | Where the source is; a gas map | ppm to per cent | 0.1–10 s | Intermittent plume; rotor wash | [16](modules/16-olfaction-and-active-sampling.md), [17](modules/17-navigation-by-scent.md) |
| [2 · Emergency response](#emergency-response) | Which gases, and where | ppm to 0.1 % | Seconds to minutes | Gases never seen in training | [13](modules/13-arrays-and-selectivity.md), [15](modules/15-machine-learning-and-domain-shift.md), [17](modules/17-navigation-by-scent.md) |
| [3 · Fixed networks](#industrial-networks) | A limit exceeded; where a release is heading | ppm to 100 ppm | Seconds for arrival; hours for exposure | One drifting unit | [11](modules/11-calibration-and-uncertainty.md), [14](modules/14-signal-processing-and-features.md), [15](modules/15-machine-learning-and-domain-shift.md) |
| [4 · Indoor air](#indoor-air) | CO₂ above outdoors; VOC events | 400–5,000 ppm CO₂ | Minutes to hours | Humidity; occupancy | [08](modules/08-humidity-filtration-and-conditioning.md), [11](modules/11-calibration-and-uncertainty.md) |
| [5 · Food](#food) | Headspace markers of ripening and spoilage | ppb to 100 ppm | Hours to days | Temperature; variety; humidity | [09](modules/09-sample-storage-and-modularity.md), [13](modules/13-arrays-and-selectivity.md), [15](modules/15-machine-learning-and-domain-shift.md) |
| [6 · Breath](#breath) | One marker in warm, wet, CO₂-rich gas | Tens of ppb | One exhalation | Water vapour; the person | [08](modules/08-humidity-filtration-and-conditioning.md), [12](modules/12-breath-sensing-and-clinical-evidence.md) |
| [7 · Trace detection](#trace-detection) | Presence, at a fixed false-alarm rate | ppt to ppb | Seconds per item | Sampling losses; interferents | [07](modules/07-sampling-and-fluidics.md), [11](modules/11-calibration-and-uncertainty.md), [20](modules/20-system-design-and-evidence.md) |
| [8 · Environment](#environment) | Emission hot spots and trends | ppb to 100 ppm | Minutes to seasons | Weather; shifting background | [08](modules/08-humidity-filtration-and-conditioning.md), [17](modules/17-navigation-by-scent.md), [20](modules/20-system-design-and-evidence.md) |
| [9 · Scene understanding](#embodied-ai) | Which object or event explains a smell | ppb to 100 ppm | 0.1–10 s | Ambiguous sources; unpaired data | [16](modules/16-olfaction-and-active-sampling.md), [19](modules/19-multimodal-fusion.md) |
| [10 · Scent for people](#scent-for-people) | What a person would report | ppt to 10 ppm | One sniff | People disagree | [18](modules/18-human-machine-alignment.md) |

[![Six boxes in sequence, requirement, sampling, sensing, inference, action and evidence, each with the modules, ODK checkpoints and reference-build stages that cover it, and an arrow returning from evidence to requirement.](assets/figures/applications-loop.svg)](assets/figures/applications-loop.svg)

*The loop every case study follows.*

## 1 · Gas-leak localisation and mapping
{: #leak-localisation}

**The problem.** A pipe or tank leaks methane or propane. A robot or drone must find the source, or map the gas, so that nobody walks in.

**What must be measured.** Position-tagged readings from the methane background, near 1.9 ppm ([NOAA, 2025](https://gml.noaa.gov/ccgg/trends_ch4/)), up to the lower explosive limit: 5 % for [methane](https://cameochemicals.noaa.gov/chemical/8823), 2.1 % for [propane](https://cameochemicals.noaa.gov/chemical/9018). Whiffs last about a second (order of magnitude).

**Why it is hard.** The plume is intermittent ([Module 16](modules/16-olfaction-and-active-sampling.md)). Rotors stir the air a drone samples ([Burgués et al. 2019](https://doi.org/10.3390/s19030478)). A slow sensor smears the map by $$d = v\tau$$.

**Evidence so far.** Kernel maps from point readings ([Lilienthal et al. 2009](https://doi.org/10.1109/IROS.2009.5354304)); a microdrone estimating wind as it maps ([Neumann et al. 2012](https://doi.org/10.1109/MRA.2012.2184671)); remote methane tomography from a ground robot ([Arain et al. 2021](https://doi.org/10.1177/0278364920954907)). Review: [Burgués & Marco 2020](https://doi.org/10.1016/j.scitotenv.2020.141172).

> **Did you know?**
>
> [![A small four-rotor craft seen from above, with an insect antenna at its front, facing into the wind towards the source of a plume.](assets/figures/fact-antenna-drone.svg){: .fact-art}](assets/figures/fact-antenna-drone.svg)
>
> In 2020 a palm-sized air vehicle flew with the antenna of an insect as its odour sensor, the first odour-sensing biohybrid robot to fly. It turned upwind and steered itself towards the source of a plume. That is the task of this case study, at the scale of a hand.
>
> Source: [Anderson et al. 2020](https://doi.org/10.1088/1748-3190/abbd81), *Bioinspiration & Biomimetics*.
> {: .fact-source}
{: .fact-box}

> **Path A · Scentience ODK (recommended)**
>
> At [O6](odk-track.md#o6), sweep the kit past an instructor-approved benign source, logging pose separately. Build kernel mean and variance maps; compare each peak with the recorded source position. Release no fuel gas.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B9](build/b9-two-units-on-a-mobile-base.md): two units on a slow base in a fan-driven solvent plume. Set the speed from the film's response time; compare a sweep map with surge-and-cast.
{: .build-box}

**Capstone idea.** Over ten sweeps, the variance-map peak falls within 0.5 m of the source more often than the mean-map peak.

## 2 · Emergency response in hazardous sites
{: #emergency-response}

**The problem.** After a fire, spill or collapse, responders must know which gases are present, and where, before anyone enters.

**What must be measured.** Gas identity when the chemicals are not known beforehand, and a map of each: ppm to 0.1 %, within minutes (order of magnitude, illustrative).

**Why it is hard.** At an unfamiliar site we have no labelled training set. A supervised classifier can assign a familiar label to a gas it has never encountered ([Module 15](modules/15-machine-learning-and-domain-shift.md)), and open sampling gives us transients in place of steady plateaus.

**Evidence so far.** On a fire-brigade support robot, [Fan et al. (2019)](https://doi.org/10.3390/s19030685) learned gas classes online, unlabelled, and mapped each. [Fan et al. (2022)](https://doi.org/10.3389/fchem.2022.863838) detect a new gas after training on clean air alone. [Hernandez Bennetts et al. (2014)](https://doi.org/10.3390/s140917331) mapped two compounds released together.

> **Path A · Scentience ODK (recommended)**
>
> At [O4](odk-track.md#o4), fit an "ordinary air" model to two days of baseline sessions. On a third day, check that it flags an instructor-approved benign event and stays silent on held-out baseline. Report false alarms per hour.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B8](build/b8-four-element-array.md): train the array on ethanol and humidity steps, then present acetone as the stranger. The model must abstain, not guess.
{: .build-box}

**Capstone idea.** Trained on clean air alone, the detector flags an unseen benign vapour in at least 9 of 10 trials, with at most one false alarm per baseline hour.

## 3 · Fixed sensor networks for industrial safety
{: #industrial-networks}

**The problem.** A plant cannot post a robot at every valve. Fixed nodes at surveyed positions must warn of a release, show its heading and log exposure.

**What must be measured.** Exposure limits set the requirement: in the US, 50 ppm over eight hours for ammonia or carbon monoxide ([29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000)). Neighbouring nodes see arrivals seconds apart (order of magnitude).

**Why it is hard.** A cloud drifting at speed $$v$$ reaches the node at $$\mathbf p_i$$ at time

$$ t_i = t_0 + \mathbf m\cdot\mathbf p_i, \qquad v = 1/\lVert\mathbf m\rVert $$

With four nodes we have one equation to spare. The signal strengths help us locate the track laterally, but drift in a single unit compromises both calculations.

[![Plan of four fixed nodes with the true and estimated tracks of a drifting cloud, the four signal traces against time, and a cross-check that flags one drifting node.](assets/figures/applications-fixed-network.svg)](assets/figures/applications-fixed-network.svg)

*Synthetic data. Best case: one cloud, steady drift, the right model. Ignoring node D's drift turns the track 63°. [Data](assets/data/learning/applications-fixed-network.csv).*

**Evidence so far.** Review: [Hutchinson et al. 2017](https://doi.org/10.1016/j.inffus.2016.11.010). [Burgués et al. (2020)](https://doi.org/10.1016/j.snb.2019.127309) localised a source with a fixed three-dimensional sensor grid. Drift is the threat ([Dennler et al. 2022](https://doi.org/10.1016/j.snb.2022.131668)).

> **Path A · Scentience ODK (recommended)**
>
> With two kits at [O6](odk-track.md#o6), first record shared room air: clock offset, baseline difference, response mismatch. Then compare one benign event's arrival order with the geometry.
{: .odk-box}

> **Path B · Independent reference build**
>
> After [stage B7](build/b7-calibration.md), place two units at surveyed positions ([Variant 11](derivative-projects.md)); include a no-source run and a shifted clock.
{: .build-box}

**Capstone idea.** On ten held-out events, arrival-time direction beats the "strongest node" rule, and a software-drifted unit is flagged first.

## 4 · Indoor air quality and ventilation
{: #indoor-air}

**The problem.** People exhale CO₂, so indoor CO₂ above the outdoor level shows how much air has already been breathed. VOC sources matter too.

**What must be measured.** CO₂ from about 426 ppm outdoors ([NOAA, 2025](https://gml.noaa.gov/ccgg/trends/global.html)) to the 5,000 ppm eight-hour workplace limit ([29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000)). In an emptied, well-mixed room the excess decays at the air-change rate $$\lambda$$:

$$ C(t) = C_\mathrm{out} + (C_0 - C_\mathrm{out})\,e^{-\lambda t} $$

**Why it is hard.** CO₂ is a proxy: one threshold such as 1,000 ppm does not suit rooms with different occupancy ([Persily 2022](https://doi.org/10.1111/ina.13059)). Humidity and temperature move low-cost VOC sensors too.

**Evidence so far.** The CO₂ level matching a given infection risk varies more than a hundredfold between settings ([Peng & Jimenez 2021](https://doi.org/10.1021/acs.estlett.1c00183)). [Huerta et al. (2016)](https://doi.org/10.1016/j.chemolab.2016.07.004) removed humidity and temperature effects from a home sensor array logged for 537 days.

> **Path A · Scentience ODK (recommended)**
>
> At [O2](odk-track.md#o2), record the CO₂, temperature and humidity outputs in one room on two days, with a head count and no names. Fit $$\lambda$$ after people leave. Test whether humidity alone predicts another channel.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B8](build/b8-four-element-array.md) in miniature: separate ethanol and acetone from humidity steps on an unseen day. Report how much ethanol a +20 % humidity step imitates.
{: .build-box}

**Capstone idea.** The $$\lambda$$ fitted on one evening predicts the next evening's decay within 20 %; a humidity-only model does not.

[![Two charts of carbon dioxide in an emptied room at air-change rates of 0.5, 1 and 2 per hour: the level falling towards 426 ppm outdoors, and the excess over outdoors as straight lines on a logarithmic axis.](assets/figures/applications-co2-decay.svg)](assets/figures/applications-co2-decay.svg)

*Calculated from the equation above for a room left at 1,500 ppm, at three example air-change rates. The level passes 1,000 ppm after 75, 38 and 19 minutes. The band is the capstone's ± 20 %.*

## 5 · Food freshness, ripening and spoilage
{: #food}

**The problem.** Could a warehouse or kitchen robot tell when fruit was ripening or fish was spoiling? By sampling the headspace it could sort the stock before the change became visible.

**What must be measured.** Headspace markers: ethanol from fermentation, ammonia and amines from fish and meat, sulfides from protein breakdown, ethylene from ripening fruit. Roughly ppb to tens of ppm, over hours to days (order of magnitude, illustrative).

**Why it is hard.** The marker depends on food, variety and storage temperature. Air around produce is humid. "Fresh" is a human or microbiological judgement, not a concentration.

**Evidence so far.** Reviews: [Loutfi et al. (2015)](https://doi.org/10.1016/j.jfoodeng.2014.07.019); [Peris & Escuder-Gilabert (2009)](https://doi.org/10.1016/j.aca.2009.02.009). [Esser et al. (2012)](https://doi.org/10.1002/anie.201201042) followed fruit ripening with a sub-ppm ethylene sensor. [Pacquit et al. (2007)](https://doi.org/10.1016/j.foodchem.2006.05.052) built a packaging indicator for fish spoilage.

> **Path A · Scentience ODK (recommended)**
>
> At [O4](odk-track.md#o4), record the ethanol, ammonia and hydrogen sulfide outputs, with temperature and humidity, above ripening fruit and an empty control, daily for a week. Hold out whole days. Fruit only: no spoiling meat or fish.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B8](build/b8-four-element-array.md), with ethanol in humid air as the surrogate marker: train on five days, test on the sixth.
{: .build-box}

**Capstone idea.** On an unseen batch, the model predicts days-to-overripe within one day and beats a days-since-purchase baseline; otherwise it has learned the calendar.

## 6 · Breath analysis
{: #breath}

**The problem.** Breath carries volatile markers of inflammation and metabolism. **The course never tests on people and makes no diagnosis: simulated breath only.**

**What must be measured.** The worked standard is exhaled nitric oxide: in adults, low below 25 ppb, high above 50 ppb ([Dweik et al. 2011](https://doi.org/10.1164/rccm.9120-11ST)), in warm, wet, CO₂-rich gas ([Module 12](modules/12-breath-sensing-and-clinical-evidence.md)).

**Why it is hard.** Analytical validity (is the gas measured?) and clinical validity (does it track the condition?) are separate; a group difference is neither.

**Evidence so far.** [Banga et al. (2022)](https://doi.org/10.1038/s41598-022-08321-x) report an electrochemical prototype: a 50 ppb nitric oxide detection limit, the upper adult cut point, and a pilot group difference. Later: [Banga et al. 2024](https://doi.org/10.1021/acsmeasuresciau.4c00020); [Paul et al. 2025](https://doi.org/10.1016/j.sbsr.2025.100815). Cross-validated, breath alkanes classified 71.7 % of lung-cancer patients ([Phillips et al. 1999](https://doi.org/10.1016/S0140-6736%2898%2907552-7)). Markers remain hypotheses until prospective validation.

> **Path A · Scentience ODK (recommended)**
>
> No one breathes into the kit. At [O2](odk-track.md#o2), log the nitric oxide, humidity and temperature outputs through humidity swings: what humidity explains of that channel is confounding.
{: .odk-box}

> **Path B · Independent reference build**
>
> Feed the [stage B5](build/b5-sampling-path.md) breath inlet simulated breath by machine; find the [stage B7](build/b7-calibration.md) ethanol detection limit. Stop at analytical validity.
{: .build-box}

**Capstone idea.** In simulated breath on day 2, at most 2 of 10 blanks and at least 8 of 10 low samples exceed the day-1 critical value.

> **Did you know?**
>
> [![A field of 1,488 small dots, one for each compound reported in the breath of healthy people.](assets/figures/fact-breath-compounds.svg){: .fact-art}](assets/figures/fact-breath-compounds.svg)
>
> A 2021 survey of the literature lists 1,488 volatile organic compounds reported in the breath of healthy people. Only a small fraction have been confirmed against standards. Reporting a compound is not yet measuring it, which is why this case stops at analytical validity.
>
> Source: [Drabińska et al. 2021](https://doi.org/10.1088/1752-7163/abf1d0), *Journal of Breath Research*.
> {: .fact-source}
{: .fact-box}

## 7 · Security screening and trace detection
{: #trace-detection}

**The problem.** Screening seeks traces of explosives or narcotics on people and bags within seconds. **Literature only: the course handles no such material and uses benign surrogate vapours.**

**What must be measured.** Presence, not amount. Many explosives have extremely low vapour pressures, and reported values disagree ([Ewing et al. 2013](https://doi.org/10.1016/j.trac.2012.09.010)): ppt to ppb, order of magnitude.

**Why it is hard.** Hardest of the ten. Detection can rest on taggants, deliberately added markers ([Östmark et al. 2012](https://doi.org/10.1002/prep.201100083)). Sampling dominates: little of the target reaches the detector.

**Evidence so far.** [Furton & Myers (2001)](https://doi.org/10.1016/S0039-9140%2800%2900546-4) judged dogs the most versatile real-time explosive detectors; ion mobility spectrometry is the checkpoint instrument ([Ewing et al. 2001](https://doi.org/10.1016/S0039-9140%2800%2900565-8)). [Banga et al. (2020)](https://doi.org/10.3390/s20041124) report voltammetry of two nitroaromatics in ionic liquids at a stated 1 ppm limit: bench feasibility, not screening.

> **Path A · Scentience ODK (recommended)**
>
> Benign surrogates only. At [O3](odk-track.md#o3), repeat one approved exposure at three source distances; the relative response is your sampling loss. At [O4](odk-track.md#o4), count false alarms on a held-out day.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B5](build/b5-sampling-path.md): what the path keeps of ethanol. [Stage B7](build/b7-calibration.md): a critical value from twenty blanks. Report counts with intervals.
{: .build-box}

**Capstone idea.** On day 2, a pre-set threshold finds at least 17 of 20 surrogate samples at the detection limit and alarms on at most one of 20 blanks.

## 8 · Environmental and agricultural monitoring
{: #environment}

**The problem.** Livestock houses emit ammonia; landfills and digesters leak methane; smouldering fires give off gas before flame. Sites are large, outdoor, unattended.

**What must be measured.** Hot spots and trends: ammonia ([Insausti et al. 2020](https://doi.org/10.1016/j.scitotenv.2019.135124)) up to the 50 ppm workplace limit ([29 CFR 1910.1000](https://www.ecfr.gov/current/title-29/section-1910.1000)); methane above its 1.9 ppm background. Alarms in minutes, trends over seasons (order of magnitude).

**Why it is hard.** Weather moves the baseline: in a landfill drone trial, background variation, not the instrument, dominated flux uncertainty ([Allen et al. 2019](https://doi.org/10.1016/j.wasman.2017.12.024)).

**Evidence so far.** On landfills, [Hernandez Bennetts et al. (2012)](https://doi.org/10.3389/fneng.2011.00020) prefer mapping to bio-inspired search. A drone-borne electronic nose matched a human odour panel within a factor of four ([Burgués et al. 2022](https://doi.org/10.1016/j.scitotenv.2022.157290)). A sensor array alarmed sooner than smoke detectors, at 85 % sensitivity four months after calibration ([Solórzano et al. 2022](https://doi.org/10.1016/j.snb.2021.130961)).

> **Path A · Scentience ODK (recommended)**
>
> At [O2](odk-track.md#o2), log the ammonia, methane and CO₂ outputs, with temperature and humidity, at one outdoor spot for several days. At [O6](odk-track.md#o6), repeat a walked transect, logging position separately. Fixed gives continuity, mobile coverage: compare.
{: .odk-box}

> **Path B · Independent reference build**
>
> House the build as in [Variant 10](derivative-projects.md); repeat the [stage B6](build/b6-base-electronics.md) eight-hour run in a sheltered outdoor spot.
{: .build-box}

**Capstone idea.** A temperature-and-humidity correction fitted in week 1 keeps the week-2 baseline inside a pre-declared band.

[![Two weeks of temperature and humidity above a sensor baseline that follows them; a correction fitted on week 1 holds the baseline inside a declared band in week 2.](assets/figures/applications-weather-baseline.svg)](assets/figures/applications-weather-baseline.svg)

*Synthetic data. As logged, the baseline is inside the band for 31 % of week 2. The week-1 correction keeps it inside for 98 %, yet it creeps upward: drift that the weather does not explain.*

## 9 · Scene understanding for home and service robots
{: #embodied-ai}

**The problem.** A robot may recognise a kitchen at a glance. How would it know that the milk had turned? Scent could help it infer what happened, confirm where it is, or identify the object responsible.

**What must be measured.** A scene label, or an odour matched to an object in view, within the seconds a robot spends at one viewpoint (order of magnitude).

**Why it is hard.** Gas alone says little about objects ([Module 19](modules/19-multimodal-fusion.md)). Paired image–scent data at the scale of image datasets do not exist ([France 2026](https://arxiv.org/abs/2607.17559), preprint); shared benchmarks are missing ([France et al. 2025](https://arxiv.org/abs/2506.00398), position preprint).

**Evidence so far.** [Monroy et al. (2018)](https://doi.org/10.3390/s18124174) ranked candidate gas sources among recognised objects. [Park et al. (2026)](https://doi.org/10.1109/LRA.2026.3746162) feed vision-language semantics into a source search. COLIP-2, the France (2026) preprint, embeds olfaction, vision and language in one space; its results are self-reported.

> **Path A · Scentience ODK (recommended)**
>
> At [O7](odk-track.md#o7), prepare twenty held-out scenes with an instructor-annotated source object. Score the kit's [documented vision-language model](odk.md#add-a-model) against a fixed simple rule. Its output is a prediction to evaluate, never ground truth.
{: .odk-box}

> **Path B · Independent reference build**
>
> The [stage B8](build/b8-four-element-array.md) array plus a camera, fused as in [Lab 11](labs/11-fusing-vision-gas-and-wind.md): ethanol or acetone among look-alike containers.
{: .build-box}

**Capstone idea.** On 20 held-out scenes, gas with vision names the source object more often than vision alone; the interval on the difference excludes zero.

## 10 · Scent for people: quality control and olfactory displays
{: #scent-for-people}

**The problem.** In flavour and fragrance quality control, as in olfactory displays, we want to know what a person perceives. We need a panel to judge that. A concentration alone cannot tell us.

**What must be measured.** Human descriptors: intensity, pleasantness, character. Detection thresholds span ppt to ppm between molecules; a sniff lasts about a second (order of magnitude, illustrative).

**Why it is hard.** People disagree: receptor genetics alters perceived intensity and pleasantness ([Trimmer et al. 2019](https://doi.org/10.1073/pnas.1804106115)). A panel has a noise ceiling ([Module 18](modules/18-human-machine-alignment.md)). [Parma et al. (2026)](https://doi.org/10.1016/j.tifs.2026.105545), a commentary, call for reusable chemosensory data.

**Evidence so far.** On 400 new molecules, a structure-based model matched the panel mean better than the median panellist ([Lee et al. 2023](https://doi.org/10.1126/science.ade4401)). [Nozaki & Nakamoto (2018)](https://doi.org/10.1371/journal.pone.0198475) predicted descriptors from mass spectra. [Nakamoto & Yoshikawa (2006)](https://doi.org/10.1093/ietfec/e89-a.11.3327) built a display blending eight component odours for film.

> **Path A · Scentience ODK (recommended)**
>
> At [O7](odk-track.md#o7), record repeated sessions of permitted stimuli that appear in a public ratings dataset. Compare the kit's channel vectors with those ratings as in [Lab 10](labs/10-aligning-with-human-ratings.md). Convene no panel; compound labels are not descriptors.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B8](build/b8-four-element-array.md) gives four numbers per run; [Lab 10](labs/10-aligning-with-human-ratings.md) compares them with a synthetic panel over six stimuli.
{: .build-box}

**Capstone idea.** On a held-out day, array and panel dissimilarities correlate above both a shuffled-label and a humidity-only baseline, reported beside the noise ceiling.

## Choosing a capstone

Pick the case whose first experiment you can run this month, not the one with the largest promise.

Each capstone idea sets its pass mark as a count, and a small count leaves a wide interval.

[![Six counts, each drawn as a dot with its 95 % Wilson interval: 9 of 10, 8 of 10, 2 of 10, 17 of 20, 1 of 20 and, for scale, 90 of 100.](assets/figures/applications-pass-marks.svg)](assets/figures/applications-pass-marks.svg)

*Calculated: 95 % Wilson intervals. With ten trials each, the intervals for blanks and for low samples in case 6 still overlap.*

| You have | Start from | Write first |
| --- | --- | --- |
| A kit and a week | Cases [4](#indoor-air), [5](#food) or [8](#environment): stationary, ambient | Sections 1 to 3 of the [design dossier](design-studio.md) |
| A kit and a robot, or a simulator | Cases [1](#leak-localisation), [2](#emergency-response) or [9](#embodied-ai) | A [benchmark card](benchmark-card.md) with start positions and a plain-sweep baseline |
| Two kits, or two build units | Case [3](#industrial-networks) | The clock and baseline cross-check, before any event |
| The reference build at B7 or B8 | Cases [4](#indoor-air), [6](#breath) or [7](#trace-detection), with benign surrogates | A critical value from blanks, then the dossier |
| Data only | Cases [6](#breath), [7](#trace-detection) and [10](#scent-for-people) as evidence reviews; case [3](#industrial-networks) on the synthetic file | One evidence table per paper |

Every route ends in the [capstone studio](labs/08-capstone-studio.md): one declared change, one baseline, one held-out test, defended before reviewers.

> **How to read a claim**
>
> Six questions for any application paper. Which requirement was fixed before the test: concentration, time, false-alarm rate? Was the reference independent of the sensor: a surveyed source, a reference instrument, a panel? Was the test site, day, device or person new? Which simple baseline was beaten: a sweep, a threshold, humidity alone, the calendar? How many independent trials, and how many failed? Is the evidence simulation, bench or field?
{: .claim-box}

> **Key papers**
>
> - Lilienthal, Loutfi & Duckett (2006), [Airborne chemical sensing with mobile robots](https://doi.org/10.3390/s6111616), *Sensors* 6, 1616–1678.
> - Fan, Hernandez Bennetts, Schaffernicht & Lilienthal (2019), [Towards gas discrimination and mapping in emergency response scenarios using a mobile robot with an electronic nose](https://doi.org/10.3390/s19030685), *Sensors* 19, 685.
> - Burgués & Marco (2020), [Environmental chemical sensing using small drones: a review](https://doi.org/10.1016/j.scitotenv.2020.141172), *Sci. Total Environ.* 748, 141172.
> - Hutchinson, Oh & Chen (2017), [A review of source term estimation methods for atmospheric dispersion events using static or mobile sensors](https://doi.org/10.1016/j.inffus.2016.11.010), *Inf. Fusion* 36, 130–148.
> - Persily (2022), [Development and application of an indoor carbon dioxide metric](https://doi.org/10.1111/ina.13059), *Indoor Air* 32(7).
> - Loutfi, Coradeschi, Mani, Shankar & Rayappan (2015), [Electronic noses for food quality: a review](https://doi.org/10.1016/j.jfoodeng.2014.07.019), *J. Food Eng.* 144, 103–111.
> - Banga, Paul, France, Micklich, Cardwell, Micklich & Prasad (2022), [E.Co.Tech-electrochemical handheld breathalyzer COVID sensing technology](https://doi.org/10.1038/s41598-022-08321-x), *Scientific Reports* 12, 4370.
> - Furton & Myers (2001), [The scientific foundation and efficacy of the use of canines as chemical detectors for explosives](https://doi.org/10.1016/S0039-9140%2800%2900546-4), *Talanta* 54, 487–500.
> - Banga, Paul, Muthukumar & Prasad (2020), [Characterization of room-temperature ionic liquids to study the electrochemical activity of nitro compounds](https://doi.org/10.3390/s20041124), *Sensors* 20, 1124.
> - Monroy, Ruiz-Sarmiento, Moreno, Galindo & Gonzalez-Jimenez (2019), [Olfaction, vision, and semantics for mobile robots. Results of the IRO project](https://doi.org/10.3390/s19163488), *Sensors* 19, 3488.
> - France, Peddi, Dennler & Daescu (2025), [Position: olfaction standardization is essential for the advancement of embodied artificial intelligence](https://arxiv.org/abs/2506.00398), arXiv:2506.00398. Position preprint.
> - France (2026), [COLIP-2: olfaction-vision-language embeddings](https://arxiv.org/abs/2607.17559), arXiv:2607.17559. Preprint and model card.
> - Lee, Mayhew, Sanchez-Lengeling et al. (2023), [A principal odor map unifies diverse tasks in olfactory perception](https://doi.org/10.1126/science.ade4401), *Science* 381, 999–1006.
> - Nakamoto & Yoshikawa (2006), [Movie with scents generated by olfactory display using solenoid valves](https://doi.org/10.1093/ietfec/e89-a.11.3327), *IEICE Trans. Fundamentals* E89-A, 3327–3332.
{: .key-papers}
