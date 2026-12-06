---
layout: course
title: "Library: machine olfaction and robotics"
section: library
kicker: "Library · Parts 4 and 5"
meta: "Reading for Modules 13–19 and stages B8–B9, by theme and by research group"
description: "Reading for arrays, fast sensing, plumes and the three themes of Part 5. Within each theme the entries are grouped by the people whose work the course leans on."
---

Reading for arrays, fast sensing, plumes and the three themes of Part 5. Within each theme the entries are grouped by the people whose work the course leans on. Tags are explained on the [Library page](index.md#four-lists).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

[![Grid of fourteen research groups against five course themes, each filled cell naming the work the library lists: for example Kordel K. France and Daescu under all five themes, Schmuker and Dennler under plumes and fast sensing, Lilienthal's group under navigation, Mainland, Keller and Vosshall, and Parma, under human–machine alignment.](../assets/figures/lib-research-map.svg)](../assets/figures/lib-research-map.svg)

*Each filled cell names work listed below. An empty cell means only that this page lists nothing from that group there. This list is by no means comprehensive, but meant to be a starting point to acquaint the student with the current state of the art. This list will be updated frequently to accommodate growing research in the field.*

## Arrays, features and drift

**Route.** Persaud & Dodd, then Marco & Gutierrez-Galvez, then Vergara with the audit by Dennler ([below](#fast-and-neuromorphic-sensing)). Modules [13](../modules/13-arrays-and-selectivity.md) to [15](../modules/15-machine-learning-and-domain-shift.md) list the papers on calibration transfer and dataset shift.

- Persaud & Dodd (1982), [Analysis of discrimination mechanisms in the mammalian olfactory system using a model nose](https://doi.org/10.1038/299352a0), *Nature* 299, 352–355. The first electronic nose: unselective sensors plus pattern recognition. *Used in [01](../modules/01-molecules-and-measurement.md), [13](../modules/13-arrays-and-selectivity.md).*
- Malnic, Hirono, Sato & Buck (1999), [Combinatorial receptor codes for odors](https://doi.org/10.1016/S0092-8674%2800%2980581-4), *Cell* 96, 713–723. The biological array: overlapping receptor responses. *Used in [13](../modules/13-arrays-and-selectivity.md).*
- Marco & Gutierrez-Galvez (2012), [Signal and data processing for machine olfaction and chemical sensing: a review](https://doi.org/10.1109/JSEN.2012.2192920), *IEEE Sens. J.* 12, 3189–3214. The processing chain, from baseline to validation. *Used in [13](../modules/13-arrays-and-selectivity.md), [14](../modules/14-signal-processing-and-features.md).*
- Vergara, Vembu, Ayhan, Ryan, Homer & Huerta (2012), [Chemical gas sensor drift compensation using classifier ensembles](https://doi.org/10.1016/j.snb.2012.01.074), *Sens. Actuators B* 166–167, 320–329. The three-year drift benchmark and an ensemble baseline. *Used in [01](../modules/01-molecules-and-measurement.md), [11](../modules/11-calibration-and-uncertainty.md), [13](../modules/13-arrays-and-selectivity.md), [15](../modules/15-machine-learning-and-domain-shift.md), [B8](../build/b8-four-element-array.md), [Lab 06](../labs/06-drift-and-validation.md).*
- Vergara, Fonollosa, Mahiques, Trincavelli, Rulkov & Huerta (2013), [On the performance of gas sensor arrays in open sampling systems using inhibitory support vector machines](https://doi.org/10.1016/j.snb.2013.05.027), *Sens. Actuators B* 185, 462–477. An array in a wind tunnel, with no measurement chamber. *Used in [07](../modules/07-sampling-and-fluidics.md), [15](../modules/15-machine-learning-and-domain-shift.md), [Lab 07](../labs/07-plume-and-timing.md).*

[![Left: four odorants against eight receptors; each odorant excites several receptors and most receptors answer to several odorants. Right: three broadly tuned sensors give a different bar pattern for ethanol, acetone and isopropanol.](../assets/figures/lib-combinatorial-code.svg)](../assets/figures/lib-combinatorial-code.svg)

*Schematic: the patterns are invented. Malnic and colleagues found this kind of code in receptors; Persaud and Dodd built one from sensors.*

## Fast and neuromorphic sensing

**Route.** Schmuker, Bahr & Huerta for the idea. Drix & Schmuker and Martinez for speed from a slow sensor. Dennler (2024) for a fast instrument. Then the neuromorphic claim, its critique and the reply, read together.

### Schmuker, Dennler and colleagues

- Schmuker, Bahr & Huerta (2016), [Exploiting plume structure to decode gas source distance using metal-oxide gas sensors](https://doi.org/10.1016/j.snb.2016.05.098), *Sens. Actuators B* 235, 636–646. Whiff timing, not level, gives the distance to the source. *Used in [07](../modules/07-sampling-and-fluidics.md), [14](../modules/14-signal-processing-and-features.md), [16](../modules/16-olfaction-and-active-sampling.md), [17](../modules/17-navigation-by-scent.md), [Lab 07](../labs/07-plume-and-timing.md).*
- Drix & Schmuker (2021), [Resolving fast gas transients with metal oxide sensors](https://doi.org/10.1021/acssensors.0c02006), *ACS Sens.* 6, 688–692. Fast transients recovered from a slow sensor. *Used in [01](../modules/01-molecules-and-measurement.md), [14](../modules/14-signal-processing-and-features.md), [16](../modules/16-olfaction-and-active-sampling.md), [17](../modules/17-navigation-by-scent.md), [B9](../build/b9-two-units-on-a-mobile-base.md), [Lab 07](../labs/07-plume-and-timing.md).*
- Dennler, Drix, Warner et al. (2024), [High-speed odor sensing using miniaturized electronic nose](https://doi.org/10.1126/sciadv.adp1764), *Sci. Adv.* 10, eadp1764. A miniature nose with high-bandwidth readout. Its data are public. *Used in [01](../modules/01-molecules-and-measurement.md), [16](../modules/16-olfaction-and-active-sampling.md).*
- Dennler, Rastogi, Fonollosa, van Schaik & Schmuker (2022), [Drift in a popular metal oxide sensor dataset reveals limitations for gas classification benchmarks](https://doi.org/10.1016/j.snb.2022.131668), *Sens. Actuators B* 361, 131668. Read before you trust any result on the drift benchmark. *Used in [01](../modules/01-molecules-and-measurement.md), [11](../modules/11-calibration-and-uncertainty.md), [15](../modules/15-machine-learning-and-domain-shift.md), [16](../modules/16-olfaction-and-active-sampling.md), [20](../modules/20-system-design-and-evidence.md), [B8](../build/b8-four-element-array.md), [Lab 06](../labs/06-drift-and-validation.md).*
- Dennler, van Schaik & Schmuker (2024), [Limitations in odour recognition and generalization in a neuromorphic olfactory circuit](https://doi.org/10.1038/s42256-024-00952-1), *Nat. Mach. Intell.* 6, 1451–1453. The critique. Read with the [reply](https://doi.org/10.1038/s42256-024-00951-2) by Moyal, Imam & Cleland (2024), 1454–1456. *Used in [15](../modules/15-machine-learning-and-domain-shift.md), [16](../modules/16-olfaction-and-active-sampling.md), [20](../modules/20-system-design-and-evidence.md).*
- Dennler, True, van Schaik & Schmuker (2025), [Neuromorphic principles for machine olfaction](https://doi.org/10.1088/2634-4386/add0dc), *Neuromorph. Comput. Eng.* 5, 023001. What event-based sensing could bring to fast olfaction. *Used in [16](../modules/16-olfaction-and-active-sampling.md).*

### Related work

- Imam & Cleland (2020), [Rapid online learning and robust recall in a neuromorphic olfactory circuit](https://doi.org/10.1038/s42256-020-0159-4), *Nat. Mach. Intell.* 2, 181–191. The claim: odours learned online by a spiking circuit. *Used in [15](../modules/15-machine-learning-and-domain-shift.md), [16](../modules/16-olfaction-and-active-sampling.md), [20](../modules/20-system-design-and-evidence.md).*
- Martinez, Burgués & Marco (2019), [Fast measurements with MOX sensors: a least-squares approach to blind deconvolution](https://doi.org/10.3390/s19184029), *Sensors* 19, 4029. Undoing a slow sensor’s response in software. *Used in [14](../modules/14-signal-processing-and-features.md).*

[![Two rows of boxes. Top: a benchmark, Vergara and colleagues 2012, leads to its audit, Dennler and colleagues 2022. Bottom: a claim, Imam and Cleland 2020, leads to the critique by Dennler, van Schaik and Schmuker 2024 and then to the reply by Moyal, Imam and Cleland 2024.](../assets/figures/lib-claim-and-check.svg)](../assets/figures/lib-claim-and-check.svg)

*Two places on this page where a result is listed with its check. Read each set as one item.*

## Plume physics and search theory

**Route.** Murlis for the picture, Crimaldi & Koseff for the measurement, Celani for the statistics, Vergassola for what a searcher can do with them.

### Crimaldi and colleagues

- Crimaldi & Koseff (2001), [High-resolution measurements of the spatial and temporal scalar structure of a turbulent plume](https://doi.org/10.1007/s003480000263), *Exp. Fluids* 31, 90–102. The filaments, measured. *Used in [16](../modules/16-olfaction-and-active-sampling.md), [17](../modules/17-navigation-by-scent.md).*
- Connor, McHugh & Crimaldi (2018), [Quantification of airborne odor plumes using planar laser-induced fluorescence](https://doi.org/10.1007/s00348-018-2591-3), *Exp. Fluids* 59, 137. Laser imaging of an odour plume in air. *Used in [16](../modules/16-olfaction-and-active-sampling.md), [17](../modules/17-navigation-by-scent.md).*
- Stark, True, Crimaldi & Victor (2026), [Temporal reformatting of odor signals by flow environments](https://doi.org/10.1103/mrkx-yldh), *PRX Life* 4, 023013. The flow as a signal-processing stage before any sensor. *Extends [16](../modules/16-olfaction-and-active-sampling.md).*
- Gumaste, Coronas-Samano, Hengenius et al. (2020), [A comparison between mouse, in silico, and robot odor plume navigation reveals advantages of mouse odor tracking](https://doi.org/10.1523/ENEURO.0212-19.2019), *eNeuro* 7, ENEURO.0212-19.2019. Mouse, model and robot in one arena. *Used in [20](../modules/20-system-design-and-evidence.md).*

### Celani, Vergassola and colleagues

- Celani, Villermaux & Vergassola (2014), [Odor landscapes in turbulent environments](https://doi.org/10.1103/PhysRevX.4.041015), *Phys. Rev. X* 4, 041015. The statistics of whiffs and blanks. *Used in [16](../modules/16-olfaction-and-active-sampling.md), [17](../modules/17-navigation-by-scent.md).*
- Vergassola, Villermaux & Shraiman (2007), ['Infotaxis' as a strategy for searching without gradients](https://doi.org/10.1038/nature05464), *Nature* 445, 406–409. Search by expected information gain when hits are rare. *Used in [17](../modules/17-navigation-by-scent.md), [19](../modules/19-multimodal-fusion.md), [Lab 09](../labs/09-search-strategies.md).*
- Reddy, Murthy & Vergassola (2022), [Olfactory sensing and navigation in turbulent environments](https://doi.org/10.1146/annurev-conmatphys-031720-032754), *Annu. Rev. Condens. Matter Phys.* 13, 191–213. Review joining plume statistics to search and learning. *Extends [17](../modules/17-navigation-by-scent.md).*

### Animal and learned search

- Murlis, Elkinton & Cardé (1992), [Odor plumes and how insects use them](https://doi.org/10.1146/annurev.en.37.010192.002445), *Annu. Rev. Entomol.* 37, 505–532. The classic account from the insect’s side. *Used in [17](../modules/17-navigation-by-scent.md).*
- Singh, van Breugel, Rao & Brunton (2023), [Emergent behaviour and neural dynamics in artificial agents tracking odour plumes](https://doi.org/10.1038/s42256-022-00599-w), *Nat. Mach. Intell.* 5, 58–70. Trained agents rediscover surging and casting. *Used in [17](../modules/17-navigation-by-scent.md).*

[![Four small panels: thin filaments wandering downwind of a source; the same structure as an image; a record at one point made of whiffs and blanks; a search path that sweeps from side to side and closes on the source.](../assets/figures/lib-plume-four-views.svg)](../assets/figures/lib-plume-four-views.svg)

*Synthetic data. The route of this section in one row: the picture, the measurement, the statistics and the searcher. The search path is a sketch, not a simulation.*

## Navigation by scent

**Route.** Kowadlo & Russell for the problem. Lilienthal (2009) for mapping, Shigaki (2018) for reactive search, Burgués (2019) and Duisterhof for small drones. Francis for what has been tried since.

### Surveys

- Kowadlo & Russell (2008), [Robot odor localization: a taxonomy and survey](https://doi.org/10.1177/0278364908095118), *Int. J. Robot. Res.* 27, 869–894. The sub-tasks of a search. Start here. *Used in [17](../modules/17-navigation-by-scent.md).*
- Francis, Li, Griffiths & Sienz (2022), [Gas source localization and mapping with mobile robots: a review](https://doi.org/10.1002/rob.22109), *J. Field Robot.* 39, 1341–1373. A recent broad review. *Used in [17](../modules/17-navigation-by-scent.md).*

### Lilienthal, Fan, Hernandez Bennetts, Neumann and colleagues

- Lilienthal, Loutfi & Duckett (2006), [Airborne chemical sensing with mobile robots](https://doi.org/10.3390/s6111616), *Sensors* 6, 1616–1678. Review of experiments: mapping, trail following, localisation. *Extends [17](../modules/17-navigation-by-scent.md).*
- Lilienthal, Reggente, Trincavelli, Blanco & Gonzalez (2009), [A statistical approach to gas distribution modelling with mobile robots: the Kernel DM+V algorithm](https://doi.org/10.1109/IROS.2009.5354304), *IROS 2009*, 570–576. Mean and variance maps from point readings. *Used in [17](../modules/17-navigation-by-scent.md).*
- Hernandez Bennetts, Schaffernicht, Pomareda, Lilienthal, Marco & Trincavelli (2014), [Combining non selective gas sensors on a mobile robot for identification and mapping of multiple chemical compounds](https://doi.org/10.3390/s140917331), *Sensors* 14, 17331–17352. Open-access statement of the mapping equations; several gases. *Used in [17](../modules/17-navigation-by-scent.md).*
- Hernandez Bennetts, Lilienthal, Neumann & Trincavelli (2012), [Mobile robots for localizing gas emission sources on landfill sites: is bio-inspiration the way to go?](https://doi.org/10.3389/fneng.2011.00020), *Front. Neuroeng.* 4, 20. The case for mapping over bio-inspired search on open sites. *Used in [17](../modules/17-navigation-by-scent.md).*
- Neumann, Asadi, Lilienthal, Bartholmai & Schiller (2012), [Autonomous gas-sensitive microdrone: wind vector estimation and gas distribution mapping](https://doi.org/10.1109/MRA.2012.2184671), *IEEE Robot. Autom. Mag.* 19, 50–61. A drone that estimates wind as well as gas. *Used in [17](../modules/17-navigation-by-scent.md), [19](../modules/19-multimodal-fusion.md).*
- Fan, Hernandez Bennetts, Schaffernicht & Lilienthal (2019), [Towards gas discrimination and mapping in emergency response scenarios using a mobile robot with an electronic nose](https://doi.org/10.3390/s19030685), *Sensors* 19, 685. Mapping combined with telling gases apart. *Used in [15](../modules/15-machine-learning-and-domain-shift.md), [17](../modules/17-navigation-by-scent.md).*
- Fan, Schaffernicht & Lilienthal (2022), [Ensemble learning-based approach for gas detection using an electronic nose in robotic applications](https://doi.org/10.3389/fchem.2022.863838), *Front. Chem.* 10, 863838. Detecting a change without knowing the gases in advance. *Used in [15](../modules/15-machine-learning-and-domain-shift.md).*
- Wiedemann, Shutin & Lilienthal (2019), [Model-based gas source localization strategy for a cooperative multi-robot system …](https://doi.org/10.1016/j.robot.2019.03.014), *Robot. Auton. Syst.* 118, 66–79. Several robots share one physics-based belief. *Used in [17](../modules/17-navigation-by-scent.md).*

### Burgués, Marco and colleagues

- Burgués, Hernández, Lilienthal & Marco (2019), [Smelling nano aerial vehicle for gas source localization and mapping](https://doi.org/10.3390/s19030478), *Sensors* 19, 478. A 27 g drone maps an ethanol source in three dimensions in under 3 min. *Used in [01](../modules/01-molecules-and-measurement.md), [17](../modules/17-navigation-by-scent.md).*

Their detection-limit paper is under [calibration](systems-and-validation.md#calibration-and-uncertainty).

[![Three tiles with small four-rotor craft: one of 27 grams that maps an ethanol source in three dimensions in under 3 minutes; three of 37.5 grams each that seek a gas source together; and one that carries a moth antenna as its sensor.](../assets/figures/lib-small-searchers.svg)](../assets/figures/lib-small-searchers.svg)

*Three small craft from this section, with the figures their entries give: Burgués above, Duisterhof and Anderson below.*

### Shigaki and colleagues

- Shigaki, Sakurai, Ando, Kurabayashi & Kanzaki (2018), [Time-varying moth-inspired algorithm for chemical plume tracing in turbulent environment](https://doi.org/10.1109/LRA.2017.2730361), *IEEE Robot. Autom. Lett.* 3, 76–83. A moth-inspired surge-and-cast rule with time-varying parameters. *Used in [17](../modules/17-navigation-by-scent.md).*
- Yamada, Ohashi, Hosoda, Kurabayashi & Shigaki (2021), [Multisensory-motor integration in olfactory navigation of silkmoth, Bombyx mori, using virtual reality system](https://doi.org/10.7554/eLife.72001), *eLife* 10, e72001. How a moth weighs odour, wind and vision, measured in virtual reality. *Used in [19](../modules/19-multimodal-fusion.md).*
- Shigaki, Yamada, Kurabayashi & Hosoda (2023), [Robust moth-inspired algorithm for odor source localization using multimodal information](https://doi.org/10.3390/s23031475), *Sensors* 23, 1475. The robot version, tested indoors and outdoors. *Used in [19](../modules/19-multimodal-fusion.md).*
- Shigaki, Yokota, Sekiwa, Kurabayashi & Owaki (2026), [Insect-inspired adaptive behavioral compensation strategy against olfactory sensory deficiency for robotic odor source localization](https://doi.org/10.1038/s44182-026-00080-5), *npj Robot.* 4, 12. What a searcher does when a sensor fails. *Extends [17](../modules/17-navigation-by-scent.md).*

### Duisterhof, de Croon and nano-drones

- Duisterhof, Li, Burgués, Reddi & de Croon (2021), [Sniffy Bug: a fully autonomous swarm of gas-seeking nano quadcopters in cluttered environments](https://doi.org/10.1109/IROS51168.2021.9636217), *IROS 2021*, 9099–9106. Three 37.5 g drones seek a gas source together. *Used in [17](../modules/17-navigation-by-scent.md).*
- Erwich, Duisterhof & de Croon (2024), [GSL-Bench: high fidelity gas source localization benchmarking tool](https://doi.org/10.1109/ICRA57147.2024.10610755), *ICRA 2024*, 17672–17678. A simulated benchmark for comparing algorithms. *Used in [17](../modules/17-navigation-by-scent.md), [20](../modules/20-system-design-and-evidence.md), [Lab 09](../labs/09-search-strategies.md).*
- Anderson, Sullivan, Horiuchi, Fuller & Daniel (2020), [A bio-hybrid odor-guided autonomous palm-sized air vehicle](https://doi.org/10.1088/1748-3190/abbd81), *Bioinspir. Biomim.* 16, 026002. A moth antenna as the sensor on a nano-drone. *Used in [01](../modules/01-molecules-and-measurement.md), [17](../modules/17-navigation-by-scent.md).*

### Monroy, Gonzalez-Jimenez and colleagues

- Monroy, Hernandez-Bennetts, Fan, Lilienthal & Gonzalez-Jimenez (2017), [GADEN: a 3D gas dispersion simulator for mobile robot olfaction in realistic environments](https://doi.org/10.3390/s17071479), *Sensors* 17, 1479. An open simulator of gas dispersion for robot tests. *Used in [17](../modules/17-navigation-by-scent.md), [Lab 09](../labs/09-search-strategies.md).*
- Ojeda, Monroy & Gonzalez-Jimenez (2021), [Information-driven gas source localization exploiting gas and wind local measurements for autonomous mobile robots](https://doi.org/10.1109/LRA.2021.3057290), *IEEE Robot. Autom. Lett.* 6, 1320–1326. Local wind readings inside the belief update. *Used in [17](../modules/17-navigation-by-scent.md), [19](../modules/19-multimodal-fusion.md), [Lab 11](../labs/11-fusing-vision-gas-and-wind.md).*

## Human–machine alignment in scent

**Route.** Keller & Vosshall for what a rating dataset is. Keller (2017) and Lee (2023) for predicting ratings from structure. Mainland for why people disagree. Snitz and Ravia for a distance between smells.

> **Did you know?**
>
> [![One molecule with three arrows to three reports of its smell: sweaty and urinous, sweet and floral, and no smell at all.](../assets/figures/fact-androstenone.svg){: .fact-art}](../assets/figures/fact-androstenone.svg)
>
> Androstenone smells offensive ("sweaty, urinous") to some people, pleasant ("sweet, floral") to others and of nothing to the rest; a common variant of one receptor gene, OR7D4, accounts for part of the difference. The entries below treat a rating as a property of the rater as well as of the molecule.
>
> Source: [Keller et al. 2007](https://doi.org/10.1038/nature06162), *Nature*.
> {: .fact-source}
{: .fact-box}

### Mainland, Keller, Vosshall and colleagues

- Keller & Vosshall (2016), [Olfactory perception of chemically diverse molecules](https://doi.org/10.1186/s12868-016-0287-2), *BMC Neurosci.* 17, 55. 55 people rate 480 molecules on intensity, pleasantness and 20 descriptors. *Used in [18](../modules/18-human-machine-alignment.md), [Lab 10](../labs/10-aligning-with-human-ratings.md).*
- Keller, Gerkin, Guan et al. (2017), [Predicting human olfactory perception from chemical features of odor molecules](https://doi.org/10.1126/science.aal2014), *Science* 355, 820–826. A crowd-sourced contest to predict such ratings from structure. *Used in [18](../modules/18-human-machine-alignment.md).*
- Mainland, Keller, Li et al. (2014), [The missense of smell: functional variability in the human odorant receptor repertoire](https://doi.org/10.1038/nn.3598), *Nat. Neurosci.* 17, 114–120. Any two people differ at many receptors: there is no single human nose. *Used in [18](../modules/18-human-machine-alignment.md).*
- Trimmer, Keller, Murphy et al. (2019), [Genetic variation across the human olfactory receptor repertoire alters odor perception](https://doi.org/10.1073/pnas.1804106115), *PNAS* 116, 9475–9480. Receptor genetics tied to perceived intensity and pleasantness in 332 people. *Used in [18](../modules/18-human-machine-alignment.md).*
- Satarifard, Sisson, Han et al. (2026), [A semantic-based community model for high-fidelity tuning of olfactory mixture distances](https://doi.org/10.1073/pnas.2611057123), *PNAS* 123, e2611057123. A community challenge on perceptual distance between mixtures. *Extends [18](../modules/18-human-machine-alignment.md).*

### Sobel's group

- Snitz, Yablonka, Weiss, Frumin, Khan & Sobel (2013), [Predicting odor perceptual similarity from odor structure](https://doi.org/10.1371/journal.pcbi.1003184), *PLoS Comput. Biol.* 9, e1003184. Similarity of mixtures predicted from one structure vector each. *Used in [18](../modules/18-human-machine-alignment.md), [Lab 10](../labs/10-aligning-with-human-ratings.md).*
- Ravia, Snitz, Honigstein et al. (2020), [A measure of smell enables the creation of olfactory metamers](https://doi.org/10.1038/s41586-020-2891-7), *Nature* 588, 118–123. A physicochemical distance that predicts perceived similarity. *Used in [18](../modules/18-human-machine-alignment.md).*

### Brian K. Lee, Joel D. Mainland, Wiltschko and colleagues

- Lee, Brian K.; Mayhew, Emily J.; Sanchez-Lengeling, Benjamin; et al., including Joel D. Mainland (2023), [A principal odor map unifies diverse tasks in olfactory perception](https://doi.org/10.1126/science.ade4401), *Science* 381, 999–1006. A learned odour map, tested prospectively on 400 new molecules. *Used in [18](../modules/18-human-machine-alignment.md).*
- Tom, Ser, Rajaonson, Lo, Park, Lee & Sanchez-Lengeling (2025), [Does this smell the same? Learning representations of olfactory mixtures using inductive biases](https://doi.org/10.1088/2632-2153/adfffc), *Mach. Learn.: Sci. Technol.* 6, 035063. The odour map extended to mixtures. *Used in [18](../modules/18-human-machine-alignment.md).*

[![Three tiles of numbers from this section: 55 people, 480 molecules and 20 descriptors in Keller and Vosshall 2016; 332 people in Trimmer and colleagues 2019; 400 new molecules in Lee and colleagues 2023.](../assets/figures/lib-ratings-in-numbers.svg)](../assets/figures/lib-ratings-in-numbers.svg)

*The sizes of three studies listed above. Read the size of the panel before the result.*

### Mershin and colleagues: machine and biological noses

- Guest, Harris, Sfanos, … & Mershin (2021), [Feasibility of integrating canine olfaction with chemical and microbial profiling of urine to detect lethal prostate cancer](https://doi.org/10.1371/journal.pone.0245530), *PLoS ONE* 16, e0245530. Trained dogs as the reference a machine nose is judged against. A feasibility study. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md), [18](../modules/18-human-machine-alignment.md).*
- Rotteveel, Lee, Kountouri, … & Mershin (2025), [Towards robust medical machine olfaction: debiasing GC-MS data enhances prostate cancer diagnosis from urine volatiles](https://doi.org/10.1371/journal.pone.0314742), *PLOS One* 20, e0314742. Learning from whole chromatograms after removing bias. *Used in [12](../modules/12-breath-sensing-and-clinical-evidence.md), [18](../modules/18-human-machine-alignment.md).*
- McCaul, Mershin & Bondar (2021), [Diffusion fails to make a stink](https://doi.org/10.1063/5.0044064), *Phys. Fluids* 33, 031801. Diffusion alone cannot support scent tracking; turbulence must be modelled. *Extends [16](../modules/16-olfaction-and-active-sampling.md).*
- Mershin, Stefanou, Rotteveel et al. (2025), [Machine olfaction and embedded AI are shaping the new global sensing industry](https://doi.org/10.48550/arXiv.2510.19660), arXiv preprint. Preprint. An overview of applications and of receptor-based sensors. *Extends [20](../modules/20-system-design-and-evidence.md).*

## Multimodal fusion

**Route.** Ishida for the first idea. Monroy (2018) for vision that names likely sources. Ojeda and Yamada ([above](#navigation-by-scent)) for wind, and for how a moth weighs its senses. Then Park for vision-language models.

### Monroy, Gonzalez-Jimenez and colleagues

- Monroy, Ruiz-Sarmiento, Moreno, Melendez-Fernandez, Galindo & Gonzalez-Jimenez (2018), [A semantic-based gas source localization with a mobile robot combining vision and chemical sensing](https://doi.org/10.3390/s18124174), *Sensors* 18, 4174. Recognised objects narrow the list of candidate sources. *Used in [19](../modules/19-multimodal-fusion.md), [Lab 11](../labs/11-fusing-vision-gas-and-wind.md).*
- Monroy, Ruiz-Sarmiento, Moreno, Galindo & Gonzalez-Jimenez (2019), [Olfaction, vision, and semantics for mobile robots. Results of the IRO project](https://doi.org/10.3390/s19163488), *Sensors* 19, 3488. Five years of combining olfaction and vision, summarised. *Used in [19](../modules/19-multimodal-fusion.md).*

### Other groups

- Ishida, Tanaka, Taniguchi & Moriizumi (2006), [Mobile robot navigation using vision and olfaction to search for a gas/odor source](https://doi.org/10.1007/s10514-006-7100-5), *Auton. Robots* 20, 231–238. An early robot with a camera and a gas sensor. *Used in [19](../modules/19-multimodal-fusion.md).*
- van Breugel, Riffell, Fairhall & Dickinson (2015), [Mosquitoes use vision to associate odor plumes with thermal targets](https://doi.org/10.1016/j.cub.2015.06.046), *Curr. Biol.* 25, 2123–2129. An animal that chains odour, vision and heat. *Used in [19](../modules/19-multimodal-fusion.md).*
- Hassan, Wang & Mahmud (2024), [Robotic odor source localization via vision and olfaction fusion navigation algorithm](https://doi.org/10.3390/s24072309), *Sensors* 24, 2309. One navigation rule that uses camera and plume. *Used in [19](../modules/19-multimodal-fusion.md).*
- Park, Jang, Kim, Lee, Kim & Oh (2026), [Semantic-GSL: vision-language semantics for information-theoretic gas source localization](https://doi.org/10.1109/LRA.2026.3746162), *IEEE Robot. Autom. Lett.* 11, 14180–14187. Vision-language semantics inside an information-driven search. *Used in [19](../modules/19-multimodal-fusion.md), [Lab 11](../labs/11-fusing-vision-gas-and-wind.md).*

[![A dot for each of the 75 entries on this page, in eight rows by section, against year of publication from 1982 to 2026. Dots are sparse before 2005 and dense after 2015.](../assets/figures/lib-readings-by-year.svg)](../assets/figures/lib-readings-by-year.svg)

*All 75 entries on this page by section and year, the two sections below included. The earliest is from 1982; 56 date from 2016 or later.*

## Kordel Kade France and collaborators: from sensing to embodied systems

**Route.** Start with the transient-inference and calibration studies, then compare navigation and multimodal evaluation. The [clinical studies with Shalini Prasad and collaborators](systems-and-validation.md#breath-and-clinical-evidence) provide a separate route through analytical and clinical evidence. Status labels distinguish conference contributions, preprints and model cards; they are not interchangeable evidence.

- France, Kordel Kade (2025), [Chronoamperometry with Room-Temperature Ionic Liquids: Sub-Second Inference Techniques](https://arxiv.org/abs/2506.04540). IEEE BioSensors 2025 contribution; author manuscript. Early-transient inference, with inference latency distinguished from physical response. *Used in [06](../modules/06-electrochemical-methods.md).*
- France, Kordel Kade; Daescu, Ovidiu; Paul, Anirban; & Prasad, Shalini (2025), [Olfactory Inertial Odometry: Sensor Calibration and Drift Compensation](https://arxiv.org/abs/2506.04539). IEEE INERTIAL 2025 conference paper; author manuscript. Registration and drift calibration in a robot-arm setting. *Used in [11](../modules/11-calibration-and-uncertainty.md).*
- France, Kordel Kade; Peddi, R.; Dennler, Nik; & Daescu, Ovidiu (2025), [Position: Olfaction Standardization is Essential for the Advancement of Embodied Artificial Intelligence](https://arxiv.org/abs/2506.00398). **Position preprint.** Shared tasks, datasets and evaluation as a research agenda. *Used in [20](../modules/20-system-design-and-evidence.md).*
- France, Kordel Kade & Daescu, Ovidiu (2025), [Diffusion Graph Neural Networks and Dataset for Robust Olfactory Navigation in Hazard Robotics](https://arxiv.org/abs/2506.00455). **Preprint.** Dataset and representation construction; distinguish generated candidates from experimentally validated compounds and paired observations. *Used in [18](../modules/18-human-machine-alignment.md).*
- France, Kordel Kade & Daescu, Ovidiu (2025), [Olfactory Inertial Odometry: Methodology for Effective Robot Navigation by Scent](https://arxiv.org/abs/2506.02373). **Preprint.** Relate scent to motion while retaining the reported experimental platform's limits. *Used in [17](../modules/17-navigation-by-scent.md).*
- France, Kordel Kade; Daescu, Ovidiu; Khan, L.; & Peddi, R. (2026), [Chasing Ghosts: A Simulation-to-Real Olfactory Navigation Stack with Optional Vision Augmentation](https://arxiv.org/abs/2602.19577). **Preprint.** Separate simulation, physical transfer and the incremental contribution of vision. *Used in [17](../modules/17-navigation-by-scent.md).*
- France, Kordel Kade & Daescu, Ovidiu (2026), [Grow-Prune-Freeze Networks: Adaptive & Continual Learning Technique for Olfactory Navigation](https://arxiv.org/abs/2605.25170). **Accepted RLC 2026 Reinforcement Learning in Big Worlds Workshop poster, per the arXiv record.** Evaluate adaptation alongside retention and forgetting. *Used in [15](../modules/15-machine-learning-and-domain-shift.md).*
- France, Kordel Kade (2026), [COLIP-2: Olfaction-Vision-Language Embeddings](https://arxiv.org/abs/2607.17559). **Preprint/model card.** Multimodal alignment and its evaluation; internally reported results do not establish environmental chemical truth. *Used in [19](../modules/19-multimodal-fusion.md), [O7](../odk-track.md#o7).*
- France, Kordel Kade (2026), [The German Tank Problem & Navigating by Scent](https://arxiv.org/abs/2610.34583). **Preprint.** Proposed source-declaration bounds; read the assumptions and test false declarations. *Used in [17](../modules/17-navigation-by-scent.md).*

## Valentina Parma, Joel Mainland and human measurement

**Route.** Operational definitions before model fitting: distinguish detection, intensity, identification and the kind of reference each supplies.

> **Did you know?**
>
> [![The number minus 79.7 above a bar that fills 79.7 percent of a 100-point scale.](../assets/figures/fact-smell-loss-survey.svg){: .fact-art}](../assets/figures/fact-smell-loss-survey.svg)
>
> In the first 11 days of a 2020 international survey, 4,039 people with COVID-19 reported that their sense of smell had fallen by a mean of 79.7 points on a 100-point scale. The number is a self-report, which is why the entries below ask what kind of reference each measurement supplies.
>
> Source: [Parma et al. 2020](https://doi.org/10.1093/chemse/bjaa041), *Chemical Senses*.
> {: .fact-source}
{: .fact-box}

- Parma, Valentina; Hannum, M. E.; O’Leary, M.; Pellegrino, R.; Rawson, N. E.; Reed, D. R.; & Dalton, P. H. (2021), [SCENTinel 1.0: Development of a Rapid Test to Screen for Smell Loss](https://doi.org/10.1093/chemse/bjab012), *Chemical Senses* 46, bjab012. Peer-reviewed development of a human smell test; separate detection, intensity and identification. This is unrelated to the Scentience ODK. *Used in [18](../modules/18-human-machine-alignment.md).*
- Parma, Valentina; Ohla, Kathrin; Veldhuizen, Maria G.; et al. (2020), [More Than Smell—COVID-19 Is Associated With Severe Impairment of Smell, Taste, and Chemesthesis](https://doi.org/10.1093/chemse/bjaa041), *Chemical Senses* 45(7), 609–622. Peer-reviewed study; distinguish sensory modalities and self-reported evidence. *Extends [18](../modules/18-human-machine-alignment.md).*
- Parma, Valentina; Mainland, Joel D.; Hwang, L.-D.; Kedziora, R. J.; Pineau, N.; Gerkin, R. C.; & Niv, M. Y. (2026), [FAIR chemosensory data: Unlocking AI for flavour, food and health](https://doi.org/10.1016/j.tifs.2026.105545), *Trends in Food Science & Technology* 169, 105545. Published **commentary** on reusable chemosensory data and metadata. *Used in [20](../modules/20-system-design-and-evidence.md).*
- Singh, V.; Murphy, N. R.; Balasubramanian, V.; & Mainland, Joel D. (2019), [Competitive binding predicts nonlinear responses of olfactory receptors to complex mixtures](https://doi.org/10.1073/pnas.1813230116), *PNAS* 116(19), 9598–9603. Peer-reviewed receptor study; a biological comparison for testing mixture additivity, not a model of an electrochemical film. *Used in [13](../modules/13-arrays-and-selectivity.md).*
- Sanchez-Lengeling, B.; Wei, J. N.; Lee, Brian K.; Gerkin, R. C.; Aspuru-Guzik, A.; & Wiltschko, A. B. (2019), [Machine Learning for Scent: Learning Generalizable Perceptual Representations of Small Molecules](https://arxiv.org/abs/1910.10685). **Preprint.** A molecular-graph representation route into the later principal odor map. *Extends [18](../modules/18-human-machine-alignment.md).*
