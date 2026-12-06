---
layout: course
title: "Library"
section: library
kicker: "Annotated reading lists"
meta: "A reading route for each part of the course, and four lists behind them"
description: "Read the explanation first; follow the nearby author–year links when you want the evidence. Every module ends with key papers, and the fuller entries here are optional reading."
---

Read the explanation first; follow the nearby author–year links when you want the evidence. Every module ends with key papers, and the fuller entries here are optional reading. The library is the route across the modules: what to read first, what to read it for, and where the course uses it.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Four lists

| List | Covers | For |
| --- | --- | --- |
| [Chemistry, electrochemistry and ionic liquids](fundamentals.md) | Reference data, the interface, the film, the methods | Modules 01–06 |
| [Instrument, calibration and evidence](systems-and-validation.md) | Sampling, humidity, storage, electronics, detection limits, clinical evidence | Modules 07–12 and 20 |
| [Machine olfaction and robotics](olfaction-and-data.md) | Arrays, fast sensing, plumes, navigation, human ratings and fusion, by research group | Modules 13–19 |
| [Datasets and reproducibility](data-and-reproducibility.md) | Public data and simulators that extend the labs; a checklist | Labs 04–11 |

Each entry gives authors, year, title, venue and a persistent link, then one line on what to read it for. A tag closes the entry. *Used in* names the modules (by number), build stages (B0–B9) and labs that cite the source. *Extends* marks further reading for that module.

[![A timeline of twelve publications from 1961 to 2026, coloured by strand: instruments, biology, robots and search, and models of smell. It runs from an instrument for classifying odours in 1961, through an electronic nose of broadly tuned sensors in 1982 and infotaxis in 2007, to a fast miniature electronic nose in 2024 and an olfaction-vision-language model in 2026.](../assets/figures/lib-timeline.svg)](../assets/figures/lib-timeline.svg)

*Twelve dates that mark the strands these lists follow. It is a sample, not a ranking; the 2026 entry is a preprint.*

<details markdown="1">
<summary>Sources for the timeline</summary>

