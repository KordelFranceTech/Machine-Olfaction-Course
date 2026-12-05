---
layout: course
title: "The ODK route"
section: build
kicker: "Start here · A ready-made sensor in place of a bench build"
meta: "Do the experiments with the Scentience Olfactory Development Kit; keep the modules for the reasoning"
math: true
---

You do not have to build a sensor to do the experiments in this course. The **Scentience Olfactory Development Kit (ODK-1)** is a ready-made research instrument: several chemical sensors in one unit, a phone app, and open client libraries. This page shows where it stands in for bench work, and where it does not.

[![Grid of the ten build stages against three routes: the bench build makes hardware from B1 to B9, the ODK route uses synthetic data for B1 to B4 and a kit for B5 to B9, and the data-only route uses synthetic data throughout.](assets/figures/odk-routes.svg)](assets/figures/odk-routes.svg)

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Three routes

| Route | You need | You do |
| --- | --- | --- |
| Bench build | A bench, a potentiostat, about a semester | Every stage in hardware |
| ODK | A kit, a computer with Bluetooth, a developer key | Stages B5 to B9 and the labs on your own recordings; B1 to B4 on their synthetic data |
| Data only | A laptop | Every stage on its synthetic dataset |

The routes mix. A class can share two kits for Part 5 while one group builds the film.

## What the kit gives you

From the vendor's public pages, checked 4 December 2026: the [product page](https://scentience.ai/product), the [API documentation](https://scentience.github.io/docs-api/) and the [Python client](https://pypi.org/project/scentience/).

| You get | Which means |
| --- | --- |
| Several chemical sensors in one unit | An array without stage B8's carrier and switch |
| Temperature, humidity and pressure in every record | The conditions of [Module 01](modules/01-molecules-and-measurement.md) and [Module 08](modules/08-humidity-filtration-and-conditioning.md) are logged for you |
| A device identifier and a timestamp in every record | Two kits can share one clock, as stage B9 needs |
| A Python client that streams, logs and exports CSV | No firmware to write at stage B6 |
| A phone app with a live display | A quick look before you write any code |

A record is a set of keys and values. `UID` and `TIMESTAMP` come first. Keys that start `ENV_` are the conditions. Each gas channel is keyed by its formula, for example `C2H5OH`, `CO2` or `VOC`. A channel that reads zero is left out of the record.

Which channels your kit reports depends on its sensors and firmware. Print one record and read the keys.

## Record a session

Scentience supplies the developer key and the characteristic identifier when you register. Keep both in environment variables, not in your code.

```python
import os, time
import scentience as scn

with scn.ScentienceDevice(api_key=os.environ["SCENTIENCE_API_KEY"]) as kit:
    kit.connect_ble(char_uuid=os.environ["SCENTIENCE_CHAR_UUID"])
    print(kit.sample_ble())                 # one record: read the keys
    kit.stream_ble(callback=lambda record: None)
    time.sleep(600)                         # ten minutes
    kit.stop_stream()
    kit.export_csv("session.csv")
```

This follows the client's published documentation for version 2.2. Check the documentation for the version you install.

Then load it the way the course loads every dataset: time in seconds, one column a channel.

```python
import pandas as pd

log = pd.read_csv("session.csv")
when = pd.to_datetime(log["TIMESTAMP"], utc=True)   # fails loudly if a stamp cannot be read
log["time_s"] = (when - when.iloc[0]).dt.total_seconds()
skip = ("UID", "TIMESTAMP", "time_s")
gas = [c for c in log.columns
       if c not in skip and not c.startswith(("ENV_", "BATT_", "STATUS_"))]
log[gas] = log[gas].fillna(0.0)             # an absent channel read zero
```

