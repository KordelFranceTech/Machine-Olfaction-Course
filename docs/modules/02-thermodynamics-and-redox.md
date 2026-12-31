---
layout: course
title: "Thermodynamics and redox"
section: modules
kicker: "Module 02 · Part 1: foundations"
meta: "Graduate · about 4 hours · needs Module 01"
math: true
description: "Learn to read an electrode potential as an energy for electrons, apply the Nernst equation with its reference stated, tell a kinetic limit from a transport limit, and explain how stage B3…"
---

**After this module you can** read an electrode potential as an energy for electrons, apply the Nernst equation with its reference stated, tell a kinetic limit from a transport limit, and explain how stage B3 chooses an operating potential.

> **Path A · Scentience ODK (recommended)**
>
> Use the synthetic voltammograms of [stage B3](../build/b3-choose-the-potential.md) to learn what an operating potential means in an electrochemical sensor. These are a public teaching example, not the ODK’s internal settings. For the kit, ask the observable question: how does a reported channel change with environmental conditions? Keep temperature and humidity with the baseline at [O2](../odk-track.md#o2).
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B3](../build/b3-choose-the-potential.md) records voltammograms in nitrogen, dry air and humid air on a three-electrode chip, finds $$E_{1/2}$$ for oxygen, and sets the operating potential at least 150 mV beyond it and at least 150 mV short of the water current. It then transfers that potential to the two-terminal chip. [Stage B1](../build/b1-potentiostat-check.md) first proves the potentiostat on a resistor–capacitor network.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## An electrode sets the energy of electrons

When we bring gold into contact with a film of ionic liquid, we join an **electrode** that conducts electrons to an **electrolyte** that conducts ions. A molecule at this interface can gain electrons (**reduction**) or lose them (**oxidation**).

$$ \mathrm{Ox} + n\,e^- \rightleftharpoons \mathrm{Red} $$

The reference build uses one such reaction. In a dry ionic liquid, oxygen takes one electron and becomes superoxide ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)):

$$ \mathrm{O_2} + e^- \rightleftharpoons \mathrm{O_2^{\bullet-}} $$

The electrode **potential** $$E$$ is energy per unit charge. As we make it more negative, we raise the energy of the electrons in the gold until transfer to oxygen becomes energetically favourable. For a complete cell transferring $$n$$ electrons per reaction, the change in Gibbs energy is

$$ \Delta G = -nFE_\mathrm{cell} $$

where $$F = 96\,485$$ C/mol is the Faraday constant. Moving one electron through 1.0 V amounts to 96.5 kJ/mol, so a few volts span the energies of chemical bonds. In this sense, our adjustable potential acts as a chemical reagent.

Whether a current flows, and how large it is, depends on three separate questions.

| Question | Decided by | Quantities | Where |
| --- | --- | --- | --- |
| Is the reaction downhill? | Thermodynamics | Potential, activities | This module |
| Is electron transfer fast? | Kinetics | Exchange current, overpotential | This module |
| Can the reactant arrive fast enough? | Transport | Diffusion coefficient, film thickness | [Module 03](03-transport-and-partitioning.md) |

