---
layout: course
title: "ODK experiment track"
section: odk
kicker: "Path A · From your first recording to an olfactory application"
meta: "Eight stages · local data · repeatable experiments · robotics and multimodal evaluation"
math: true
description: "Eight ODK experiment stages, O0 to O7, from a first app recording to a trustworthy dataset, a model that survives a new session, an application, a robot and a defended evaluation."
---

**Path A · Scentience ODK (recommended).** These activities accompany the existing modules and labs, connecting their scientific questions to a working Scentience ODK. You can use them as your hardware route or select individual activities alongside the reference build. Each stage produces an artefact another student can inspect. Begin with [the app setup](odk.md); the [course plan](curriculum.md) places the stages alongside the scientific modules.

The checkpoints below assess your experiment, not a promised level of ODK performance. A limitation or failed hypothesis is a useful result when the record explains it. Numerical examples in the B0–B9 bench track belong to that reference instrument and are not ODK specifications.

[![Two practical paths share scientific foundations: Path A uses the Scentience ODK; Path B builds an independent teaching instrument. Public data, replay and simulation support either path.](assets/figures/odk-routes.svg)](assets/figures/odk-routes.svg)

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## O0 · First app recording
{: #o0}

**Do:** power the kit, connect with the mobile app and record ten minutes of ordinary room air. Observe temperature, humidity and available compound outputs. Export the recording and reopen it locally. Note the location without personal identifiers, kit identifier, firmware/app versions, power arrangement and relevant nearby activity.

**Keep:** the untouched export and a short session log.

**Checkpoint:** the file opens, the readings cover the noted session, and you can distinguish a zero reading, an unavailable channel and a connection interruption. If the export does not distinguish them, mark that uncertainty rather than guessing.

**Read:** [Module 01](modules/01-molecules-and-measurement.md). No intentional chemical exposure is needed.

## O1 · A trustworthy dataset
{: #o1}

**Do:** work through [Your first ODK dataset](odk-data.md). Map the export's timestamp, device, session, temperature, humidity and selected channel fields into an explicit data dictionary. State time units and clock source; retain missing values. Inspect duplicate timestamps, reversals, gaps and the distribution of intervals within each device and session. Compare the row count and time span with your notes.

**Keep:** the original export, mapping, quality report and plots with units. Record all processing steps in code or a notebook.

**Checkpoint:** another student can reproduce the report from the original file and explain every excluded row. A transport interval is not the sensor's chemical response time. Separate device time, host receipt time and app display time where the interface makes them available.

**Read:** [Module 10](modules/10-electronics-and-embedded-systems.md), [Module 14](modules/14-signal-processing-and-features.md); [Lab 01](labs/01-units-and-measurement.md).

## O2 · Baseline and environment
{: #o2}

**Do:** repeat stationary recordings in two ordinary settings and on a second day. Allow the signal to settle according to the supplied operating guidance. Record temperature, humidity and handling events beside the channel values. Plot the time series before computing baseline location, scatter and drift. Separate within-session variation from changes between sessions.

**Keep:** paired environmental/channel plots, a table of repeat sessions and one explanation you can test next.

**Checkpoint:** identify at least one confounder and state what the recordings cannot resolve. An association with humidity is not proof that humidity caused the change; a room-air baseline does not establish a detection limit. Keep source labels independent of sensor predictions.

**Read:** [Modules 03](modules/03-transport-and-partitioning.md), [08](modules/08-humidity-filtration-and-conditioning.md) and [11](modules/11-calibration-and-uncertainty.md). Use [Lab 04](labs/04-calibration-and-uncertainty.md) to study calibration on known synthetic concentrations.

## O3 · Repeated response and recovery
{: #o3}

**Do:** predefine the event, baseline window, recovery window and analysis before collecting repeated trials. With an instructor-approved exposure protocol, alternate a reference condition and a controlled stimulus at least five times, logging the stimulus timing independently. Otherwise use the supplied response datasets and analyse repeated ambient events as observations only. Keep changes of airflow, position, temperature and humidity in the event log.

**Keep:** overlaid trials, a response/recovery summary, baseline drift and the cases where no stable response was measurable.

[![Synthetic data: five repeated trials overlaid on a time axis that starts at the independently logged stimulus, with baseline, stimulus and recovery windows marked. Four trials rise together about 5 seconds after the logged start and recover; one has no stable response. Two small panels give the response and the drifting baseline for each trial.](assets/figures/odk-repeated-trials.svg)](assets/figures/odk-repeated-trials.svg)

*Synthetic data, not a kit recording. Trial 4 is kept and marked, not dropped. The 5 s is the delay of the whole chain; the plot does not say which link caused it.*

**Checkpoint:** report the observed delay of the complete chain. Attribute delivery, instrument or logging contributions only where independent measurements identify them; otherwise state what remains unresolved. Estimate a response time only when the step timing and plateau are defined. Compare a sampling-path change only under matched stimulus conditions.

A liquid dose divided by a box volume gives a **nominal** concentration under assumptions about evaporation, mixing and losses. It does not by itself establish the concentration at the ODK. Absolute accuracy, selectivity and a detection limit require an independently characterised reference and an uncertainty budget. These are advanced extensions, not prerequisites for completing the track.

**Read:** [Modules 07](modules/07-sampling-and-fluidics.md), [09](modules/09-sample-storage-and-modularity.md) and [11](modules/11-calibration-and-uncertainty.md); [Labs 02](labs/02-transport-and-storage.md) and [07](labs/07-plume-and-timing.md).

## O4 · A model that survives a new session
{: #o4}

**Do:** define a modest application question, such as distinguishing two recorded settings. Collect repeated sessions on at least three days where possible. Reserve a complete day before choosing features; keep every event and its neighbouring samples together. Hold out whole devices only when testing transfer to unseen devices; a single kit can test transfer across days. Compare a simple baseline with a model using selected ODK channels. Also test an environment-only baseline to reveal temperature or humidity shortcuts.

[![Two ways to split three days of recordings, three sessions a day. Left: rows shuffled, so every session has rows on both sides of the split. Right: days 1 and 2 used for training and the whole of day 3 held out for the test.](assets/figures/odk-held-out-day.svg)](assets/figures/odk-held-out-day.svg)

*A concept picture with no scores. Shuffled rows put the neighbours of one event on both sides of the split. A reserved day asks the question this stage is named for.*

**Keep:** the split manifest, training-only preprocessing, baseline scores, held-out results and failure examples. State the number of independent sessions, not just the number of rows.

**Checkpoint:** report what changes when the test day, room or kit changes. A setting classifier is not proof of chemical identification. With only one kit, make no claim about transfer to other kits. If the dataset is too small, submit an exploratory result and a plan for more evidence.

**Read:** [Modules 13–15](modules/index.md); [Labs 05](labs/05-array-design.md) and [06](labs/06-drift-and-validation.md).

## O5 · Program an application
{: #o5}

**Do:** choose one [supported interface](odk.md#choose-an-interface), record its version and follow its documented acquisition example. Build a local logger or replay application that retains device identity, timestamps, channel units and missingness. Record connect/disconnect events and test how the application behaves when data stop arriving. Compare the saved file with what the interface received.

**Keep:** the small application, setup instructions without credentials, a schema and a short replayable recording.

**Checkpoint:** a second student can reproduce the analysis without a live kit. Live mode must distinguish stale data from a new observation. If credentials or hardware are unavailable, complete the replay mode and label live acquisition untested. Cloud inference is not required.

**Read:** [Module 10](modules/10-electronics-and-embedded-systems.md) and [Module 20](modules/20-system-design-and-evidence.md). Python, Rust, C++ and Web are alternative implementation routes; you need only one. The [API map](odk.md#find-the-right-api) says which interface fits which job.

## O6 · Put olfaction on a robot
{: #o6}

**Do:** first compare search policies in [Lab 09](labs/09-search-strategies.md) or the [Scentience Isaac Sim / Isaac Lab integration](https://github.com/Scentience/scentience-isaacsim). Keep simulated ground truth separate from observations available to the policy. The documented [plume and navigation environments](https://scentience.github.io/docs-api/envs-overview) and the [UAV Sockets API](https://scentience.github.io/docs-api/sockets-uav-api) are the matching entry points for training and for a vehicle. Then, if a robot and approved test setup are available, mount the ODK securely with clear airflow and collect stationary trials before moving trials. Log pose, gas, wind if available, and event times separately.

Choose speed using measured delay and the spatial smear $$d = v\tau$$. With two kits, identify each stream and measure clock offsets and response mismatch; sharing a receiver does not prove synchrony. Predefine success, time budget, start locations and failure conditions. Compare a simple search baseline across repeated trials.

> **Did you know?**
>
> [![Two bars: mice discriminate odour patterns fluctuating at up to 40 hertz; a miniature electronic nose encoded patterns switching at up to 60 hertz.](assets/figures/fact-fast-odour-patterns.svg){: .fact-art}](assets/figures/fact-fast-odour-patterns.svg)
>
> Mice can discriminate odour patterns that fluctuate at up to 40 Hz. In 2024 a miniature electronic nose classified odour pulses tens of milliseconds long and encoded patterns switching at up to 60 Hz. A plume carries information in its timing, which is why this stage has you measure your own chain's delay before you choose a speed.
>
> Source: [Ackels et al. 2021](https://doi.org/10.1038/s41586-021-03514-2), *Nature*; [Dennler et al. 2024](https://doi.org/10.1126/sciadv.adp1764), *Science Advances*.
> {: .fact-source}
{: .fact-box}

**Keep:** a map or trajectory, timing evidence, success/failure counts and a comparison with the baseline.

**Checkpoint:** state separately what was demonstrated in simulation, in stationary hardware and on a moving robot. A displayed plume or plausible trajectory is not ground truth for source position.

**Read:** [Modules 16–17](modules/index.md), [19](modules/19-multimodal-fusion.md); [Labs 07](labs/07-plume-and-timing.md), [09](labs/09-search-strategies.md) and [11](labs/11-fusing-vision-gas-and-wind.md).

## O7 · Evaluate OVLM and defend the result
{: #o7}

**Do:** choose a scene interpretation or source-localisation task. Begin with the app's edge OVLM; cloud inference is optional and requires its own access and deliberate data transfer. [Add a model](odk.md#add-a-model) shows the local embedding model and the hosted grounding call, which returns scored image regions for a smell. Record model/version, available input modes, sensor channels, image timing, predictions and latency. Where the interface permits it, compare gas-only, vision-only and combined predictions on the same held-out scenes. Otherwise compare the available model output with a fixed simple baseline and explain the missing ablation.

Define ground truth independently: for example, an instructor's source-location annotation in a controlled scene. Count incorrect and ambiguous results as well as successes. If model access is unavailable, use [Lab 11](labs/11-fusing-vision-gas-and-wind.md) and submit an evaluation plan without claiming measured OVLM performance.

**Keep:** the [design dossier](design-studio.md), representative failures, a latency/quality comparison and a reproducible analysis. Include data provenance, what stayed local and what was sent to a service.

**Checkpoint:** defend one bounded claim supported by your evidence, and one next experiment that could disprove it. [Lab 08](labs/08-capstone-studio.md) and the [assessment rubric](assessments/index.md) guide the final submission.

## Working without a kit

Use the labelled example in [Your first ODK dataset](odk-data.md) for O0–O2, existing synthetic lab data for O3–O4, replay for O5 and simulation for O6–O7. The methods can be assessed on every route. Synthetic work does not establish ODK behaviour; keep that distinction in filenames, plots and conclusions.

Read [scope and safe use](responsible-innovation.md) before any physical experiment. Ordinary ambient observations are sufficient to start; no stage requires generating the hazardous gases in the capability list.
