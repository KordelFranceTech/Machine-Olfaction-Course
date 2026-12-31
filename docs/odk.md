---
layout: course
title: "Start with the Scentience ODK"
section: odk
kicker: "Path A · Recommended · Your first recording"
meta: "A ready-to-use kit, a mobile app and a local data file"
description: "Start Path A with the Scentience Olfactory Development Kit (ODK): app setup, a first recording, an API map, first models and the route from a kit to a working olfactory application."
---

How much can a robot learn about its environment from the chemistry of the air around it? With the **Scentience Olfactory Development Kit (ODK)** you can begin to answer this question by making repeatable observations with the mobile app. The kit is ready to use, and you can add programming as you develop your own olfactory robotics application.

The ODK is a general olfactory sensor that quantifies representations of gases in the environment. It is not a laboratory analytical instrument. A labelled channel is an instrument output to investigate: its name alone does not establish the identity or concentration of every component of a mixture.

*Disclosure: Dr. Kordel K. France is founder of Scentience, which makes the ODK recommended on Path A. Path B and the data-only route need no Scentience product.*
{: .disclosure}

{% include odk-purchase.md %}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Make your first recording

1. **Install the Scentience app.** Use the [Apple App Store](https://apps.apple.com/us/app/scentience/id6741092923) for iOS or the [Google Play listing](https://play.google.com/store/apps/dev?id=5242173009526285545&hl=en-US) for Android.
2. **Power the ODK.** It arrives ready to use. Many users supply USB power from a compatible iPhone or Android device. Follow the supplied power instructions and use a suitable cable; supplying power over USB is separate from the app's Bluetooth connection.
3. **Connect and observe.** Enable Bluetooth and the permissions requested by the app. Confirm that the intended kit appears and that readings update. Record the device identifier, app version and firmware version where available.
4. **Record ten minutes of ordinary room air.** Leave the kit in one place, keep its air openings clear and note nearby activity. Observe temperature, relative humidity and the available compound channels. Room air is a baseline condition, not a certified zero gas.
5. **Export and reopen the file.** Keep the original export unchanged. Note its time range, field names and units before making a working copy. Follow [Your first ODK dataset](odk-data.md) to inspect it locally.

**First checkpoint:** another person can identify the kit, recording conditions, units and session boundaries from your file and notes. You do not need to manufacture a sensor, prepare a gas mixture or obtain a cloud-model key to complete this checkpoint.

The mobile app supports real-time monitoring, local recording and export. Scentience's onboarding information states that these recordings remain local and are not routed to an external database. Choosing a cloud API or sharing an export is a separate data transfer; record that choice in your experiment log. The [app listing](https://apps.apple.com/us/app/scentience/id6741092923) also describes on-device inference and offline use of its main features.

[![The ODK sends readings to a local app or SDK; an unchanged export and experiment notes lead to quality checks, analysis and a held-out evaluation. Cloud inference is a separate optional path.](assets/figures/odk-data-flow.svg)](assets/figures/odk-data-flow.svg)

## What you can observe

The onboarding capability list supplied for this edition includes temperature and humidity sensing and the following compound outputs. Check the channels actually available on your firmware and record the units shown by your app or SDK.

| Compound | Formula |
| --- | --- |
| Ammonia | NH₃ |
| Ethanol | C₂H₅OH |
| Carbon monoxide | CO |
| Carbon dioxide | CO₂ |
| Nitric oxide | NO |
| Nitrogen dioxide | NO₂ |
| Hydrogen | H₂ |
| Hydrogen sulfide | H₂S |
| Methane | CH₄ |
| Propane | C₃H₈ |
| Butane | C₄H₁₀ |

Scentience is calibrating and qualifying additional compounds for future over-the-air updates. Treat any update as a new experimental configuration: record its version and repeat the baseline and reference session before combining old and new data. The list above is a capability description, not a set of gases to release in a classroom. The [ODK track](odk-track.md) begins with ambient observations and provides a data-only alternative to controlled exposures.

Several labelled outputs may share information. Do not infer the number, arrangement or independence of physical sensing elements from the number of columns. Pressure and other metadata may be available through a particular interface; use them only when present and documented. If a calculation needs pressure and you have not measured it, state the assumed value and its effect.

## Choose an interface

Start with the app. Choose a development interface when you need reproducible acquisition, a local application or a robot integration.

| Interface | Entry point | Course use |
| --- | --- | --- |
| iOS and Android | [Apple](https://apps.apple.com/us/app/scentience/id6741092923) · [Google Play](https://play.google.com/store/apps/dev?id=5242173009526285545&hl=en-US) | First recording, live monitoring and export |
| macOS | [Scentience app](https://apps.apple.com/us/app/scentience/id6741092923) | Desktop observation and analysis workflow |
| Windows | Available from Scentience upon request | Ask about availability for your setup |
| Python | [PyPI: scentience](https://pypi.org/project/scentience/) | Scripted acquisition and analysis |
| Rust | [Crates.io: scentience](https://crates.io/crates/scentience) | Application integration |
| C++ | [Conan package](https://scentience.jfrog.io/ui/packages/conan:%2F%2Fscentience) | Application integration |
| Web | [NPM: scentience](https://www.npmjs.com/package/scentience) | Browser and web applications |
| NVIDIA Isaac Sim / Isaac Lab | [Scentience integration](https://github.com/Scentience/scentience-isaacsim) | Simulated olfaction and robotics experiments |

Use the [Scentience API documentation](https://scentience.github.io/docs-api/) for the installed version's examples, supported transports and access requirements. The Python package documentation currently requires developer credentials for BLE access; SDK access credentials and a cloud-model key serve different purposes. Obtain what your chosen interface requires through Scentience, keep credentials out of notebooks and shared files, and record package versions.

For Python, the published package documents sampling, streaming and CSV export. Its optional metadata and missing-field rules do not establish the schema of every mobile-app export. Inspect your own file before applying the [data workflow](odk-data.md); never turn all absent fields into zero by default. See the [Python package reference](https://pypi.org/project/scentience/).

## Find the right API

The [documentation site](https://scentience.github.io/docs-api/) organises the APIs by what you would like the kit to do. Once you have decided that, you can choose a transport.

[![Map of the Scentience developer stack: the ODK feeds the app, the Bluetooth API and the Sockets APIs; recordings and streams feed local embedding models, hosted models and simulation environments; all of them feed your application.](assets/figures/odk-api-map.svg)](assets/figures/odk-api-map.svg)

| You want to | Use | Start here | Course stage |
| --- | --- | --- | --- |
| Get credentials | Access keys | [Access keys](https://scentience.github.io/docs-api/access-keys) | [O5](odk-track.md#o5) |
| Read a kit from your own program | Bluetooth API | [Bluetooth API](https://scentience.github.io/docs-api/ble-api) | [O5](odk-track.md#o5) |
| Stream readings into an application | Sockets API, with Python, C++, web and Rust clients | [Sockets API](https://scentience.github.io/docs-api/sockets-api) | [O5](odk-track.md#o5) |
| Fly or drive with olfaction in the loop | UAV Sockets API | [UAV Sockets API](https://scentience.github.io/docs-api/sockets-uav-api) | [O6](odk-track.md#o6) |
| Train a search policy before touching hardware | Plume and navigation environments; Isaac Sim integration | [Environments](https://scentience.github.io/docs-api/envs-overview) | [O6](odk-track.md#o6) |
| Put smell, sight and language in one vector | Embedding models, small and large | [Model serving](https://scentience.github.io/docs-api/model-serving-api) | [O7](odk-track.md#o7) |
| Ask what a reading means, in words | OVLM, on the device or hosted | [OVLM model card](https://scentience.github.io/docs-api/model-cards-ovlm_embedded) | [O7](odk-track.md#o7) |
| Train your own model | ScentNet, an open multimodal dataset | [ScentNet](https://scentience.github.io/docs-api/scentnet) | [Module 15](modules/15-machine-learning-and-domain-shift.md) |

Worked examples for each interface are on the [examples page](https://scentience.github.io/docs-api/examples). Read the model cards before relying on a model: each states its training data, its evaluation and its intended use.

## Try a Python recording

For O5, this short example follows the [published Python client](https://pypi.org/project/scentience/). Install `scentience` in your project environment and set the developer key and characteristic identifier supplied for your access. Check the documentation for the version you install. This is a live-hardware example; use the [offline notebook](odk-data.md) first if the kit or credentials are unavailable.

```python
import os
import time
from pathlib import Path
import scentience as scn

output = Path("odk-session.csv")
if output.exists():
    raise FileExistsError("Choose a new filename to preserve the earlier recording.")

with scn.ScentienceDevice(api_key=os.environ["SCENTIENCE_API_KEY"]) as kit:
    kit.connect_ble(char_uuid=os.environ["SCENTIENCE_CHAR_UUID"])
    print(kit.sample_ble())  # Inspect the fields actually returned.
    try:
        kit.stream_ble(callback=lambda record: None)
        time.sleep(60)
    finally:
        kit.stop_stream()
        kit.export_csv(str(output))
```

Record which kit connected; when several are nearby, use the package's documented device-selection option. Keep the original export and inspect its fields, timing and missingness before analysis. The code has not been tested against a physical ODK as part of this curriculum revision.

## Add a model

Three models turn a recording into something a robot or a person can use. Each takes a few lines with the [Python package](https://pypi.org/project/scentience/); install the model extras with `pip install "scentience[models]"` for the local one.

**On your machine: a joint embedding.** `ColipModel` places an image and an olfactory vector in one space, so that scenes can be compared, clustered or searched by smell and sight together.

```python
import scentience as scn
from PIL import Image

model = scn.ColipModel.from_pretrained("colip-small-base")   # 512 values; "colip-large-base" gives 2,048
olf_vec = [0.0] * 138                                        # the documented input length
embedding = model.embed_numpy(Image.open("scene.jpg"), olf_vec)
```

**Hosted: from a molecule to words, and from a smell to a place.** `OVLClient` needs only an API key.

```python
import os
import scentience as scn

ovl = scn.OVLClient(api_key=os.environ["SCENTIENCE_API_KEY"])

r = ovl.embed_molecule("CC(=C)C1CCC(C)=CC1")                  # limonene
print([d["descriptor"] for d in r["descriptors"]])           # ranked odour descriptors

with open("scene.jpg", "rb") as f:
    g = ovl.ground(f.read(), smiles="CC(=C)C1CCC(C)=CC1", return_heatmap=True)
print(g["regions"][0])                                        # best-scoring image region
scn.OVLClient.save_heatmap(g, "aroma_heatmap.png")
```

`embed_sensor` accepts a short window of kit readings. The package documents that path as experimental until the sensor encoder is recalibrated to the kit, so treat its output as a hypothesis and score it against a baseline. The first hosted vision call can take a minute or two to start.

**In the app: the OVLM.** The **Olfaction-Vision-Language Model** has a hosted form and an edge form inside the mobile app, which runs in real time and offline. The [COLIP-2 paper](https://arxiv.org/abs/2607.17559) gives the research background; record the model and version you actually used.

In [O7](odk-track.md#o7), compare model-assisted interpretation against a simple baseline on held-out scenes. Save sensor observations, scene annotations, model outputs and latency separately. Model output is a prediction to evaluate, not ground truth for the sensor. [Module 18](modules/18-human-machine-alignment.md#models-built-to-bridge-the-two) explains what these models align and how to test it.

## Build an application

The fastest route from a kit to a working chemical-sensing application has four steps, and the course supplies the method for each.

[![Four steps from a kit to an application: record at O0 to O2, model at O3 to O4, program at O5, deploy and defend at O6 to O7, each ending in evidence you keep.](assets/figures/odk-application-steps.svg)](assets/figures/odk-application-steps.svg)

| Step | What you do | Where |
| --- | --- | --- |
| 1 · Record | Ten minutes of baseline and one supervised change | [O0](odk-track.md#o0)–[O2](odk-track.md#o2) |
| 2 · Model | A threshold or small classifier that survives a new session | [O3](odk-track.md#o3)–[O4](odk-track.md#o4) |
| 3 · Program | A logger or stream handler on the API that suits your platform | [O5](odk-track.md#o5) |
| 4 · Deploy and defend | On a robot or a fixed node, against a baseline | [O6](odk-track.md#o6)–[O7](odk-track.md#o7) |

The [applications page](applications.md) works ten cases this way, from leak localisation to food quality, each with the modules that supply its science.

## Continue through the course

Follow the eight [ODK stages](odk-track.md), beginning with your first export. The [course plan](curriculum.md) pairs them with the twenty scientific modules and eleven computational labs. These explain measurement, electrochemistry, uncertainty, learning and robotics without requiring access to the ODK's internal design.

The [reference build](the-device.md) is a generic electrochemical teaching instrument with its own design values and tests. It illustrates public scientific methods; its materials, geometry, excitation and response times do not describe the ODK. You can use its labelled synthetic datasets to study those methods without a chemistry bench.

For help with a kit or an application goal, use the customer discovery call described in your onboarding email or the contact route in the [API documentation](https://scentience.github.io/docs-api/). Bring your device and software versions, a short recording and a clear description of the behaviour you want to understand.

Capability basis: Scentience onboarding information supplied for this edition, 5 December 2026. Interface references are linked above; availability and access requirements can change.