The standard text is [Bard, Faulkner & White, *Electrochemical Methods*](https://www.wiley.com/en-us/electrochemical-methods-fundamentals-and-applications-3rd-edition-p-9781119334064); [Elgrishi et al. (2018)](https://doi.org/10.1021/acs.jchemed.7b00361) is a free and practical introduction.

## The Nernst equation

At equilibrium no net current flows, and the potential is fixed by how much of each form is present:

$$ E_\mathrm{eq} = E^{\circ\prime} + \frac{RT}{nF}\,\ln\frac{a_\mathrm{Ox}}{a_\mathrm{Red}} $$

The **activity** $$a$$ is an effective concentration: concentration multiplied by a coefficient that equals one only in dilute solution. An ionic liquid is nowhere near dilute, so the **formal potential** $$E^{\circ\prime}$$ absorbs those coefficients and belongs to one liquid at one water content ([IUPAC](https://goldbook.iupac.org/terms/view/09068)).

At 25 °C, $$RT/F = 25.69$$ mV, so each tenfold change in the ratio moves the potential by $$59.16/n$$ mV.

**Worked example.** For one electron and $$a_\mathrm{Ox}/a_\mathrm{Red} = 100$$, $$E_\mathrm{eq} - E^{\circ\prime} = 25.69 \times \ln 100 = 118.3$$ mV. At a ratio of 10 it is 59.2 mV.

[![Left: the Nernst slope, 59.2 millivolts per decade for one electron. Right: one electrode potential read as three numbers against three references.](../assets/figures/m02-nernst-and-references.svg)](../assets/figures/m02-nernst-and-references.svg)

This logarithmic dependence allows us to measure concentrations spanning many decades at zero current. However, an error of only 1 mV translates into a 4 % error in concentration. In the reference build we operate far from equilibrium and measure a current proportional to concentration.

## A potential is always against something

If I told you I held the gold at −1.25 V, where would you put the second lead of your voltmeter? Since we can measure only potential differences, I must also specify the second electrode.

We choose as our **reference electrode** one whose potential remains constant because the activities of its redox couple are fixed and it carries almost no current. The same working electrode gives a different reading against each reference.

| Reference, in water at 25 °C | Position on the hydrogen scale |
| --- | --- |
| Standard hydrogen electrode | 0 V, by definition |
| Silver/silver chloride in saturated KCl | +0.197 V |
| Saturated calomel | +0.241 V |

None of these fits inside a 27 µm film, so the build's three-electrode chip uses a bare silver track. That is a **quasi-reference**: it has no defined couple, and its potential drifts with the liquid's composition. The remedy is an internal standard. Dissolve a little ferrocene, measure its wave in the same film, and quote every potential against it, as recommended for non-aqueous work ([Gritzner & Kůta 1984](https://doi.org/10.1351/pac198456040461)) and characterised in ionic liquids ([Rogers et al. 2008](https://doi.org/10.1021/jp710134e)).

[![Left: a three-electrode chip, where the potentiostat controls one interface. Right: a two-terminal chip, where the applied voltage is shared between two interfaces and the film.](../assets/figures/m02-three-electrode-cell.svg)](../assets/figures/m02-three-electrode-cell.svg)

A **potentiostat** uses three electrodes to control one interface. It measures the potential of the **working** electrode relative to the reference and drives the current needed to maintain that potential through a third, **counter** electrode. In this way the reference carries no current and its potential remains fixed.

An interdigitated chip has two terminals. The applied voltage is then shared:

$$ V = \Delta\phi_1 + iR_\mathrm{film} + \Delta\phi_2 $$

Since we cannot determine either interfacial drop $$\Delta\phi$$ individually, we first establish the potentials on a three-electrode chip in stage B3. The middle term, the **ohmic drop**, is small in the build. A film resistance of 9 Ω at 30 µA accounts for only 0.27 mV ([Module 05](05-ionic-liquids-and-materials.md)). It can become appreciable if the film recedes from the electrode.

## Kinetics: what a current costs

Driving a net current takes a departure from equilibrium, the **overpotential** $$\eta = E - E_\mathrm{eq}$$. For a one-electron step the Butler–Volmer equation gives the current density:

$$ j = j_0\left[\exp\!\left(\frac{\alpha_a F\eta}{RT}\right) - \exp\!\left(-\frac{\alpha_c F\eta}{RT}\right)\right] $$

The **exchange current density** $$j_0$$ measures how rapidly the couple exchanges electrons with this surface at equilibrium, when the reaction proceeds at equal rates in both directions. For a simple step the transfer coefficients $$\alpha_a$$ and $$\alpha_c$$ are both near 0.5.

**Worked example.** Take $$j_0 = 1$$ A/m² and $$\alpha_a = \alpha_c = 0.5$$. At $$\eta = 10$$ mV, $$j = 0.392$$ A/m², or 4.9 µA on the build's 12.6 mm² disc. The linear approximation $$j \approx j_0 F\eta/RT$$ gives nearly the same result, 0.389. At 100 mV, however, the equation gives 6.86 A/m² and the linear approximation only 3.89.

Two limits are worth keeping.

- **Small $$\eta$$: a resistor.** The interface behaves as a charge-transfer resistance $$R_\mathrm{ct} = RT/(F j_0 A)$$, here $$25.69\ \mathrm{mV}/12.6\ \mathrm{µA} = 2.0$$ kΩ. It is the parallel resistor of the dummy cell in [stage B1](../build/b1-potentiostat-check.md).
- **Large $$\eta$$: one exponential.** The current grows tenfold for every $$59.16/\alpha = 118$$ mV, the Tafel slope.

## From wave to plateau

As we make the potential more negative, eventually every oxygen molecule that reaches the gold reacts. The surface concentration falls to zero and the current ceases to increase. The **plateau** we observe is determined entirely by transport ([Module 03](03-transport-and-partitioning.md)).

$$ i_\mathrm{ss} = \frac{nFADKc_g}{L} $$

[![Left: Butler–Volmer current against overpotential with its two limits. Right: reduction waves for fast and slow electron transfer rising to the same plateau.](../assets/figures/m02-kinetics-to-plateau.svg)](../assets/figures/m02-kinetics-to-plateau.svg)

On the way there the current traces a wave. For a fast couple whose product does not build up, the wave of a reduction is

$$ \frac{i}{i_\mathrm{ss}} = \frac{1}{1 + \exp\!\big[F(E - E_{1/2})/RT\big]} $$

where the **half-wave potential** $$E_{1/2}$$ is where the current is half the plateau. Slow electron transfer moves the wave to more negative potentials and stretches it, but leaves the plateau where it was. In the figure, a standard rate constant $$k^0$$ of one hundredth of the film's mass-transfer coefficient $$D/L$$ shifts the half-wave by 237 mV.

Three consequences follow for stage B3.

1. **The operating potential is measured, not looked up.** $$E_{1/2}$$ depends on the kinetics on your gold, on the water in your film, and on your reference.
2. **Sit on the plateau.** There the current reports concentration and nothing else. At 150 mV beyond $$E_{1/2}$$ a fast wave has reached 99.7 % of its plateau and a slow one about 95 %. A 10 mV drift of the reference changes the current by 9.7 % of the plateau at the half-wave, and by 0.1 % at 150 mV beyond it.
3. **Do not go further than you must.** Every liquid has a window of potentials in which it is itself inert. Water narrows that window ([O'Mahony et al. 2008](https://doi.org/10.1021/je800678e)), and beyond its edge the liquid or the water in it supplies the current.


> **Variants**
>
> - **Potentiometric readout.** Read the potential at zero current: a wide range, at 4 % per millivolt.
> - **Internal reference.** Ferrocene in the film turns a drifting silver track into a reportable scale ([Rogers et al. 2008](https://doi.org/10.1021/jp710134e)).
> - **Beyond Butler–Volmer.** For oxygen reduction in ionic liquids, Butler–Volmer has been compared with Marcus–Hush kinetics ([Tanner et al. 2014](https://doi.org/10.1016/j.jelechem.2014.05.022)).
{: .variants-box}

> **How to read a claim**
>
> When a paper quotes a potential, look for the reference electrode and how its stability was checked; whether the blank was dry and free of oxygen; whether the feature was a peak or a plateau; and how the number of electrons was established. A potential "against a silver wire" cannot be transferred to another laboratory.
{: .claim-box}

## Check yourself

1. The oxygen half-wave sits at −0.95 V against the silver track on Monday and at −1.02 V on Tuesday. A ferrocene wave in the same film moved by the same 70 mV. What changed, and what do you do?

   <details markdown="1"><summary>Answer</summary>

   The reference moved, not the chemistry: against ferrocene the half-wave is unchanged. Set the operating potential relative to the wave found that day, or relative to ferrocene.
   </details>

2. For a fast one-electron wave, what fraction of the plateau is reached 60 mV beyond the half-wave, and what does a 10 mV reference drift do there?

   <details markdown="1"><summary>Answer</summary>

   $$1/(1 + e^{-60/25.69}) = 0.91$$. The slope is $$(F/RT)\,f(1-f) = 38.9 \times 0.912 \times 0.088 = 3.1$$ per volt, so 10 mV changes the current by 3 % of the plateau. At 150 mV it would be 0.1 %.
   </details>

3. Stage B2 measures impedance with a 10 mV amplitude. How wrong is the linear rule at 10 mV, and at what overpotential is it wrong by 10 %?

   <details markdown="1"><summary>Answer</summary>

   With $$\alpha = 0.5$$ the exact current over the linear one is $$\sinh(u)/u$$ with $$u = F\eta/2RT$$. At 10 mV, $$u = 0.195$$ and the error is 0.6 %. The ratio reaches 1.10 at $$u = 0.77$$, which is 39 mV.
   </details>

> **Key papers**
>
> - Gritzner & Kůta (1984), [Recommendations on reporting electrode potentials in nonaqueous solvents](https://doi.org/10.1351/pac198456040461), *Pure Appl. Chem.* 56, 461–466.
> - O'Mahony, Silvester, Aldous, Hardacre & Compton (2008), [Effect of water on the electrochemical window and potential limits of room-temperature ionic liquids](https://doi.org/10.1021/je800678e), *J. Chem. Eng. Data* 53, 2884–2891.
> - Rogers, Silvester, Poole, Aldous, Hardacre & Compton (2008), [Voltammetric characterization of the ferrocene\|ferrocenium and cobaltocenium\|cobaltocene redox couples in RTILs](https://doi.org/10.1021/jp710134e), *J. Phys. Chem. C* 112, 2729–2735.
> - Tanner, Xiong, Barnes & Compton (2014), [One electron oxygen reduction in room temperature ionic liquids: a comparative study of Butler–Volmer and symmetric Marcus–Hush theories using microdisc electrodes](https://doi.org/10.1016/j.jelechem.2014.05.022), *J. Electroanal. Chem.* 727, 59–68.
> - Elgrishi, Rountree, McCarthy, Rountree, Eisenhart & Dempsey (2018), [A practical beginner's guide to cyclic voltammetry](https://doi.org/10.1021/acs.jchemed.7b00361), *J. Chem. Educ.* 95, 197–206.
{: .key-papers}