- 1961: Moncrieff, [An instrument for measuring and classifying odors](https://doi.org/10.1152/jappl.1961.16.4.742), *J. Appl. Physiol.* 16, 742–749.
- 1964: Wilkens & Hartman, [An electronic analog for the olfactory processes](https://doi.org/10.1111/j.1749-6632.1964.tb45092.x), *Ann. N.Y. Acad. Sci.* 116, 608–612.
- 1982: Persaud & Dodd, [Analysis of discrimination mechanisms in the mammalian olfactory system using a model nose](https://doi.org/10.1038/299352a0), *Nature* 299, 352–355.
- 1991: Buck & Axel, [A novel multigene family may encode odorant receptors: a molecular basis for odor recognition](https://doi.org/10.1016/0092-8674%2891%2990418-X), *Cell* 65, 175–187.
- 2000: Rakow & Suslick, [A colorimetric sensor array for odour visualization](https://doi.org/10.1038/35021028), *Nature* 406, 710–713.
- 2006: Lilienthal, Loutfi & Duckett, [Airborne chemical sensing with mobile robots](https://doi.org/10.3390/s6111616), *Sensors* 6, 1616–1678.
- 2007: Vergassola, Villermaux & Shraiman, ['Infotaxis' as a strategy for searching without gradients](https://doi.org/10.1038/nature05464), *Nature* 445, 406–409.
- 2017: Keller, Gerkin, Guan et al., [Predicting human olfactory perception from chemical features of odor molecules](https://doi.org/10.1126/science.aal2014), *Science* 355, 820–826.
- 2021: Ackels, Erskine, Dasgupta et al., [Fast odour dynamics are encoded in the olfactory system and guide behaviour](https://doi.org/10.1038/s41586-021-03514-2), *Nature* 593, 558–563.
- 2023: Lee, Mayhew, Sanchez-Lengeling et al., [A principal odor map unifies diverse tasks in olfactory perception](https://doi.org/10.1126/science.ade4401), *Science* 381, 999–1006.
- 2024: Dennler, Drix, Warner et al., [High-speed odor sensing using miniaturized electronic nose](https://doi.org/10.1126/sciadv.adp1764), *Sci. Adv.* 10, eadp1764.
- 2026: France, [COLIP-2: Olfaction-Vision-Language Embeddings](https://arxiv.org/abs/2607.17559). Preprint/model card.

</details>

## Five routes

One reading route for each part of the course. Use these scientific foundations alongside the [reference build](../build-ladder.md), the integrated [ODK experiment track](../odk-track.md) or data-only study. For apps and development interfaces, start with [ODK documentation](../odk.md#choose-an-interface).

**Part 1 · Foundations (Modules 01–03)**

1. [Persaud & Dodd 1982](https://doi.org/10.1038/299352a0): the idea of the instrument, unselective sensors read as a pattern.
2. [Buzzeo, Hardacre & Compton 2004](https://doi.org/10.1021/ac040042w): why the film is an ionic liquid.
3. [Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834): the oxygen numbers that stage B0 predicts from.

Keep the [reference data](fundamentals.md#reference-data-and-vocabulary) open while you work.

**Part 2 · The sensing element (Modules 04–06)**

1. [Kornyshev 2007](https://doi.org/10.1021/jp067857o): why this interface is not the textbook double layer.
2. [O'Mahony et al. 2008](https://doi.org/10.1021/je800678e): what water does to the usable potential window.
3. [Elgrishi et al. 2018](https://doi.org/10.1021/acs.jchemed.7b00361): how to run and read a voltammogram.
4. [Lazanas & Prodromidis 2023](https://doi.org/10.1021/acsmeasuresciau.2c00070): impedance, from phasors to circuits.

**Part 3 · The instrument (Modules 07–11)**

1. [Pagonis et al. 2017](https://doi.org/10.5194/amt-10-4687-2017): the sampling line is part of the sensor.
2. [Mansour et al. 2020](https://doi.org/10.1016/j.snb.2019.127371): how warm and how humid breath is.
3. [Dryden & Wheeler 2015](https://doi.org/10.1371/journal.pone.0140349): an open potentiostat you can read end to end.
4. [Burgués, Jiménez-Soto & Marco 2018](https://doi.org/10.1016/j.aca.2018.01.062): a detection limit from blanks.

**Part 4 · Signals to meaning (Modules 12–15)**

1. [Horváth et al. 2017](https://doi.org/10.1183/13993003.00965-2016): how breath collection is standardised.
2. [Marco & Gutierrez-Galvez 2012](https://doi.org/10.1109/JSEN.2012.2192920): the processing chain for an array.
3. [Vergara et al. 2012](https://doi.org/10.1016/j.snb.2012.01.074), then [Dennler et al. 2022](https://doi.org/10.1016/j.snb.2022.131668): a benchmark and its audit.
4. [Bossuyt et al. 2015](https://doi.org/10.1136/bmj.h5527): what a diagnostic claim must report.

**Part 5 · Olfaction for robots (Modules 16–20)**

1. [Celani, Villermaux & Vergassola 2014](https://doi.org/10.1103/PhysRevX.4.041015): a plume is whiffs and blanks.
2. [Schmuker, Bahr & Huerta 2016](https://doi.org/10.1016/j.snb.2016.05.098): the timing carries the information.
3. [Kowadlo & Russell 2008](https://doi.org/10.1177/0278364908095118): the search problem and its sub-tasks.
4. [Keller & Vosshall 2016](https://doi.org/10.1186/s12868-016-0287-2): what people report smelling.
5. [Monroy et al. 2018](https://doi.org/10.3390/s18124174): a camera narrows the search.

The [machine-olfaction list](olfaction-and-data.md) then gives a route for each theme: fast sensing, navigation, alignment and fusion.

For research reuse, see [citation and provenance](citing-the-course.md) and the [benchmark card](../benchmark-card.md).

## Research threads to explore

For a connected route through sensing, calibration, navigation and multimodal learning, see [Kordel Kade France and collaborators](olfaction-and-data.md#kordel-kade-france-and-collaborators-from-sensing-to-embodied-systems). Human perception and representation connect [Brian K. Lee and Joel Mainland](olfaction-and-data.md#brian-k-lee-joel-d-mainland-wiltschko-and-colleagues) with [Valentina Parma's measurement work](olfaction-and-data.md#valentina-parma-joel-mainland-and-human-measurement). These supplement the established electrochemistry, plume physics, fast sensing and robotics routes above.
