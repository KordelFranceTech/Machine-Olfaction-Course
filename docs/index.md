---
layout: default
title: 'Foundations of Machine Olfaction for Robotics'
---

<a id="page-top"></a>

# {{ site.title }} {#foundations-of-machine-olfaction}

**Build a chemical sensor from first principles, then teach a robot to use it.**

By [Kordel K. France](about.md) · [Scentience](https://scentience.ai) · a graduate course in twenty modules · [how to cite](references/citing-the-course.md)
{: .byline}

![A ripple across a liquid surface becomes an electrical signal.](assets/scenes/hero.webp){: width="1600" height="901"}

We have equipped robots with cameras and microphones so they can see and hear. What would it take to give them a sense of smell? A camera receives light and a microphone responds to changes in pressure. To sense a vapour we have to bring molecules into contact with a material and measure the change they produce. We will follow those molecules from the air to the sensor, then ask how a robot can locate their source, describe the smell in terms we understand, and relate it to what it sees. I recommend **Path A**, which uses the Scentience ODK, its app, and its APIs to run every experiment without building hardware. On **Path B** you build an independent ionic-liquid electrochemical vapour sensor from purchased parts. The course is for first-year graduate students in mathematics, computer science, engineering, and the physical sciences.

| Start here | What you will find |
| --- | --- |
| [Path A · Start with the ODK](odk.md) | App setup, the API map and a first model; then [eight experiment stages](odk-track.md) alongside the course |
| [Your first ODK dataset](odk-data.md) | A local export-inspection notebook and labelled practice data |
| [Path B · What you will build](the-device.md) | The independent instrument, its design values and its parts; [ten build stages](build-ladder.md), each with an acceptance test |
| [Applications](applications.md) | Ten case studies, from leak localisation to embodied AI, each mapped to both paths |
| [Modules](modules/index.md) | The reasoning behind every stage, in five parts |
| [Labs](labs/index.md) | Eleven notebooks, one for each stage and theme |
| [Milestones](milestones.md) | Track your progress and share each part you finish |
| [Prerequisite check](getting-started.md) | A short diagnostic and a bridge for your background |

## Two practical paths

[![Two practical paths share one scientific foundation: Path A runs eight ODK stages from a first recording to a capstone; Path B builds an independent teaching instrument in ten stages.](assets/figures/odk-routes.svg)](assets/figures/odk-routes.svg)

| You have | Route |
| --- | --- |
| A Scentience Olfactory Development Kit, or the intention to get one | **Path A (recommended):** start with the [app](odk.md), then use [O0–O7](odk-track.md) for repeatable experiments, integration and robotics. No kit yet? The same stages run on replay and labelled practice data |
| A bench, a potentiostat and about a semester | **Path B:** follow the [independent reference build](build-ladder.md), reading each module before its stage |

Both paths share twenty modules and eleven labs. Public data, replay and labelled synthetic datasets support laptop-only study. For a seminar, use the [teaching guide](teaching-guide.md) and [course plan](curriculum.md). Undergraduate mathematics, chemistry, physics and computer science are assumed.

## The Path B instrument

[![Block diagram of the reference build from sample inlet to calibrated reading, each block labelled with its build stage.](assets/figures/device-signal-chain.svg)](assets/figures/device-signal-chain.svg)

A vapour dissolves in a thin film of ionic liquid on a gold electrode. We measure the current and impedance with a potentiostat. Much of the work in building the instrument goes into getting the sample to the film unchanged and determining how much uncertainty to attach to the result.

The reference build illustrates public electrochemical methods. Its materials and numerical targets do not describe the ODK's internal design. With the kit, apply the same experimental reasoning to its documented outputs and measure its behaviour.

## Five parts

| Part | Question it answers | Modules | Path A | Path B |
| --- | --- | --- | --- | --- |
| 1 · Foundations | What is being measured, and how fast can it arrive? | [01](modules/01-molecules-and-measurement.md)–[03](modules/03-transport-and-partitioning.md) | [O0](odk-track.md#o0)–[O1](odk-track.md#o1) | [B0](build/b0-model-and-parts.md)–[B1](build/b1-potentiostat-check.md) |
| 2 · The sensing element | What happens in the film and at the electrode? | [04](modules/04-electrode-interfaces.md)–[06](modules/06-electrochemical-methods.md) | [O2](odk-track.md#o2)–[O3](odk-track.md#o3) | [B2](build/b2-electrode-and-film.md)–[B3](build/b3-choose-the-potential.md) |
| 3 · The instrument | How does a sample reach the sensor unchanged? | [07](modules/07-sampling-and-fluidics.md)–[11](modules/11-calibration-and-uncertainty.md) | [O3](odk-track.md#o3), [O5](odk-track.md#o5) | [B4](build/b4-cartridge-and-contacts.md)–[B7](build/b7-calibration.md) |
| 4 · Signals to meaning | What can an array and a model legitimately claim? | [12](modules/12-breath-sensing-and-clinical-evidence.md)–[15](modules/15-machine-learning-and-domain-shift.md) | [O4](odk-track.md#o4) | [B8](build/b8-four-element-array.md) |
| 5 · Olfaction for robots | How does a machine find a smell, agree with people about it, and combine it with other senses? | [16](modules/16-olfaction-and-active-sampling.md)–[20](modules/20-system-design-and-evidence.md), [21](modules/21-continual-learning.md) (coming soon) | [O6](odk-track.md#o6)–[O7](odk-track.md#o7) | [B9](build/b9-two-units-on-a-mobile-base.md) |

![A walking robot follows a trail of vapour across a forest floor.](assets/scenes/robot-field-explorer.webp){: loading="lazy" decoding="async" width="1600" height="901"}

## How the course treats evidence

Every design value is traced to a paper, a datasheet or a derivation on the page. Where no independent source exists, the value is marked as one to confirm by measurement. Synthetic data are labelled as synthetic. The build is not a medical device and is never tested on people.

Every module identifies both paths. Each stage, module and lab carries a green ODK note that connects the same scientific question to a kit experiment or a supporting synthetic exercise. The [course plan](curriculum.md#odk-alongside-the-course) maps these activities to the existing progression.

The ODK is a general olfactory sensor rather than a laboratory analytical instrument. Its route uses documented interfaces and student measurements; Scentience-specific materials recipes, internal design, manufacturing methods and proprietary calibration data remain outside the course.

Use the [benchmark card](benchmark-card.md) to make an experiment reproducible and the [citation guide](references/citing-the-course.md) to credit the course and its scientific sources.

> **In a hurry?**
>
> Skip the course and get started with the Scentience olfactory development kit (ODK) here: [ODK: Getting Started](odk-getting-started.md).
{: .odk-box}

Scientific references updated: 5 December 2026. ODK integration updated from Scentience onboarding information: 5 December 2026.

---

[Back to top](#page-top) · [Site map](navigation.md)
