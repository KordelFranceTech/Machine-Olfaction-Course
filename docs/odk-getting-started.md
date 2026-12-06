---
layout: course
title: "ODK: Getting Started"
kicker: "Scentience ODK · Quick start"
meta: "What the kit does, which API to use when, and ten applications that do not need the course"
description: "Get started with the Scentience Olfactory Development Kit (ODK): what it senses, which API to use when, and ten applications you can run or prototype in hours without taking the whole course."
---

<div class="odk-lead" markdown="1">

![The Scentience ODK: a compact black cylinder with a perforated top.](assets/scenes/scentience-odk.webp){: .odk-photo width="1680" height="1656"}

The **Scentience Olfactory Development Kit (ODK)** is a ready-to-use olfactory sensor with a mobile app, four APIs and a family of AI models.

This page is a shortcut, and it stands apart from the course. Everything on it needs a kit, a phone and, for some applications, a few lines of Python. Each application ends with a link to the part of the course that explains why it works.

- **Senses** temperature, humidity and a set of gas channels
- **Records** in the app and exports a file that stays with you
- **Streams** to Python, C++, Rust and web programs
- **Interprets** readings with models in the app, on your computer or hosted
- **Simulates** a plume search before any robot moves

</div>

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What the ODK does

| Capability | What you get |
| --- | --- |
| Environment | Temperature and relative humidity with every reading; pressure where the interface reports it |
| Gas channels | Ammonia, ethanol, carbon monoxide, carbon dioxide, nitric oxide, nitrogen dioxide, hydrogen, hydrogen sulfide, methane, propane and butane. More are being qualified for over-the-air updates |
| App | Live readings, local recording and export on iOS and Android. The main features work offline |
| Streaming | JSON messages, each with a device identifier and a timestamp, over Bluetooth Low Energy or a network socket |
| Several kits | One script reads several kits at once and tells them apart by identifier |
| AI in the app | An Olfaction-Vision-Language Model (OVLM) that runs on the phone, with no key and no upload |
| AI on your computer or hosted | COLIP embeddings that place a smell and an image in one vector space; hosted calls that turn a molecule into odour words or find the part of a photo that explains a smell |
| Simulation | Plume and navigation environments on the Gymnasium interface, and an Isaac Sim integration |