[![Block diagram: a kit sends readings over Bluetooth to a Python client, which exports a CSV file; the reference build's own log and the synthetic datasets feed the same analyses.](assets/figures/odk-data-flow.svg)](assets/figures/odk-data-flow.svg)

## Stage by stage

| Stage | With the kit |
| --- | --- |
| [B0](build/b0-model-and-parts.md) Model and parts | Do the model as written. It describes any sensor limited by diffusion. Your parts list is the kit, a closed box and a pipette |
| [B1](build/b1-potentiostat-check.md)–[B4](build/b4-cartridge-and-contacts.md) Potentiostat, film, potential, cartridge | Nothing to build. A finished instrument has made these choices in its own way. Work the synthetic datasets to learn what the choices are |
| [B5](build/b5-sampling-path.md) Sampling path | Step the kit between clean air and a vapour. Measure its $$t_{90}$$, then the delay of any tube or box you put ahead of it |
| [B6](build/b6-base-electronics.md) Base electronics | Stream for eight hours. Audit the timestamps for gaps, and the battery keys for sag |
| [B7](build/b7-calibration.md) Calibration | The same protocol on one channel: twenty blanks, five levels, a detection limit, a second day |
| [B8](build/b8-four-element-array.md) Four-element array | The kit's channels are the array. Build the response matrix and test on a day the model has not seen |
| [B9](build/b9-two-units-on-a-mobile-base.md) Two units on a mobile base | Two kits on one connection, told apart by `UID`. Measure the lag, then search |

## Known levels without a gas line

Calibration needs known concentrations. The bench route blends flows. With a kit, a closed box is enough: the static volumetric method.

Put the kit and a small fan in a box of volume $$V$$. Inject a volume $$v$$ of liquid through a port and let it evaporate. The amount fraction is

$$ x = \frac{v\,\rho}{M}\cdot\frac{RT}{pV} $$

For ethanol, $$\rho = 0.789$$ g/mL and $$M = 46.07$$ g/mol. At 25 °C and 1 atm, 1 µL in a 10 L box gives 42 ppm.

| Ethanol injected into 10 L | Level at 25 °C |
| --- | --- |
| 1 µL | 42 ppm |
| 5 µL | 210 ppm |
| 12 µL | 500 ppm |
| 24 µL | 1,000 ppm |
| 48 µL | 2,000 ppm |

The kit's own pressure and temperature keys give $$p$$ and $$T$$. Vapour sticks to plastic walls and leaks through lids, so watch for a falling plateau: [Module 09](modules/09-sample-storage-and-modularity.md) measures that loss. Choose levels inside the range the kit's documentation gives for the channel.

## What the kit does not replace

- **The reasoning.** The modules explain why any chemical sensor responds, drifts and saturates. Read them all.
- **Your own calibration.** Treat each channel as a response to calibrate, not as a certified concentration. Stage B7 applies unchanged.
- **Honest validation.** Blanks, a second day and a held-out test are needed with any instrument.
- **The course's numbers.** Worked values on these pages belong to the reference build. A kit gives different ones. Record yours.

> **Safety**
>
> The vendor sells the kit for research use only, under a research agreement. Read it. Like the reference build, a kit is not a medical device here and is never used on people. Use the course's benign vapours. Ethanol is flammable: stay at or below 2,000 ppm in the box, about 6 % of its lower flammable limit of 3.3 %, and keep sparks, heaters and brushed motors out of it. See [scope and safe use](responsible-innovation.md).
{: .safety-box}

## Check yourself

1. You inject 10 µL of ethanol into a 20 L box at 20 °C and 1 atm. What level results?

   <details markdown="1"><summary>Answer</summary>

   $$10\ \mu\mathrm{L} \times 0.789 = 7.89$$ mg, or $$1.71 \times 10^{-4}$$ mol. At 20 °C a mole of gas fills 24.06 L, so the vapour is 4.12 mL in 20 L: 206 ppm.
   </details>

2. A kit's ethanol channel is absent from 40 of 600 records in a session. What does that mean, and what must the analysis do?

   <details markdown="1"><summary>Answer</summary>

   The channel read zero in those records, because a zero channel is not sent. Fill the gaps with zero before averaging. Dropping them would bias every mean upwards.
   </details>

3. Which stages can a kit not teach, and how do you cover them?

   <details markdown="1"><summary>Answer</summary>

   B1 to B4: the potentiostat, the film, the operating potential and the cartridge. They are sealed inside a finished instrument. Work their synthetic datasets, and read Modules 04 to 06 and 09.
   </details>
