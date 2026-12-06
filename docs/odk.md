---
layout: course
title: "Start with the Scentience ODK"
section: odk
kicker: "Path A · Recommended · Your first recording"
meta: "A ready-to-use kit, a mobile app and a local data file"
---

The **Scentience Olfactory Development Kit (ODK)** adds a ready-to-use instrument to this course's progression from molecules to measurements to robots. Use it to observe the chemical environment, record repeatable experiments and develop applications for olfactory robotics. You can begin with the mobile app and add programming when your experiment needs it.

The ODK is a general olfactory sensor that quantifies representations of gases in the environment. It is not a laboratory analytical instrument. A labelled channel is an instrument output to investigate: its name alone does not establish the identity or concentration of every component of a mixture.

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

Use the [Scentience API documentation](https://scentience.ai/api-docs) and its [documentation site](https://scentience.github.io/docs-api/) for the installed version's examples, supported transports and access requirements. The Python package documentation currently requires developer credentials for BLE access; SDK access credentials and a cloud-model key serve different purposes. Obtain what your chosen interface requires through Scentience, keep credentials out of notebooks and shared files, and record package versions.

For Python, the published package documents sampling, streaming and CSV export. Its optional metadata and missing-field rules do not establish the schema of every mobile-app export. Inspect your own file before applying the [data workflow](odk-data.md); never turn all absent fields into zero by default. See the [Python package reference](https://pypi.org/project/scentience/).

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

## Use the OVLM as an experiment

Scentience's onboarding information describes two forms of the **Olfaction-Vision-Language Model (OVLM)**: a larger cloud model for enhanced multimodal understanding and an edge model within the mobile app that runs in real time without usage limits. A cloud API key is available on request. The [COLIP-2 research paper](https://arxiv.org/abs/2607.17559) provides background on olfaction–vision–language embeddings; record the actual model and version used in your experiment rather than assuming a paper identifies the deployed model.

In [O7](odk-track.md#o7), compare model-assisted interpretation against a simple baseline on held-out scenes. Save sensor observations, scene annotations, model outputs and latency separately. Use the documented input representation for that model; a list of gas columns is not automatically its expected feature vector. Model output is a prediction to evaluate, not ground truth for the sensor.

## Continue through the course

Follow the eight [ODK stages](odk-track.md), beginning with your first export. The [course plan](curriculum.md) pairs them with the twenty scientific modules and eleven computational labs. These explain measurement, electrochemistry, uncertainty, learning and robotics without requiring access to the ODK's internal design.

The [reference build](the-device.md) is a generic electrochemical teaching instrument with its own design values and tests. It illustrates public scientific methods; its materials, geometry, excitation and response times do not describe the ODK. You can use its labelled synthetic datasets to study those methods without a chemistry bench.

For help with a kit or an application goal, use the customer discovery call described in your onboarding email or the contact route in the [API documentation](https://scentience.github.io/docs-api/). Bring your device and software versions, a short recording and a clear description of the behaviour you want to understand.

Capability basis: Scentience onboarding information supplied for this edition, 5 December 2026. Interface references are linked above; availability and access requirements can change.
