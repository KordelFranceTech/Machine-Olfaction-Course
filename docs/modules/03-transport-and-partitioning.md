---
layout: course
title: "Transport and partitioning"
section: modules
kicker: "Module 03 · Part 1: foundations"
meta: "Graduate · about 4 hours · needs Modules 01 and 02"
math: true
description: "Learn to follow a molecule from the gas stream to the electrode, estimate how long each step takes, turn a Henry's law constant into a partition coefficient, and derive the steady current…"
---

**After this module you can** follow a molecule from the gas stream to the electrode, estimate how long each step takes, turn a Henry's law constant into a partition coefficient, and derive the steady current of a thin film.

> **Path A · Scentience ODK (recommended)**
>
> At [O3 · Response and recovery](../odk-track.md#o3), measure the time course of a repeatable, supervised change in the sample, including recovery. Keep the exposure timing separate from the arrival of records. The observed response includes sample delivery and device processing; the film model below is a comparison for the reference build, not a prediction of ODK chemistry or speed. Without a controlled step, report an observed transition time rather than an intrinsic sensor time constant.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B0](../build/b0-model-and-parts.md) turns $$i_\mathrm{ss}$$ and $$L^2/D$$ into code and predicts 27 µA before anything is bought. [Stage B2](../build/b2-electrode-and-film.md) checks that the response time grows as thickness squared. [Stage B3](../build/b3-choose-the-potential.md) measures the oxygen plateau. [Stage B5](../build/b5-sampling-path.md) measures how much of each polar vapour the filter and dryer take.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## The path of one molecule

If we were to follow an oxygen molecule to the gold, the flow would carry it only part of the way. It must diffuse across a layer of still gas, dissolve in the film and diffuse through the liquid.

[![The layers between gas stream and electrode, the time to cross each, and the oxygen concentration through them.](../assets/figures/m03-transport-path.svg)](../assets/figures/m03-transport-path.svg)

**Convection** carries molecules with the gas at its velocity $$u$$. **Diffusion** arises from random molecular motion, yet collectively we observe a net movement from higher to lower concentrations. Fick's first law relates this flux to the concentration gradient through the diffusion coefficient $$D$$.

$$ J = -D\,\frac{\partial c}{\partial x} $$

$$J$$ is the flux in mol/(m²·s). A third mechanism, migration in an electric field, acts on ions only; the vapours here are neutral.

| Step | Mechanism | Time scale | Oxygen in the reference build |
| --- | --- | --- | --- |
| Flow channel | Convection | $$V/Q$$ | 0.1 s, for the 0.16 mL channel at 100 mL/min |
| Still gas above the film | Diffusion in gas | $$\delta^2/D_g$$ | 0.05 s, for 1 mm |
| Film surface | Partition | Taken as instant | $$K = 0.095$$ |
| Film | Diffusion in liquid | $$L^2/D$$ | 1.0 s, for 27 µm |
| Gold | Reaction | Set by the potential ([Module 02](02-thermodynamics-and-redox.md)) | Instant on the plateau |

Diffusion coefficients in air are a few times 10⁻⁵ m²/s ([Massman 1998](https://doi.org/10.1016/S1352-2310%2897%2900391-9)). We used 2 × 10⁻⁵ in the table. For oxygen in the ionic liquid, $$D = 7.3\times10^{-10}$$ m²/s ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)). Although the film is nearly forty times thinner than the gas layer, it takes longer to traverse because the diffusion coefficient has decreased by more than four orders of magnitude.

We may spend even longer waiting for the gas to reach the film. A well-mixed volume $$V$$ flushed at a flow rate $$Q$$ obeys $$V\,dc/dt = Q(c_\mathrm{in} - c)$$. After a step change, the concentration reaches 90 % of its new value in $$2.3\,V/Q$$, or 6.9 s for the 5 mL dryer of stage B5. A one-second film already responds faster than we can supply it with fresh gas ([Module 07](07-sampling-and-fluidics.md)).

## Diffusion and its clock

Conservation of molecules turns Fick's first law into the diffusion equation:

$$ \frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2} $$

Its solutions share one scaling. A disturbance crosses a distance $$L$$ in a time of order

$$ t \sim \frac{L^2}{D} $$

By halving the thickness of the film we accelerate its response fourfold. The numerical factor depends on what happens at either face of the film and consequently on how we read it.

| Readout | Condition at the gold | Time to 90 % after a step in the gas |
| --- | --- | --- |
| Amperometry on the plateau | Every molecule consumed: $$c = 0$$ | $$0.30\,L^2/D$$ |
| Impedance | Nothing consumed: no flux | $$1.03\,L^2/D$$ |

[![Left: concentration profiles in a film after a step. Right: the current reaches 90 percent at 0.30 L squared over D, the concentration at an inert base at 1.03.](../assets/figures/m03-film-response.svg)](../assets/figures/m03-film-response.svg)

*Computed from the series solution of the diffusion equation in `tools/figures/part1.py`.*

The current settles more than three times as quickly because a consuming electrode needs only a linear concentration profile. With impedance we wait for the film to fill. For a 27 µm film we obtain 0.3 s for oxygen by amperometry and 2.5 s by impedance for a vapour with $$D = 3\times10^{-10}$$ m²/s.

Immediately after a potential step, the current tells us very little about the thickness of the film. Until the change in concentration reaches the upper surface, the Cottrell equation for an unbounded liquid applies ([IUPAC](https://goldbook.iupac.org/terms/view/09069/html)).

$$ i(t) = nFAc\,\sqrt{\frac{D}{\pi t}} $$

It decays as $$t^{-1/2}$$ until about $$L^2/\pi D$$, 0.3 s for oxygen in the build's film, and then levels off at the steady value derived below.

[![An input pulse, a delayed transport response and the response after a second sensor filter show distinct delays and recovery tails.](../assets/figures/m03-transport-cascade.svg)](../assets/figures/m03-transport-cascade.svg)

*Synthetic first-order cascade: transport and sensor dynamics contribute separate delays and recovery tails. [Plotted data](../assets/data/learning/m03-transport-cascade.csv).*

## Partitioning: how much gets in

At equilibrium a gas at partial pressure $$p$$ dissolves in a liquid to a concentration given by Henry's law. In one common convention:

$$ c_\mathrm{liquid} = H^{cp}\,p, \qquad K = \frac{c_\mathrm{liquid}}{c_\mathrm{gas}} = H^{cp}RT $$

Here $$K$$ is the dimensionless **partition coefficient**. What one author calls a "Henry constant" may be the reciprocal of what another reports, and others use mole fractions or molality. Retain the defining equation and units with the value ([Sander's conversion tables](https://henrys-law.org/henry/convert.html?Htype=HscpSI&Hval=1)).

**Worked example.** [EMIM][NTf₂] holds 3.9 mol/m³ of oxygen under one atmosphere of oxygen ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834), as tabulated by [Tanner et al. 2014](https://doi.org/10.1016/j.jelechem.2014.05.022)). Then $$H^{cp} = 3.9/101\,325 = 3.85\times10^{-5}$$ mol/(m³·Pa) and

$$ K = 3.85\times10^{-5} \times 8.314 \times 298.15 = 0.095 $$

The film holds a tenth of the concentration in the gas above it. In air, $$c_\mathrm{film} = 0.095 \times 8.58 = 0.82$$ mol/m³.

[![Left: partition coefficients from 0.03 for oxygen in water to 4,700 for ethanol in water. Right: time to fill a film against partition coefficient.](../assets/figures/m03-partition.svg)](../assets/figures/m03-partition.svg)

*Water values from [Sander (2023)](https://doi.org/10.5194/acp-23-10901-2023). The right panel assumes a 27 µm film, 1 mm of still gas, $$D = 3\times10^{-10}$$ and $$D_g = 10^{-5}$$ m²/s.*

Partition coefficients span five orders of magnitude, and that has three consequences for the build.

1. **Water steals polar vapours.** Liquid water holds 4,700 times the gas-phase concentration of ethanol. A film of condensate in a tube, or a damp dryer, removes ethanol and isopropanol from the sample long before it removes oxygen.
2. **$$K$$ in the film must be measured.** No independent source gives it for ethanol, acetone or isopropanol in this film. Treat any value as a design value to confirm.
3. **Strong partitioning is slow.** A film can fill no faster than the gas layer supplies it. The supply time is $$KL\delta/D_g$$, which overtakes $$L^2/D$$ once $$K$$ exceeds $$D_gL/(D\delta)$$, about 900 under the assumptions above. For $$K = 4{,}700$$ it is 13 s, and it then depends on flow. Emptying takes as long: a film that concentrates a vapour also remembers it.

## The steady current of a thin film

Hold the electrode on the plateau, so that $$c = 0$$ at the gold. The top of the film stays at $$Kc_g$$. At steady state the profile between them is a straight line, and Fick's law gives the flux:

$$ J = \frac{DKc_g}{L} $$

For $$n$$ electrons exchanged per molecule over an electrode of area $$A$$, the current is

$$ i_\mathrm{ss} = \frac{nFADKc_g}{L} $$

**Worked example.** For oxygen in air on the build's three-electrode chip: $$n = 1$$, $$A = 12.6$$ mm², $$D = 7.3\times10^{-10}$$ m²/s, $$Kc_g = 0.82$$ mol/m³ and $$L = 27$$ µm.

$$ i_\mathrm{ss} = \frac{96\,485 \times 1.26\times10^{-5} \times 7.3\times10^{-10} \times 0.82}{27\times10^{-6}} \approx 27\ \mathrm{µA} $$

Four properties of the instrument follow from this expression.

- **Linear in $$c_g$$.** The calibration is a straight line through zero: 1.3 µA per percent of oxygen.
- **Inverse in $$L$$.** A thinner film gives more current, and gives it sooner.
- **Proportional to $$DK$$.** Only the product, the film's permeability, can be found from a plateau. Both factors change with temperature and water content.
- **Independent of flow, if the gas keeps up.** For oxygen it does. The film's resistance to transport, $$L/DK = 3.9\times10^{5}$$ s/m, is 8,000 times that of the gas layer, $$\delta/D_g = 50$$ s/m.

[![Three panels: steady current against oxygen in the gas, a straight line reaching 27 µA in air; steady current in air against film thickness, falling as one over thickness; and the transport resistance of the film beside that of the still gas layer, 8,000 times smaller.](../assets/figures/m03-steady-current.svg)](../assets/figures/m03-steady-current.svg)

*Calculated from the equation above with the worked example's values. The current is a straight line in concentration and falls as $$1/L$$. Flow does not enter, because the film resists transport 8,000 times more than the gas layer.*

Measuring the oxygen consumes very little of it. The electrode uses $$i_\mathrm{ss}/nF = 2.8\times10^{-10}$$ mol/s, whereas 100 mL/min of air supplies $$1.4\times10^{-5}$$ mol/s of oxygen.


> **Variants**
>
> - **Microelectrodes.** At a microdisc, diffusion converges from the sides and reaches a steady state without a thin film. The oxygen diffusion coefficient used here was measured at a gold microdisc ([Buzzeo et al. 2003](https://doi.org/10.1021/jp0304834)).
> - **Membrane cells.** Commercial amperometric cells put a gas-permeable membrane over a liquid electrolyte, and the membrane then sets $$D$$, $$K$$ and $$L$$. Ionic liquids allow the membrane to be left out ([Buzzeo et al. 2004](https://doi.org/10.1021/ac040042w)).
> - **Preconcentration.** A sorbent with a large $$K$$ collects a trace vapour for minutes and releases it on heating: sensitivity bought with time.
{: .variants-box}

> **How to read a claim**
>
> A response time means little without the film thickness, the readout, the cell volume and the flow rate. Ask whether the step in the gas was itself verified, whether the time scaled as thickness squared (diffusion in the film) or changed with flow (supply), and whether recovery was reported as well as response.
{: .claim-box}

## Check yourself

1. A film is thinned from 54 µm to 27 µm. What happens to the steady current, to the response time, and to the amount of vapour the film holds at equilibrium?

   <details markdown="1"><summary>Answer</summary>

   The current doubles ($$1/L$$), the response time falls fourfold ($$L^2$$), and the amount held halves ($$L$$).
   </details>

2. A source gives, for acetone in water at 25 °C, $$p/c_\mathrm{liquid} = 3.7$$ Pa·m³/mol. Find $$H^{cp}$$ and $$K$$.

   <details markdown="1"><summary>Answer</summary>

   The source uses the inverse convention. $$H^{cp} = 1/3.7 = 0.27$$ mol/(m³·Pa) and $$K = 0.27 \times 8.314 \times 298.15 = 670$$.
   </details>

3. A 135 µm film of [EMIM][NTf₂] on the 12.6 mm² disc is stepped to the plateau potential in air. For how long does the current decay as $$t^{-1/2}$$, and where does it settle?

   <details markdown="1"><summary>Answer</summary>

   Until about $$L^2/\pi D = (135\times10^{-6})^2/(\pi \times 7.3\times10^{-10}) = 8$$ s. It settles at $$27 \times 27/135 = 5.4$$ µA.
   </details>

> **Key papers**
>
> - Massman (1998), [A review of the molecular diffusivities of H₂O, CO₂, CH₄, CO, O₃, SO₂, NH₃, N₂O, NO, and NO₂ in air, O₂ and N₂ near STP](https://doi.org/10.1016/S1352-2310%2897%2900391-9), *Atmos. Environ.* 32, 1111–1127.
> - Buzzeo, Klymenko, Wadhawan, Hardacre, Seddon & Compton (2003), [Voltammetry of oxygen in the room-temperature ionic liquids … : one-electron reduction to form superoxide](https://doi.org/10.1021/jp0304834), *J. Phys. Chem. A* 107, 8872–8878.
> - Buzzeo, Hardacre & Compton (2004), [Use of room temperature ionic liquids in gas sensor design](https://doi.org/10.1021/ac040042w), *Anal. Chem.* 76, 4583–4588.
> - Tanner, Xiong, Barnes & Compton (2014), [One electron oxygen reduction in room temperature ionic liquids: a comparative study of Butler–Volmer and symmetric Marcus–Hush theories using microdisc electrodes](https://doi.org/10.1016/j.jelechem.2014.05.022), *J. Electroanal. Chem.* 727, 59–68.
> - Sander (2023), [Compilation of Henry's law constants (version 5.0.0) for water as solvent](https://doi.org/10.5194/acp-23-10901-2023), *Atmos. Chem. Phys.* 23, 10901–12440.
{: .key-papers}
