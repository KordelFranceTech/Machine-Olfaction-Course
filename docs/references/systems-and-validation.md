---
layout: course
title: "Library: instrument, calibration and evidence"
section: library
kicker: "Library · Parts 3 and 4"
meta: "Reading for Modules 07–12 and 20, and stages B4–B7"
description: "Reading for the instrument around the sensing element, and for the evidence a reading needs. Tags are explained on the Library page."
---

Reading for the instrument around the sensing element, and for the evidence a reading needs. Tags are explained on the [Library page](index.md#four-lists).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Sampling, humidity and storage

**Route.** Pagonis first: it changes how you see a length of tubing. Then Mansour for the conditions the sampling path must survive, and Beauchamp before you store anything. Modules [07](../modules/07-sampling-and-fluidics.md) to [09](../modules/09-sample-storage-and-modularity.md) list the rest.

- Pagonis, Krechmer, de Gouw, Jimenez & Ziemann (2017), [Effects of gas–wall partitioning in Teflon tubing and instrumentation on time-resolved measurements of gas-phase organic compounds](https://doi.org/10.5194/amt-10-4687-2017), *Atmos. Meas. Tech.* 10, 4687–4696. Tubing delays vapours like a short chromatography column. *Used in [07](../modules/07-sampling-and-fluidics.md).*
- Mansour, Vishinkin, Rihet, Saliba, Fish, Sarfati & Haick (2020), [Measurement of temperature and relative humidity in exhaled breath](https://doi.org/10.1016/j.snb.2019.127371), *Sens. Actuators B* 304, 127371. Measured at the mouth: the source of the simulated-breath range. *Used in [08](../modules/08-humidity-filtration-and-conditioning.md), [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Lee, Dinh, Park et al. (2023), [Development of a moisture pretreatment device for the accurate quantitation of water-soluble volatile organic compounds in air](https://doi.org/10.3390/chemosensors11030188), *Chemosensors* 11, 188. Why a dryer must be tested for what else it removes. *Used in [08](../modules/08-humidity-filtration-and-conditioning.md), [B5](../build/b5-sampling-path.md).*
- Beauchamp, Herbig, Gutmann & Hansel (2008), [On the use of Tedlar bags for breath-gas sampling and analysis](https://doi.org/10.1088/1752-7155/2/4/046001), *J. Breath Res.* 2, 046001. How a breath sample changes while it waits in a bag. *Used in [09](../modules/09-sample-storage-and-modularity.md), [Lab 02](../labs/02-transport-and-storage.md).*

## Electronics

**Route.** Read one open potentiostat paper closely, schematic included, before choosing a module. Start with DStat.

- Dryden & Wheeler (2015), [DStat: a versatile, open-source potentiostat for electroanalysis and integration](https://doi.org/10.1371/journal.pone.0140349), *PLoS ONE* 10, e0140349. An open potentiostat, documented well enough to build. *Used in [10](../modules/10-electronics-and-embedded-systems.md), [B1](../build/b1-potentiostat-check.md).*
- Rowe, Bonham, White et al. (2011), [CheapStat: an open-source, "do-it-yourself" potentiostat for analytical and educational applications](https://doi.org/10.1371/journal.pone.0023783), *PLoS ONE* 6, e23783. A low-cost design made for teaching. *Used in [10](../modules/10-electronics-and-embedded-systems.md), [B1](../build/b1-potentiostat-check.md).*
- Hoilett, Walker, Balash, Jaras, Boppana & Linnes (2020), [KickStat: a coin-sized potentiostat for high-resolution electrochemical analysis](https://doi.org/10.3390/s20082407), *Sensors* 20, 2407. A potentiostat small enough for a hand-held unit. *Used in [10](../modules/10-electronics-and-embedded-systems.md), [B1](../build/b1-potentiostat-check.md).*
- Jenkins, Lee, Jun, Reyes-De-Corcuera & McLamore (2019), [ABE-Stat, a fully open-source and versatile wireless potentiostat project including electrochemical impedance spectroscopy](https://doi.org/10.1149/2.0061909jes), *J. Electrochem. Soc.* 166, B3056–B3065. Adds impedance and a radio. *Used in [10](../modules/10-electronics-and-embedded-systems.md), [B1](../build/b1-potentiostat-check.md).*

Vendor datasheets and application notes are sources too. Read the conditions attached to every number, and check the revision.

## Calibration and uncertainty

**Route.** Burgués for the method on a gas sensor, then the JCGM guide for the budget. [Module 11](../modules/11-calibration-and-uncertainty.md) lists the classic papers on detection as a decision.

> **Did you know?**
>
> [![A bar of gas concentration in air divided into five parts up to the lower explosive limit; a line at one-fifth marks where a person must be able to smell the gas.](../assets/figures/fact-gas-odorant-fifth.svg){: .fact-art}](../assets/figures/fact-gas-odorant-fifth.svg)
>
> The human nose is written into safety rules as a gas detector. US pipeline rules require gas in distribution lines to carry enough odorant that a person with a normal sense of smell detects it at one-fifth of the lower explosive limit. The readings below show how to state such a limit for an instrument, with its uncertainty.
>
> Source: [49 CFR § 192.625(a)](https://www.ecfr.gov/current/title-49/section-192.625).
> {: .fact-source}
{: .fact-box}

- Burgués, Jiménez-Soto & Marco (2018), [Estimation of the limit of detection in semiconductor gas sensors through linearized calibration models](https://doi.org/10.1016/j.aca.2018.01.062), *Anal. Chim. Acta* 1013, 13–25. A detection limit done properly on a gas sensor. *Used in [01](../modules/01-molecules-and-measurement.md), [11](../modules/11-calibration-and-uncertainty.md), [20](../modules/20-system-design-and-evidence.md), [B7](../build/b7-calibration.md), [Lab 04](../labs/04-calibration-and-uncertainty.md).*
- JCGM (2008), [Evaluation of measurement data: guide to the expression of uncertainty in measurement](https://doi.org/10.59161/JCGM100-2008E), JCGM 100:2008. How to build and combine an uncertainty budget. *Used in [11](../modules/11-calibration-and-uncertainty.md).*
- NIST/SEMATECH (2020), [e-Handbook of Statistical Methods](https://doi.org/10.18434/M32189), NIST Handbook 151. Calibration lines, residuals and check standards, with worked data. *Used in [11](../modules/11-calibration-and-uncertainty.md).*

[![A chain of five links, one for each section of this page: sampling, humidity and storage; electronics; calibration and uncertainty; breath and clinical evidence; system design and evidence. Each link carries the question its readings answer and the reading to start with.](../assets/figures/lib-evidence-chain.svg)](../assets/figures/lib-evidence-chain.svg)

*The five sections of this page as one chain. The first three links make a reading; the last two decide what it may claim.*

## Breath and clinical evidence

**Route.** Horváth for collection, Dweik for a test with agreed cut points, then the reporting standards. Read the validation study last, against those standards. [Module 12](../modules/12-breath-sensing-and-clinical-evidence.md) lists the reference ranges.

- Banga, Ivneet; Paul, Anirban; France, Kordel; Micklich, Ben; Cardwell, Bret; Micklich, Craig; & Prasad, Shalini (2022), [E.Co.Tech-electrochemical handheld breathalyzer COVID sensing technology](https://doi.org/10.1038/s41598-022-08321-x), *Scientific Reports* 12, 4370. Peer-reviewed prototype and pilot study. Separate analytical response, clinical discrimination and evidence needed for prospective use. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Banga, Ivneet; France, Kordel; Paul, Anirban; & Prasad, Shalini (2024), [E.Co.Tech Breathalyzer: A Pilot Study of a Non-invasive COVID-19 Diagnostic Tool for Light and Non-smokers](https://doi.org/10.1021/acsmeasuresciau.4c00020), *ACS Measurement Science Au* 4(5), 496–503. Peer-reviewed pilot study; read cohort restrictions and reference-test choice before interpreting discrimination. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Paul, Anirban; France, Kordel; Bhatia, A.; Abu-Hijleh, M.; Daescu, O.; Thapa, R.; Gordon, R. A.; & Prasad, Shalini (2025), [Electrochemical breath profiling for early thoracic malignancy screening](https://doi.org/10.1016/j.sbsr.2025.100815), *Sensing and Bio-Sensing Research* 49, 100815. Peer-reviewed study; examine the independent chemical comparison, cohort and validation scope. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Horváth, Barnes, Loukides et al. (2017), [A European Respiratory Society technical standard: exhaled biomarkers in lung disease](https://doi.org/10.1183/13993003.00965-2016), *Eur. Respir. J.* 49, 1600965. How breath collection is standardised. *Used in [08](../modules/08-humidity-filtration-and-conditioning.md), [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Dweik, Boggs, Erzurum et al. (2011), [An official ATS clinical practice guideline: interpretation of exhaled nitric oxide levels (FENO) for clinical applications](https://doi.org/10.1164/rccm.9120-11ST), *Am. J. Respir. Crit. Care Med.* 184, 602–615. A breath test that has agreed cut points. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Bossuyt, Reitsma, Bruns et al. (2015), [STARD 2015: an updated list of essential items for reporting diagnostic accuracy studies](https://doi.org/10.1136/bmj.h5527), *BMJ* 351, h5527. The checklist for a diagnostic-accuracy report. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Collins, Moons, Dhiman et al. (2024), [TRIPOD+AI statement: updated guidance for reporting clinical prediction models that use regression or machine learning methods](https://doi.org/10.1136/bmj-2023-078378), *BMJ* 385, e078378. The same for a learned model. *Extends [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- Lee, Kao, Hsieh et al. (2024), [Cross-site validation of lung cancer diagnosis by electronic nose with deep learning: a multicenter prospective study](https://doi.org/10.1186/s12931-024-02840-z), *Respir. Res.* 25, 203. A model moved between hospitals: read what it took. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md).*
- World Medical Association (2024), [Declaration of Helsinki: ethical principles for medical research involving human participants](https://www.wma.net/policies-post/wma-declaration-of-helsinki/), WMA policy. The ethics framework for any study on people. The course runs none. *Extends [12](../modules/12-breath-sensing-and-clinical-evidence.md).*

Two studies that take trained dogs as the reference are listed under [Mershin and colleagues](olfaction-and-data.md#humanmachine-alignment-in-scent).

## System design and evidence

**Route.** A framework to adapt, not to copy. [Module 20](../modules/20-system-design-and-evidence.md) applies it to the build.

- NASA (2016), [Systems Engineering Handbook](https://www.nasa.gov/reference/systems-engineering-handbook/), NASA SP-2016-6105 Rev 2. Requirements, interfaces, verification, validation. *Used in [20](../modules/20-system-design-and-evidence.md).*
