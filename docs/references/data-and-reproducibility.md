---
layout: course
title: "Library: datasets and reproducibility"
section: library
kicker: "Library · data for the labs"
meta: "Public records and simulators that extend the labs, and a checklist"
description: "The labs run on synthetic data, labelled as synthetic. The public records here let you repeat a lab's method on real measurements. They teach method."
---

The labs run on synthetic data, labelled as synthetic. The public records here let you repeat a lab's method on real measurements. They teach method. None describes the build's films or its numbers.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

Each row gives creators, year, the persistent link, what the record holds, the licence where the record states one, and the lab it extends. Cite both the record and its paper.

## Sensor arrays and drift

| Record | Holds | Licence | Extends |
| --- | --- | --- | --- |
| Vergara (2012), [Gas sensor array drift dataset](https://doi.org/10.24432/C5RP6W), UCI Machine Learning Repository ([UCI page](https://archive.ics.uci.edu/dataset/224/gas+sensor+array+drift+dataset)) | 13,910 measurements from 16 metal-oxide sensors: six gases, ten batches, 36 months | CC BY 4.0 | [Lab 06](../labs/06-drift-and-validation.md) |
| Vergara (2012), [Gas sensor array drift at different concentrations](https://doi.org/10.24432/C5MK6M), UCI ([UCI page](https://archive.ics.uci.edu/dataset/270/gas+sensor+array+drift+dataset+at+different+concentrations)) | The drift record with the concentration of each exposure. Described by Fonollosa, Rodríguez-Luján & Huerta (2015), [Chemical gas sensor array dataset](https://doi.org/10.1016/j.dib.2015.01.003), *Data in Brief* 3, 85–89 | CC BY 4.0 | [Lab 04](../labs/04-calibration-and-uncertainty.md), [Lab 06](../labs/06-drift-and-validation.md) |
| Vergara (2013), [Gas sensor arrays in open sampling settings](https://doi.org/10.24432/C5JP5N), UCI ([UCI page](https://archive.ics.uci.edu/dataset/251/gas+sensor+arrays+in+open+sampling+settings)) | 72 metal-oxide sensors in a wind tunnel, recorded over 16 months | See record | [Lab 06](../labs/06-drift-and-validation.md), [Lab 07](../labs/07-plume-and-timing.md) |

Read [Dennler et al. (2022)](olfaction-and-data.md#fast-and-neuromorphic-sensing) before you report a score on any of the three.

[![A strip of 36 months with the ten batches of the drift record marked. The batches are uneven: batch 2 covers months 3, 4 and 8 to 10, batch 9 covers months 24 and 30, batch 10 is month 36 alone, and thirteen months have no recordings.](../assets/figures/lib-drift-batches.svg)](../assets/figures/lib-drift-batches.svg)

*The first record above, month by month, from the batch table on its UCI page. The batches are uneven and in time order. Each one is a group: keep it whole on one side of a split.*

## Plumes and fast sensing

| Record | Holds | Licence | Extends |
| --- | --- | --- | --- |
| Álvarez-Salvado, Licata, Connor et al. (2019), [Data from: Elementary sensory-motor transformations underlying olfactory navigation in walking fruit flies](https://doi.org/10.5061/dryad.g27mq71), Dryad | Includes laser-imaged plume measurements in air. The paper is in [*eLife* 7, e37815](https://doi.org/10.7554/eLife.37815) | CC0 | [Lab 09](../labs/09-search-strategies.md) |
| Boie, Connor, McHugh et al. (2019), [Data from: Information-theoretic analysis of realistic odor plumes](https://doi.org/10.5061/dryad.04t19), Dryad | Laser-imaged plumes in three flows: averages, snapshots and four-minute time series | CC0 | [Lab 07](../labs/07-plume-and-timing.md), [Lab 09](../labs/09-search-strategies.md) |
| Dennler, Drix, Warner et al. (2024), [High-speed odour sensing using miniaturised electronic nose](https://doi.org/10.5061/dryad.pg4f4qrxz), Dryad | 4,875 electronic-nose trials and 2,670 photo-ionisation reference trials of fast odour pulses | CC0 | [Lab 07](../labs/07-plume-and-timing.md) |
| Dennler (2026), [Dataset: Odour sensing in turbulent plumes with high-speed electronic nose and non-invasive ground truth](https://doi.org/10.3929/ethz-c-000782611), ETH Zurich | Plume images and a kilohertz metal-oxide nose, synchronised, in a wind tunnel. Preprint by Dennler, Stark, Collaku et al. (2026): [arXiv:2604.19626](https://doi.org/10.48550/arXiv.2604.19626) | CC BY 4.0 | [Lab 07](../labs/07-plume-and-timing.md) |
| Hinsen, Wiedemann, Shutin & Lilienthal (2026), [Rasterized experimental data: vapor advection plumes for open research](https://doi.org/10.5281/zenodo.18299926), Zenodo | Metal-oxide and photo-ionisation sensors scan a released vapour plume on a dense 3D grid in a wind tunnel. Described in [*Sci. Data* 13, 586](https://doi.org/10.1038/s41597-026-06927-8) | CC BY 4.0 | [Lab 09](../labs/09-search-strategies.md) |

## Simulators and benchmarks

| Record | Holds | Licence | Extends |
| --- | --- | --- | --- |
| Monroy, Hernandez-Bennetts, Fan, Lilienthal & Gonzalez-Jimenez (2017), [GADEN: a 3D gas dispersion simulator for mobile robot olfaction in realistic environments](https://doi.org/10.3390/s17071479), *Sensors* 17, 1479 | An open simulator of gas dispersion in 3D environments | See the paper | [Lab 09](../labs/09-search-strategies.md) |
| Ojeda, Monroy & Gonzalez-Jimenez (2023), [VGR dataset: a CFD-based gas dispersion dataset for mobile robotic olfaction](https://doi.org/10.1007/s10846-023-02012-z), *J. Intell. Robot. Syst.* 109, 75 | Computed gas dispersion in 30 house models ([download page](https://mapir.isa.uma.es/mapirwebsite/?p=1708)) | See record | [Lab 09](../labs/09-search-strategies.md), [Lab 11](../labs/11-fusing-vision-gas-and-wind.md) |
| Erwich, Duisterhof & de Croon (2024), [GSL-Bench: high fidelity gas source localization benchmarking tool](https://doi.org/10.1109/ICRA57147.2024.10610755), *ICRA 2024* ([code](https://github.com/Herwich012/GSL-Bench)) | A simulated benchmark that scores search algorithms on the same tasks | See repository | [Lab 09](../labs/09-search-strategies.md) |

A simulator's output is synthetic data. Label it so.

## Human ratings and paired images

> **Did you know?**
>
> [![A number line with the 2014 estimate of at least a trillion smells marked, and an arrow in both directions for the 2015 reanalysis: the same data could give almost any number.](../assets/figures/fact-how-many-smells.svg){: .fact-art}](../assets/figures/fact-how-many-smells.svg)
>
> In 2014 a paper calculated that people can tell apart at least a trillion smells. A reanalysis a year later showed that the same data could give almost any number, and concluded that the figure is still unknown. A headline number rests on the analysis behind it, so publish the data and the code with yours.
>
> Source: [Bushdid et al. 2014](https://doi.org/10.1126/science.1249168), *Science*; [Gerkin & Castro 2015](https://doi.org/10.7554/eLife.08127), *eLife*.
> {: .fact-source}
{: .fact-box}

| Record | Holds | Licence | Extends |
| --- | --- | --- | --- |
| Keller & Vosshall (2016), [Olfactory perception of chemically diverse molecules](https://doi.org/10.1186/s12868-016-0287-2), *BMC Neurosci.* 17, 55 | 55 people rate 480 molecules at two concentrations: intensity, pleasantness, familiarity and 20 descriptors | Open access | [Lab 10](../labs/10-aligning-with-human-ratings.md) |
| Snitz, Yablonka, Weiss, Frumin, Khan & Sobel (2013), [Predicting odor perceptual similarity from odor structure](https://doi.org/10.1371/journal.pcbi.1003184), *PLoS Comput. Biol.* 9, e1003184 | Pairwise similarity of 64 mixtures, rated by 139 subjects | CC BY 4.0 | [Lab 10](../labs/10-aligning-with-human-ratings.md) |
| Dravnieks (1985), [Atlas of odor character profiles](https://doi.org/10.1520/DS61-EB), ASTM Data Series DS 61 | Descriptor profiles from an earlier panel | Not open | [Lab 10](../labs/10-aligning-with-human-ratings.md) |
| Ozguroglu, Liang, Liu et al. (2025), [New York Smells: a large multimodal dataset for olfaction](https://doi.org/10.48550/arXiv.2511.20544), arXiv preprint | 7,000 smell–image pairs from 3,500 objects, indoors and outdoors | See the project site | [Lab 11](../labs/11-fusing-vision-gas-and-wind.md) |

## ODK documentation and practice data

[Start with the ODK](../odk.md) collects the mobile and desktop apps, Python, Rust, C++, Web and Isaac Sim / Isaac Lab entry points supplied by Scentience. It also distinguishes local recording, edge inference and optional cloud inference. Record the interface and firmware versions used in each experiment.

- [Scentience API documentation](https://scentience.github.io/docs-api/): interfaces, model cards, environments and access requirements.
- [Python package](https://pypi.org/project/scentience/): documented sampling, streaming and export; check the installed version's field contract.
- [Scentience Isaac Sim / Isaac Lab](https://github.com/Scentience/scentience-isaacsim): simulation and robotic integration; simulation results remain synthetic evidence.
- [Your first ODK dataset](../odk-data.md): a local inspection workflow with a labelled synthetic practice export. It is not a captured ODK session or a native export-format specification.

Product documentation describes available capabilities. Your own independent tests establish performance for the conditions you report. The generic electrochemical datasets in this course describe the reference build, not ODK internal materials or calibration.

## Reproducibility checklist

Before you report a result, on a record above or on your own recording:

1. Name the source: record, version, date retrieved, file hash.
2. State the licence. Cite the record and its paper.
3. Keep a data dictionary: every column, its unit, its instrument.
4. Split before you process. Fit scalers, baselines and feature choices on the training part only.
5. Keep groups together. One device, one day or one batch never sits on both sides of a split.
6. Record seeds, software versions and the commit.
7. Report a baseline, an interval and the cases that failed.
8. Label synthetic data as synthetic, in the file and on every figure.
9. Share no personal data: no names and no health details in any file.

[![Five boxes joined by arrows, each tied to items of the checklist: source (items 1 and 2), data dictionary (3), split (4 and 5), code (6) and result (7). A bar beneath them carries items 8 and 9: synthetic data labelled as synthetic, and no personal data.](../assets/figures/lib-reproducible-record.svg)](../assets/figures/lib-reproducible-record.svg)

*The checklist as one picture. A result can be reused when all five boxes travel with it.*
