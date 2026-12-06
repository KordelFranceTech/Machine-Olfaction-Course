---
layout: course
title: "Library: chemistry, electrochemistry and ionic liquids"
section: library
kicker: "Library · Parts 1 and 2"
meta: "Reading for Modules 01–06 and stages B0–B3"
description: "Reading for the first two parts of the course, in the order that serves the build. Tags are explained on the Library page."
---

Reading for the first two parts of the course, in the order that serves the build. Tags are explained on the [Library page](index.md#four-lists).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Reference data and vocabulary

Look things up here; do not read them through.

- BIPM (2019), [The International System of Units (SI), 9th edition](https://doi.org/10.59161/AUEZ1291), SI Brochure. Units, prefixes and how to write a quantity. *Used in [01](../modules/01-molecules-and-measurement.md).*
- JCGM (2012), [International vocabulary of metrology (VIM), 3rd edition](https://doi.org/10.59161/JCGM200-2012), JCGM 200:2012. What measurand, calibration and uncertainty mean. *Used in [01](../modules/01-molecules-and-measurement.md).*
- NIST; Linstrom, ed. (1997), [NIST Chemistry WebBook](https://doi.org/10.18434/T4D303), NIST Standard Reference Database 69. Vapour pressures and thermochemistry, each with its source. *Used in [01](../modules/01-molecules-and-measurement.md), [07](../modules/07-sampling-and-fluidics.md), [11](../modules/11-calibration-and-uncertainty.md), [B7](../build/b7-calibration.md).*
- NIST (2026), [ILThermo: ionic liquids database](https://ilthermo.boulder.nist.gov), NIST Standard Reference Database 147. Viscosity, conductivity and density of the candidate liquids. *Used in [05](../modules/05-ionic-liquids-and-materials.md), [09](../modules/09-sample-storage-and-modularity.md), [10](../modules/10-electronics-and-embedded-systems.md).*
- Sander (2023), [Compilation of Henry's law constants (version 5.0.0) for water as solvent](https://doi.org/10.5194/acp-23-10901-2023), *Atmos. Chem. Phys.* 23, 10901–12440. Gas–water partitioning. Not valid for an ionic liquid. *Used in [03](../modules/03-transport-and-partitioning.md), [08](../modules/08-humidity-filtration-and-conditioning.md), [Lab 01](../labs/01-units-and-measurement.md).*
- IUPAC (2025), *Compendium of Chemical Terminology* (Gold Book): [electrochemical potential](https://doi.org/10.1351/goldbook.E01945), [Nernst equation](https://doi.org/10.1351/goldbook.09068), [Cottrell equation](https://doi.org/10.1351/goldbook.09069). Three definitions with their assumptions. *Extends [02](../modules/02-thermodynamics-and-redox.md), [03](../modules/03-transport-and-partitioning.md).*
- Bard, Faulkner & White (2022), [Electrochemical Methods: Fundamentals and Applications, 3rd edition](https://www.wiley.com/en-us/electrochemical-methods-fundamentals-and-applications-3rd-edition-p-9781119334064), Wiley. The standard textbook, for any derivation the modules skip. *Used in [02](../modules/02-thermodynamics-and-redox.md).*

## Part 1: foundations

**Route.** Read [Persaud & Dodd (1982)](olfaction-and-data.md#arrays-features-and-drift) for the idea, Buzzeo, Hardacre & Compton (2004, [below](#part-2-the-film)) for the film, then the two oxygen papers here. They supply every input of the stage B0 model.

- Buzzeo, Klymenko, Wadhawan, Hardacre, Seddon & Compton (2003), [Voltammetry of oxygen in the room-temperature ionic liquids … : one-electron reduction to form superoxide](https://doi.org/10.1021/jp0304834), *J. Phys. Chem. A* 107, 8872–8878. Oxygen in [EMIM][NTf₂]: the diffusion coefficient behind stage B0. *Used in [02](../modules/02-thermodynamics-and-redox.md), [03](../modules/03-transport-and-partitioning.md), [05](../modules/05-ionic-liquids-and-materials.md), [06](../modules/06-electrochemical-methods.md), [B0](../build/b0-model-and-parts.md), [B3](../build/b3-choose-the-potential.md).*
- Tanner, Xiong, Barnes & Compton (2014), [One electron oxygen reduction in room temperature ionic liquids: a comparative study of Butler–Volmer and symmetric Marcus–Hush theories using microdisc electrodes](https://doi.org/10.1016/j.jelechem.2014.05.022), *J. Electroanal. Chem.* 727, 59–68. Tabulated oxygen solubilities and kinetics across liquids. *Used in [02](../modules/02-thermodynamics-and-redox.md), [03](../modules/03-transport-and-partitioning.md), [B0](../build/b0-model-and-parts.md), [B3](../build/b3-choose-the-potential.md).*
- Elgrishi, Rountree, McCarthy, Rountree, Eisenhart & Dempsey (2018), [A practical beginner's guide to cyclic voltammetry](https://doi.org/10.1021/acs.jchemed.7b00361), *J. Chem. Educ.* 95, 197–206. Free, practical and written for newcomers. *Used in [02](../modules/02-thermodynamics-and-redox.md), [06](../modules/06-electrochemical-methods.md).*

[![A grid of the 21 readings on this page against Modules 01 to 11, build stages B0, B3 and B7, and Labs 01 and 03. Filled cells cluster in Modules 01 to 06; the two oxygen papers of Part 1 also feed stages B0 and B3.](../assets/figures/lib-fundamentals-map.svg)](../assets/figures/lib-fundamentals-map.svg)

*Each row is a reading on this page. A filled cell marks a module, build stage or lab that cites it; read down a column to see what stands behind one module.*

## Part 2: the interface

**Route.** Kornyshev for the argument. [Module 04](../modules/04-electrode-interfaces.md) then lists the papers on layering, hysteresis and the cell constant of an interdigitated chip.

- Kornyshev (2007), [Double-layer in ionic liquids: paradigm change?](https://doi.org/10.1021/jp067857o), *J. Phys. Chem. B* 111, 5545–5557. Why dilute-solution theory fails when the liquid is all ions. *Used in [04](../modules/04-electrode-interfaces.md).*

## Part 2: the film

**Route.** Buzzeo, Hardacre & Compton for the case, Silvester for devices like the build's, O'Mahony for water, then Zeng's group for working sensors. [Module 05](../modules/05-ionic-liquids-and-materials.md) adds gel films, and [Module 13](../modules/13-arrays-and-selectivity.md) ionic-liquid arrays.

- Buzzeo, Hardacre & Compton (2004), [Use of room temperature ionic liquids in gas sensor design](https://doi.org/10.1021/ac040042w), *Anal. Chem.* 76, 4583–4588. The case for a membrane-free ionic-liquid gas sensor. *Used in [01](../modules/01-molecules-and-measurement.md), [03](../modules/03-transport-and-partitioning.md), [05](../modules/05-ionic-liquids-and-materials.md), [06](../modules/06-electrochemical-methods.md).*
- Silvester (2019), [New innovations in ionic liquid–based miniaturised amperometric gas sensors](https://doi.org/10.1016/j.coelec.2019.03.001), *Curr. Opin. Electrochem.* 15, 7–17. Short review of planar, low-volume devices like the build’s. *Used in [01](../modules/01-molecules-and-measurement.md), [04](../modules/04-electrode-interfaces.md), [05](../modules/05-ionic-liquids-and-materials.md), [06](../modules/06-electrochemical-methods.md).*
- O'Mahony, Silvester, Aldous, Hardacre & Compton (2008), [Effect of water on the electrochemical window and potential limits of room-temperature ionic liquids](https://doi.org/10.1021/je800678e), *J. Chem. Eng. Data* 53, 2884–2891. How much of the usable window water takes away. *Used in [01](../modules/01-molecules-and-measurement.md), [02](../modules/02-thermodynamics-and-redox.md), [04](../modules/04-electrode-interfaces.md), [05](../modules/05-ionic-liquids-and-materials.md), [06](../modules/06-electrochemical-methods.md).*
- Freire, Neves, Marrucho, Coutinho & Fernandes (2010), [Hydrolysis of tetrafluoroborate and hexafluorophosphate counter ions in imidazolium-based ionic liquids](https://doi.org/10.1021/jp903292n), *J. Phys. Chem. A* 114, 3744–3749. Why a wet tetrafluoroborate film drifts and must not be heated. *Used in [05](../modules/05-ionic-liquids-and-materials.md), [10](../modules/10-electronics-and-embedded-systems.md).*
- Rehman & Zeng (2012), [Ionic liquids as green solvents and electrolytes for robust chemical sensor development](https://doi.org/10.1021/ar200330v), *Acc. Chem. Res.* 45, 1667–1677. One group’s account of what the liquid does in a sensor. *Used in [05](../modules/05-ionic-liquids-and-materials.md), [06](../modules/06-electrochemical-methods.md).*
- Wang, Guo, Mu et al. (2016), [Highly sensitive capacitive gas sensing at ionic liquid–electrode interfaces](https://doi.org/10.1021/acs.analchem.5b04677), *Anal. Chem.* 88, 1959–1964. Capacitance as the readout instead of current. *Used in [05](../modules/05-ionic-liquids-and-materials.md), [06](../modules/06-electrochemical-methods.md).*

## Part 2: the methods

**Route.** Elgrishi (above) before your first voltammogram, Lazanas & Prodromidis before your first impedance spectrum, Boukamp before your first fit. [Module 06](../modules/06-electrochemical-methods.md) lists the sensor papers and the open fitting code.

- Lazanas & Prodromidis (2023), [Electrochemical impedance spectroscopy: a tutorial](https://doi.org/10.1021/acsmeasuresciau.2c00070), *ACS Meas. Sci. Au* 3, 162–193. Impedance from phasors to circuits. Use the [correction](https://doi.org/10.1021/acsmeasuresciau.5c00007). *Used in [06](../modules/06-electrochemical-methods.md), [Lab 03](../labs/03-impedance-and-identifiability.md).*
- Boukamp (1995), [A linear Kronig–Kramers transform test for immittance data validation](https://doi.org/10.1149/1.2044210), *J. Electrochem. Soc.* 142, 1885–1894. A consistency test to run before fitting any circuit. *Used in [06](../modules/06-electrochemical-methods.md), [Lab 03](../labs/03-impedance-and-identifiability.md).*

## Comparative materials and biological sensing

> **Did you know?**
>
> [![Bar chart of intact olfactory receptor genes: African elephant 1,948, mouse and rat 1,000 to 1,200, dog about 800, person 396.](../assets/figures/fact-receptor-gene-counts.svg){: .fact-art}](../assets/figures/fact-receptor-gene-counts.svg)
>
> An African elephant has 1,948 intact olfactory receptor genes, the most found in any mammal studied; a person has 396, dogs about 800, and mice and rats 1,000 to 1,200. Gene count is not the same as sensitivity. The biosensors reviewed below borrow biology's own recognition, at the scale of an organ, a cell or a molecule.
>
> Source: [Niimura, Matsui & Touhara 2014](https://doi.org/10.1101/gr.169532.113), *Genome Research*.
> {: .fact-source}
{: .fact-box}

- Banga, Ivneet; Paul, Anirban; Muthukumar, Sriram; & Prasad, Shalini (2020), [Characterization of Room-Temperature Ionic Liquids to Study the Electrochemical Activity of Nitro Compounds](https://doi.org/10.3390/s20041124), *Sensors* 20(4), 1124. A peer-reviewed comparison of liquid-dependent electrochemical behaviour; read the controls and excitation method, without extending its analyte-specific conclusions. *Used in [05](../modules/05-ionic-liquids-and-materials.md), [06](../modules/06-electrochemical-methods.md).*
- Deng, Hongchao & Nakamoto, Takamichi (2023), [Biosensors for Odor Detection: A Review](https://doi.org/10.3390/bios13121000), *Biosensors* 13(12), 1000. A peer-reviewed review of organ, cell and molecular recognition approaches; stability and reproducibility differ by preparation. *Used in [01](../modules/01-molecules-and-measurement.md).*