The ODK is a general olfactory sensor, not a laboratory analytical instrument. A labelled channel is an output to investigate: its name alone does not establish what is in a mixture or how much. Check [which channels your firmware reports](odk.md#what-you-can-observe) and note the units your app shows.

## Which API, when

Start with the app. Move to Bluetooth when you want a script. Move to Sockets when readings have to cross a network or the kit rides on a robot. Add a model when a number is not the answer your user needs.

[![Six jobs matched to six interfaces: the mobile app for a first look and an export; the Bluetooth API for a short script; the Sockets API for a networked application or a ground robot; the UAV Sockets API for flight; the models for words, vectors and regions of a photo; the simulation environments for practice before hardware.](assets/figures/odk-start-interfaces.svg)](assets/figures/odk-start-interfaces.svg)

| Interface | Use it when | Start here |
| --- | --- | --- |
| Mobile app | You want a first look, a recording or an export, with no code | [Apple App Store](https://apps.apple.com/us/app/scentience/id6741092923) · [Google Play](https://play.google.com/store/apps/dev?id=5242173009526285545&hl=en-US) |
| Bluetooth API | Your computer is near the kit and a short script should read it. Also the quickest way to read several kits | [Bluetooth API](https://scentience.github.io/docs-api/ble-api) |
| Sockets API | Readings must reach an application over a network, or the kit rides on a ground robot | [Sockets API](https://scentience.github.io/docs-api/sockets-api) |
| UAV Sockets API | The kit flies. It adds olfactory readings, and commands that start and stop navigation by scent, to an ordinary set of flight commands | [UAV Sockets API](https://scentience.github.io/docs-api/sockets-uav-api) |
| Models | You want meaning: odour words, a joint smell-and-image vector, or the region of a photo that explains a smell | [Model serving](https://scentience.github.io/docs-api/model-serving-api) · [OVLM card](https://scentience.github.io/docs-api/model-cards-ovlm_embedded) · [COLIP card](https://scentience.github.io/docs-api/model-cards-embeddings_small) |
| Simulation environments | You have no hardware yet, or want to rehearse a search before a robot moves | [Environments](https://scentience.github.io/docs-api/envs-overview) · [Isaac Sim integration](https://github.com/Scentience/scentience-isaacsim) |

The Bluetooth and Sockets APIs are documented for [Python](https://pypi.org/project/scentience/), [Rust](https://crates.io/crates/scentience), [C++](https://scentience.jfrog.io/ui/packages/conan:%2F%2Fscentience) and [JavaScript](https://www.npmjs.com/package/scentience) clients; check which transports your installed version supports. Every coding interface needs an API key; the [access keys page](https://scentience.github.io/docs-api/access-keys) says how to get one. The models inside the app need none.

## Before you start

1. **Make one recording.** Install the app, power the kit, connect, and record ten minutes of room air. [Make your first recording](odk.md#make-your-first-recording) has the five steps.
2. **For the scripts, install the client.** Run `pip install scentience`, then put your key and characteristic identifier in the environment variables `SCENTIENCE_API_KEY` and `SCENTIENCE_CHAR_UUID`. Keep them out of notebooks and shared files.
3. **Write down what happens.** Note the time of every event as you record. An unlabelled bump in a plot is a puzzle a week later.

> **Safety and scope**
>
> These are prototypes for learning and research. The kit and its models are not a safety alarm or a medical device, and the model cards rule out safety-critical use and covert monitoring. Use everyday sources: room air, food, drink and plants. Never release a gas or a solvent to get a signal. Keep the kit dry and its air openings clear.
{: .safety-box}

The code on this page follows the published package documentation. It has not been run against a physical kit for this edition, so check the documentation for the version you install.

## Ten applications

They run in order of effort. The first three need only the app. The times are planning estimates.

[![Grid of the ten applications against the app, the Bluetooth API, the Sockets API, the UAV Sockets API, the models and the simulation environments, with an estimated time to a first result for each.](assets/figures/odk-start-ten-applications.svg)](assets/figures/odk-start-ten-applications.svg)

## 1 · Room-air diary
{: #room-air-diary}

**Uses:** the app · **First result:** 10 minutes
{: .app-facts}

People exhale carbon dioxide, so the CO₂ channel should climb while a room is occupied and fall when it empties. Leave the kit on a desk through a meeting, a class or a night, and record. Export the file and plot CO₂, temperature and humidity against time. Mark when people arrived, when a window opened and when the room emptied.

**Go deeper:** [Indoor air quality](applications.md#indoor-air) · [Your first ODK dataset](odk-data.md) · [O0](odk-track.md#o0)–[O2](odk-track.md#o2)

## 2 · Ventilation rate of a room
{: #ventilation-rate}

**Uses:** the app and six lines of Python · **First result:** 1 hour
{: .app-facts}

When everyone leaves a room, CO₂ falls towards the outdoor level at the room's air-change rate. Start recording as the room empties, leave doors and windows as they are, and stop after an hour. On a logarithmic axis the excess over outdoors is a straight line, and its slope is the rate.

```python
import numpy as np
import pandas as pd

log = pd.read_csv("room-emptied.csv")               # rename the columns to match your export
when = pd.to_datetime(log["TIMESTAMP"])
hours = (when - when.iloc[0]).dt.total_seconds() / 3600
excess = log["CO2"] - 426                            # outdoor level, in the units of your export
fit = excess > 0.1 * excess.iloc[0]                  # stop before the excess sinks into the noise
rate = -np.polyfit(hours[fit], np.log(excess[fit]), 1)[0]
print(f"{rate:.2f} air changes per hour")
```

[![Two charts of carbon dioxide in an emptied room at air-change rates of 0.5, 1 and 2 per hour: the level falling towards 426 ppm outdoors, and the excess over outdoors as straight lines on a logarithmic axis.](assets/figures/applications-co2-decay.svg)](assets/figures/applications-co2-decay.svg)

*Calculated, not recorded: a room left at 1,500 ppm, at three example air-change rates. The band is 1 per hour ± 20 %.*

Better than 426: record outdoors for five minutes with the same kit and subtract that mean. The rate depends only on the shape of the curve, so it survives a CO₂ scale that is slightly off. It does assume an empty, well-mixed room.

**Go deeper:** [Indoor air quality](applications.md#indoor-air) · [Module 11](modules/11-calibration-and-uncertainty.md) for the uncertainty of a fitted slope

## 3 · Fermentation and ripening time-lapse
{: #fermentation-and-ripening}

**Uses:** the app · **First result:** an evening for dough, a week for fruit
{: .app-facts}

Yeast turns sugar into carbon dioxide and ethanol. Ripening fruit breathes out CO₂ and a changing mix of volatile compounds. Put the kit beside a bowl of rising dough, or a banana, under an upturned storage box and record. Then record the empty box for the same length of time. The difference between the two recordings is your signal. For fruit, record fifteen minutes at the same hour each day.

Keep the kit off the food, and stop if condensation forms.

**Go deeper:** [Food freshness, ripening and spoilage](applications.md#food) · [O3](odk-track.md#o3) · [Module 09](modules/09-sample-storage-and-modularity.md) on headspace

## 4 · Tell two smells apart
{: #tell-two-smells-apart}

**Uses:** app exports, or the Bluetooth API · **First result:** three short days
{: .app-facts}

Choose two everyday things, such as coffee and tea. Record each one five times a day for three days, with a room-air recording before each. Reduce every recording to one row: the mean of each channel, minus the mean of the room air before it. Train on days 1 and 2 and test on day 3.

```python
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rows = pd.read_csv("sessions.csv")                  # one row per recording: channels, label, day
channels = [c for c in rows.columns if c not in ("label", "day")]
train, test = rows[rows.day < 3], rows[rows.day == 3]   # hold out the whole of day 3

model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
model.fit(train[channels], train.label)
print("accuracy on the held-out day:", model.score(test[channels], test.label))
```

[![Two ways to split three days of recordings, three sessions a day. Left: rows shuffled, so every session has rows on both sides of the split. Right: days 1 and 2 used for training and the whole of day 3 held out for the test.](assets/figures/odk-held-out-day.svg)](assets/figures/odk-held-out-day.svg)

*Hold out a whole day. Shuffled rows let the model recognise the day, not the smell.*

Run it again with only temperature and humidity as inputs. If that scores as well, the model has learned the kettle and not the coffee. Drop any channel that is missing from some recordings.

**Go deeper:** [O4](odk-track.md#o4) · [Lab 06](labs/06-drift-and-validation.md) · [Module 15](modules/15-machine-learning-and-domain-shift.md)

## 5 · A scent trigger
{: #scent-trigger}

**Uses:** the Bluetooth API · **First result:** 1 hour
{: .app-facts}

Stream one channel, learn its baseline from the first 120 readings, and act when three readings in a row sit more than five standard deviations above it. The action is yours: send a notification, switch on a fan, start a camera.

[![Synthetic data: one channel over 20 minutes with a 4-minute baseline window, a dashed threshold 5 standard deviations above the baseline mean, a single stray reading that is ignored, and an event at 12 minutes that triggers on its third reading above the threshold.](assets/figures/odk-start-scent-trigger.svg)](assets/figures/odk-start-scent-trigger.svg)

*Synthetic data, not a kit recording. Requiring three readings in a row keeps one stray reading from firing the trigger.*

```python
import os, statistics, time
import scentience as scn

CHANNEL, baseline, streak = "CO2", [], 0

def on_sample(reading):
    global streak
    value = reading.get(CHANNEL)
    if value is None:                                # this reading has no such channel
        return
    if len(baseline) < 120:                          # learn the baseline first
        baseline.append(float(value))
        return
    limit = statistics.mean(baseline) + 5 * statistics.stdev(baseline)
    streak = streak + 1 if float(value) > limit else 0
    if streak == 3:
        print(reading["TIMESTAMP"], CHANNEL, value, "is above the baseline")   # your action here

with scn.ScentienceDevice(api_key=os.environ["SCENTIENCE_API_KEY"]) as kit:
    kit.connect_ble(char_uuid=os.environ["SCENTIENCE_CHAR_UUID"])
    kit.stream_ble(callback=on_sample)
    time.sleep(1800)
    kit.stop_stream()
    kit.export_csv("trigger-session.csv")
```

If the baseline is perfectly flat, its standard deviation is zero; set the smallest rise worth acting on by hand. This is a convenience trigger, not an alarm.

**Go deeper:** [Module 11](modules/11-calibration-and-uncertainty.md) on detection decisions · [Module 14](modules/14-signal-processing-and-features.md) · [O5](odk-track.md#o5)

## 6 · Two kits, one source
{: #two-kits-one-source}

**Uses:** the Bluetooth API and two kits · **First result:** an afternoon
{: .app-facts}

Place two kits a metre apart. Half a metre beyond one of them, uncover a source the kit has already responded to; a jar of sourdough starter works if application 3 did. One script reads both kits, and the nearer one should rise first and higher.

```python
kit.connect_ble(char_uuid=os.environ["SCENTIENCE_CHAR_UUID"], device_uids=["KIT-A", "KIT-B"])
kit.stream_ble(callback=lambda r: print(r["UID"], r["TIMESTAMP"], r.get("CO2")))
```

[![Synthetic data: the change from baseline on two kits after a source is uncovered. The kit 0.5 metres away rises first and levels off higher; the kit 1.5 metres away rises 41 seconds later and lower.](assets/figures/odk-start-two-kits.svg)](assets/figures/odk-start-two-kits.svg)

*Synthetic data, not a kit recording. The gap between first rises is the quantity a robot with two sensors can steer by.*

Then swap the kits and repeat. If the same serial number always rises first, you have measured a difference between kits, not a direction.

**Go deeper:** [Module 16](modules/16-olfaction-and-active-sampling.md) · [Lab 07](labs/07-plume-and-timing.md) · [O6](odk-track.md#o6)

## 7 · A rover that follows its nose
{: #rover}

**Uses:** the Sockets API and any small ground robot · **First result:** a weekend
{: .app-facts}

Mount the kit at the front of the robot with its air openings clear, and stream readings to the robot's computer. Try the obvious rule first: keep going while the reading rises, turn when it falls. Expect it to struggle, because a plume is a set of drifting patches, not a smooth hill. Then give the robot the wind direction and switch to surge-and-cast: drive upwind while in contact, sweep crosswind when contact is lost.

[![Trajectories of two search rules in one synthetic plume: surge-and-cast reaches the source, compare-and-turn wanders.](assets/figures/nav-search-strategies.svg)](assets/figures/nav-search-strategies.svg)

*Synthetic data from [Module 17](modules/17-navigation-by-scent.md). Same plume and same sensor; only the rule differs.*

Measure the delay of your whole chain first; application 6 gives it. A robot moving at speed $$v$$ with delay $$\tau$$ reads air from a distance $$d = v\tau$$ behind it, so drive slowly. Score every rule against a robot that ignores the sensor.

**Go deeper:** [Lab 09](labs/09-search-strategies.md) · [Module 17](modules/17-navigation-by-scent.md) · [O6](odk-track.md#o6)

## 8 · Drone search, simulated first
{: #drone-search}

**Uses:** the simulation environments, then the UAV Sockets API · **First result:** a day in simulation
{: .app-facts}

The [plume environments](https://github.com/Scentience/scentience-plume-envs) follow the Gymnasium interface, so any agent that speaks it can practise plume tracking with no hardware. Score a scripted rule such as surge-and-cast over a few dozen episodes. That score is the baseline a learned policy has to beat.

When a policy is worth flying, the UAV Sockets API adds scent to an ordinary command session. `oio` starts navigation by [olfactory inertial odometry](https://arxiv.org/abs/2506.02373) towards a named compound:

```text
> hello_scentience
< ok
> takeoff
< ok
> oio <compound>
< ok
> oiooff
< ok
> land
< ok
```

Fly only where you are allowed to, in a test space made for it. Track something that is already there, and never release a gas to give the drone a target.

**Go deeper:** [Gas-leak localisation](applications.md#leak-localisation) · [Lab 09](labs/09-search-strategies.md) · [O6](odk-track.md#o6)

## 9 · Ask what a smell means
{: #what-a-smell-means}

**Uses:** the models; the first step needs no kit · **First result:** 15 minutes
{: .app-facts}

A person describes a smell in words. A machine reports numbers. The models connect the two, in three steps of rising ambition:

1. **A molecule to words.** The hosted model takes a molecule written as a SMILES string and returns ranked odour descriptors. The package documentation shows citrus, terpenic, herbal and woody for limonene.
2. **A smell to a place in a photo.** `ground()` returns the regions of an image that best explain a smell. [Add a model](odk.md#add-a-model) has the call.
3. **A live reading to words.** The OVLM inside the app interprets readings on the phone, offline and with no key.

```python
import os
import scentience as scn

ovl = scn.OVLClient(api_key=os.environ["SCENTIENCE_API_KEY"])
result = ovl.embed_molecule("CC(=C)C1CCC(C)=CC1")            # limonene
print([d["descriptor"] for d in result["descriptors"]])
```

[![One molecule read two ways. Left: receptors, brain and words. Right: four families of transducer giving a resistance, a time course, a frequency or spectrum, and a colour or absorbed wavelength. A learned map joins the two, tested by held-out agreement.](assets/figures/m18-two-readers.svg)](assets/figures/m18-two-readers.svg)

*From [Module 18](modules/18-human-machine-alignment.md). The models on this page are learned maps of the kind in the bottom box.*

A model's answer is a prediction to score, not the truth about the air. The package marks the route from live kit readings to the hosted model as experimental.

**Go deeper:** [Module 18](modules/18-human-machine-alignment.md#models-built-to-bridge-the-two) · [Lab 10](labs/10-aligning-with-human-ratings.md) · [O7](odk-track.md#o7)

## 10 · Search places by smell and sight
{: #search-places}

**Uses:** COLIP on your computer and the Bluetooth API · **First result:** an afternoon
{: .app-facts}

Give a robot a memory of places that includes how they smell. In each place, take a photograph and a kit reading; `ColipModel` turns the pair into one vector. Store the vectors with their names. A new photograph and reading then find the nearest stored place. Install the model with `pip install "scentience[models]"`, and keep people out of the photographs.

```python
import numpy as np
import scentience as scn
from PIL import Image

model = scn.ColipModel.from_pretrained("colip-small-base")

def embed(photo, reading):
    values = [float(reading[k]) for k in sorted(reading) if k not in ("UID", "TIMESTAMP")]
    smell = (values + [0.0] * 138)[:138]                  # the documented input length
    return model.embed_numpy(Image.open(photo), smell)

def nearest(query, places):                               # places: {"kitchen": vector, ...}
    cosine = lambda v: float(query @ v / (np.linalg.norm(query) * np.linalg.norm(v)))
    return max(places, key=lambda name: cosine(places[name]))
```

The padding follows the package's own streaming example. Test on a second visit to each place, and repeat with the smell vector set to zeros. If the photograph alone does as well, smell has added nothing yet.

**Go deeper:** [Scene understanding for robots](applications.md#embodied-ai) · [Module 19](modules/19-multimodal-fusion.md) · [Lab 11](labs/11-fusing-vision-gas-and-wind.md)

## Where next

| You want | Go to |
| --- | --- |
| The method behind these applications | [Path A · Start with the ODK](odk.md), then the eight [ODK experiment stages](odk-track.md) |
| Ten engineering problems worked in depth | [Applications](applications.md) |
| The whole course | [Course home](index.md) |
| More example uses of the APIs | The [examples page](https://scentience.github.io/docs-api/examples) of the API documentation |
| To contribute data | [ScentNet](https://scentience.github.io/docs-api/scentnet), an open multimodal dataset collected with the [Sigma app](https://scentience.github.io/docs-api/sigma-app) |
| The limits of safe and fair use | [Scope and safe use](responsible-innovation.md) |

Capability basis: Scentience onboarding information supplied for this edition and the [public API documentation](https://scentience.github.io/docs-api/) as read on 5 December 2026. Interfaces, availability and access requirements can change.
