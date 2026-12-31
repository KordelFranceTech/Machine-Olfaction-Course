---
layout: course
title: "Ionic liquids for the sensing film"
section: modules
kicker: "Module 05 · Part 2: the sensing element"
meta: "Graduate · about 4 hours · needs Modules 03 and 04"
math: true
description: "Learn to choose an ionic liquid for a vapour-sensing film from property data, size the film, predict its response time, and say what water will do to it."
---

**After this module you can** choose an ionic liquid for a vapour-sensing film from property data, size the film, predict its response time, and say what water will do to it.

> **Path A · Scentience ODK (recommended)**
>
> Treat material selection as foundational science for the reference build. With the ODK, compare recorded channels across repeat sessions and temperature or humidity changes at [O2](../odk-track.md#o2) and [O4](../odk-track.md#o4). The comparison tests how your complete instrument behaves; it does not identify the kit’s sensing materials or provide a Scentience functionalisation recipe.
{: .odk-box}

> **Path B · Independent reference build**
>
> First film: 1 µL of [EMIM][NTf₂] in a 37 mm² well, 27 µm thick. Second film for the array: [EMIM][BF₄], stored dry and never heated. [Stage B2](../build/b2-electrode-and-film.md) deposits the film, checks its resistance against $$K_\mathrm{cell}/\kappa$$ and measures response time against thickness.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Three jobs for one liquid

An ionic liquid is a salt that melts below 100 °C. For our purposes a *room-temperature* ionic liquid must remain liquid at the temperature at which we operate the sensor. The film serves three functions simultaneously.

1. **Electrolyte.** It carries ionic current between the gold fingers. Its conductivity $$\kappa$$ sets the ohmic drop.
2. **Collector.** Vapour dissolves in it. The partition coefficient $$K = c_\mathrm{film}/c_\mathrm{gas}$$ sets how much target reaches the electrode.
3. **A film that stays.** Its vapour pressure is negligible, so a layer tens of micrometres thick does not dry out as water or an organic solvent would. That is why [ionic-liquid gas sensors can work without a membrane](https://doi.org/10.1021/ac040042w).

These properties are distinct. A liquid may conduct ions readily and yet dissolve very little of the target vapour. A fourth property, the arrangement of ions at the charged gold surface, is the subject of [Module 04](04-electrode-interfaces.md).

To compare liquids we must hold the measurement question fixed. [Banga, Paul, Muthukumar & Prasad (2020)](https://doi.org/10.3390/s20041124) compared electrochemical behaviour across ionic liquids using nitro compounds. The ordering of responses in this study establishes neither a universally superior film nor an ODK specification.

## Four candidates and one impostor

Imidazolium salts are the usual starting point: fluid, conductive and well characterised ([Rehman & Zeng 2012](https://doi.org/10.1021/ar200330v); [Silvester 2019](https://doi.org/10.1016/j.coelec.2019.03.001)).

[![Conductivity against viscosity at 25 °C for four imidazolium ionic liquids, with a note that BMIM chloride is a solid at that temperature.](../assets/figures/il-property-map.svg)](../assets/figures/il-property-map.svg)

| Liquid | Viscosity (mPa·s) | Conductivity (mS/cm) | With water | Use in the build |
| --- | --- | --- | --- | --- |
| [EMIM][NTf₂] | 32.5 | 9.1 | Does not mix; holds about 2 % by mass when saturated | First film |
| [EMIM][BF₄] | 37 | 15.5 | Mixes fully; anion hydrolyses | Contrasting second film |
| [EMIM][OTf] | 44 | 9.1 | Mixes fully | Variant |
| [BMIM][BF₄] | 104 | 3.5 | Mixes fully; anion hydrolyses | Shows the cost of viscosity |
| [BMIM]Cl | solid | — | Strongly hygroscopic | Not usable as supplied |

Values are medians at 25 °C across datasets in [NIST ILThermo](https://ilthermo.boulder.nist.gov). Water and halide impurities move them by tens of percent, so treat a supplier's certificate as part of the specification.

Two patterns emerge from this comparison.

- **The cation's chain sets the pace.** Going from ethyl to butyl with the same anion triples the viscosity and cuts conductivity fourfold.
- **The anion sets the water behaviour.** Bis(trifluoromethylsulfonyl)imide repels water; tetrafluoroborate and triflate welcome it.

How can [BMIM]Cl appear on lists of room-temperature ionic liquids when its stable crystal melts near 67–69 °C? At 25 °C it remains liquid only if supercooled or if it has absorbed water, in which case its properties depend on how much. Check the melting point before relying on the designation.

## Water decides more than the name does

Since we sample humid air, we have to consider water a constituent of the film.

- **Uptake.** Every candidate absorbs water from humid air. [EMIM][NTf₂] stops near 2 % by mass ([Jacquemin et al. 2006](https://doi.org/10.1039/b513231b)); the miscible ones have no such ceiling. Water lowers viscosity and raises conductivity, so the baseline moves with humidity.
- **A narrower window.** The potential range in which the liquid itself is inert shrinks as water content rises ([O'Mahony et al. 2008](https://doi.org/10.1021/je800678e)). A potential that is safe in a dried film can sit on a water wave in a humid one. Stage B3 measures this directly.
- **Water at the electrode.** How water sits at the charged surface, not just how much the bulk holds, affects when it reacts ([Chen et al. 2020](https://www.nature.com/articles/s41467-020-19469-3)).
- **Hydrolysis.** Tetrafluoroborate reacts slowly with water, faster when warm, and releases hydrogen fluoride ([Freire et al. 2010](https://doi.org/10.1021/jp903292n)). A wet [BF₄]⁻ film drifts, and it must never be heated to dry it.

> **Safety**
>
> Imidazolium ionic liquids irritate skin and eyes and are harmful to aquatic life. Wear gloves and eye protection, work over a tray, and collect waste. Treat wet tetrafluoroborate liquids as a possible source of hydrogen fluoride. Read the supplier's safety data sheet first.
{: .safety-box}

## From droplet to film

A volume $$V$$ spread over a well of area $$A$$ gives a film of thickness

$$ L = \frac{V}{A} $$

The reference build uses a 37 mm² well, so 1 µL gives 27 µm and 5 µL gives 135 µm.

A molecule entering at the top needs a time of order

$$ t \approx \frac{L^2}{D} $$

to reach the electrode. For small gases in these liquids $$D$$ is of order 10⁻¹⁰ to 10⁻⁹ m²/s; oxygen in [EMIM][NTf₂] has $$D = 7.3\times10^{-10}$$ m²/s ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)). A 27 µm film therefore responds in roughly 1 to 7 s, and a 135 µm film in 18 s to 3 min.

[![Left: diffusion time against film thickness for three diffusion coefficients. Right: how steady current, capacity and response time scale with deposited volume.](../assets/figures/il-film-tradeoffs.svg)](../assets/figures/il-film-tradeoffs.svg)

In choosing the thickness we have to weigh three quantities against one another.

| Quantity | Scales as | A film five times thicker gives |
| --- | --- | --- |
| Steady diffusion-limited current, $$nFADKc_g/L$$ | $$1/L$$ | one fifth of the current |
| Vapour held at equilibrium, $$K c_g A L$$ | $$L$$ | five times the capacity |
| Response time, $$L^2/D$$ | $$L^2$$ | twenty-five times the wait |

Would a thicker film make our sensor more sensitive? Only if we integrate the amount of vapour absorbed. In steady amperometry a thinner film gives us more current and does so sooner.

**Worked example.** The instrument must respond within 5 s to a vapour with $$D = 3\times10^{-10}$$ m²/s. Then $$L \le \sqrt{D t} = \sqrt{3\times10^{-10}\times5} = 39$$ µm, which on 37 mm² is at most 1.4 µL. The build uses 1 µL.

Diffusion slows roughly in proportion to viscosity. At equal thicknesses we would therefore expect [BMIM][BF₄] to respond about three times more slowly than the [EMIM] liquids. This estimate requires experimental verification.

### Ways to lay the film down

| Method | What sets the thickness | Typical film | Suits |
| --- | --- | --- | --- |
| Drop-casting into a rimmed well | Volume over area | 20–150 µm | The build: no equipment, and the dose is checked by mass |
| Spin-coating | Speed, time and viscosity | About a micrometre | Fast films on a surface the liquid wets |
| Casting from a volatile solvent | Dissolved amount over area, once the solvent has gone | Sub-micrometre upward | Thin, even films; show that no solvent remains |
| Automated dispensing or printing | Drop count | As drop-casting | Arrays and batches, where chip-to-chip repeatability matters |

A non-volatile liquid spun at angular speed $$\omega$$ thins as ([Emslie, Bonner & Peck 1958](https://doi.org/10.1063/1.1723300))

$$ L(t) \approx \sqrt{\frac{3\,\eta}{4\,\rho\,\omega^2\,t}} $$

once it is much thinner than it started. For [EMIM][NTf₂] at 3,000 rpm for 60 s, with $$\eta = 32.5$$ mPa·s and $$\rho = 1520$$ kg/m³, that is 1.6 µm: sixteen times thinner than the 1 µL drop-cast film, so about 270 times faster by $$L^2/D$$. Such a film has no rim and little reserve, so check that it has not broken into droplets before trusting it.

[![Left: spin-coated film thickness against spin time at three speeds, with the drop-cast thickness for comparison. Right: diffusion time against film thickness, marking spin-coated and drop-cast films.](../assets/figures/m05-spin-coating.svg)](../assets/figures/m05-spin-coating.svg)

*Calculated from the two formulas above with the property values in this module. No film was measured.*

## Choosing for the build

| Requirement | Property that decides | Choice |
| --- | --- | --- |
| Stay liquid and stable in humid air | Melting point; hydrolysis; water uptake | [NTf₂]⁻ anion |
| Respond in seconds | Viscosity; thickness | [EMIM]⁺ cation; 1 µL |
| Small ohmic drop | Conductivity | Any of the four (see below) |
| A second, different film for the array | Different solvation of the same vapours | [EMIM][BF₄], accepting drift |

Ohmic drop is rarely the limit. An interdigitated electrode with cell constant 8.16 m⁻¹ under [EMIM][NTf₂] ($$\kappa = 0.91$$ S/m) has a film resistance of $$8.16/0.91 = 9.0$$ Ω. At 30 µA that is 0.27 mV.


> **Variants**
>
> - **Other ions.** Pyrrolidinium and phosphonium cations trade conductivity for a wider stable window.
> - **Gel films.** Mixing the liquid into a polymer such as PVDF-HFP gives a film that survives tilting and vibration ([Lee et al. 2020](https://doi.org/10.1039/C9AN02153A)).
> - **Capacitive readout.** Tracking the capacitance of the liquid–gold interface, instead of a current, reached parts-per-billion sulfur dioxide with little response to seven other gases ([Wang et al. 2016](https://doi.org/10.1021/acs.analchem.5b04677)).
> - **Hot arrays.** Negligible volatility allows [arrays that work at high temperature](https://doi.org/10.1021/ac0608669).
{: .variants-box}

> **How to read a claim**
>
> When a paper reports an ionic-liquid gas sensor, look for five things: the water content and how it was controlled; the film volume and area; the reference electrode; whether oxygen was present; and how the detection limit was computed. A result that omits two of these cannot be reproduced.
{: .claim-box}

## Check yourself

1. You deposit 2 µL on a 37 mm² well. A target has $$D = 5\times10^{-10}$$ m²/s. Estimate the response time.

   <details markdown="1"><summary>Answer</summary>

   $$L = 2/37$$ mm $$= 54$$ µm. $$L^2/D = (54\times10^{-6})^2/(5\times10^{-10}) \approx 5.8$$ s.
   </details>

2. A colleague proposes [BMIM]Cl because "chloride binds polar vapours strongly". Give two objections.

   <details markdown="1"><summary>Answer</summary>

   It is a solid at 25 °C unless supercooled or wet, so the film's state is uncontrolled. It is strongly hygroscopic, so its viscosity, conductivity and window will follow the room's humidity. Strong binding also slows recovery.
   </details>

3. Doubling film thickness doubled the charge collected after a long exposure but halved the steady current. Is that consistent with diffusion control?

   <details markdown="1"><summary>Answer</summary>

   Yes. Capacity scales as $$L$$ and steady current as $$1/L$$. The time to reach either should have risen fourfold; check that too.
   </details>

> **Key papers**
>
> - Banga, Paul, Muthukumar & Prasad (2020), [Characterization of room-temperature ionic liquids to study the electrochemical activity of nitro compounds](https://doi.org/10.3390/s20041124), *Sensors* 20, 1124.
> - Buzzeo, Hardacre & Compton (2004), [Use of room temperature ionic liquids in gas sensor design](https://doi.org/10.1021/ac040042w), *Anal. Chem.* 76, 4583–4588.
> - O'Mahony, Silvester, Aldous, Hardacre & Compton (2008), [Effect of water on the electrochemical window and potential limits of room-temperature ionic liquids](https://doi.org/10.1021/je800678e), *J. Chem. Eng. Data* 53, 2884–2891.
> - Freire, Neves, Marrucho, Coutinho & Fernandes (2010), [Hydrolysis of tetrafluoroborate and hexafluorophosphate counter ions in imidazolium-based ionic liquids](https://doi.org/10.1021/jp903292n), *J. Phys. Chem. A* 114, 3744–3749.
> - Fedorov & Kornyshev (2014), [Ionic liquids at electrified interfaces](https://doi.org/10.1021/cr400374x), *Chem. Rev.* 114, 2978–3036.
> - Silvester (2019), [New innovations in ionic liquid–based miniaturised amperometric gas sensors](https://doi.org/10.1016/j.coelec.2019.03.001), *Curr. Opin. Electrochem.* 15, 7–17.
{: .key-papers}
