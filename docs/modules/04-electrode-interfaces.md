---
layout: course
title: "Electrode interfaces"
section: modules
kicker: "Module 04 · Part 2: the sensing element"
meta: "Graduate · about 4 hours · needs Modules 02 and 03"
math: true
description: "Learn to separate charging current from reaction current, say how the double layer in an ionic liquid differs from the textbook one, turn that picture into a hypothesis with a test, and…"
---

**After this module you can** separate charging current from reaction current, say how the double layer in an ionic liquid differs from the textbook one, turn that picture into a hypothesis with a test, and predict and measure the cell constant of an interdigitated electrode.

> **Path A · Scentience ODK (recommended)**
>
> Record an ODK baseline at [O2](../odk-track.md#o2), then report each selected channel’s scatter and drift over a stated interval. Those are observable properties of the complete measurement system. Use [stage B2’s datasets](../build/b2-electrode-and-film.md#without-a-bench) to study electrode interfaces separately: this module does not describe or require access to the ODK’s internal electrodes.
{: .odk-box}

> **Path B · Independent reference build**
>
> The sensing element is a purchased gold interdigitated chip, read on two terminals. [Stage B2](../build/b2-electrode-and-film.md) measures its cell constant with potassium chloride and checks the film against $$K_\mathrm{cell}/\kappa$$. [Stage B3](../build/b3-choose-the-potential.md) finds the operating potential on a three-electrode gold chip with a silver quasi-reference, then transfers it with a temporary silver wire.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Two currents at one surface

Current crosses the boundary between gold and liquid in two ways. **Faradaic** current is electrons transferred in a reaction ([Module 02](02-thermodynamics-and-redox.md)). **Charging** current moves ions on the liquid side to balance charge on the metal; nothing reacts. The charge on the metal and the ions that balance it form the **double layer**, a capacitor with differential capacitance

$$ C = \frac{dQ}{dE} $$

where $$Q$$ is the charge on the metal and $$E$$ the potential across the interface. During a sweep at rate $$v = dE/dt$$ the charging current is

$$ i_c = C\,v $$

**Worked example.** In the synthetic nitrogen blank of [stage B3](../build/b3-choose-the-potential.md) the forward and return sweeps lie 0.24 µA apart at 0.1 V/s. The gap is $$2Cv$$, so $$C = 0.24/(2 \times 0.1) = 1.2$$ µF. At 1 V/s each trace would sit 1.2 µA from zero, about the signal from 1 % oxygen, while a diffusion-limited plateau would not move. That difference in scaling tells the two currents apart.

## The double layer, dilute and crowded

In a dilute salt solution, solvated counter-ions sit against the metal in a compact layer, and beyond it an excess of counter-ions fades smoothly over the Debye length. The Gouy–Chapman theory of that diffuse layer gives a capacitance that is smallest at the potential of zero charge and rises on either side.

An ionic liquid has no solvent. Every neighbour of an ion is another ion, and theories built on dilution do not apply ([Kornyshev 2007](https://doi.org/10.1021/jp067857o); [Fedorov & Kornyshev 2014](https://doi.org/10.1021/cr400374x)). Three things replace them.

- **Layers.** Ions stack against the surface in alternating layers of cations and anions, seen by X-ray reflectivity on charged sapphire ([Mezger et al. 2008](https://doi.org/10.1126/science.1164502)) and on graphene ([Uysal et al. 2014](https://doi.org/10.1021/jp4111025)).
- **Overscreening at small voltage.** The first layer carries more counter-charge than the metal holds, and the second over-corrects with the opposite sign ([Bazant, Storey & Kornyshev 2011](https://doi.org/10.1103/PhysRevLett.106.046102)).
- **Crowding at large voltage.** One layer can hold only so much charge, so counter-ions fill a second. In a lattice model with ions of finite size, capacitance then peaks near the potential of zero charge and falls roughly as the inverse square root of the potential, the opposite of the dilute result ([Kornyshev 2007](https://doi.org/10.1021/jp067857o)).

[![A negatively charged gold surface against a dilute electrolyte, an ionic liquid at small voltage and an ionic liquid at large voltage, with the net charge of each layer of ions.](../assets/figures/m04-ion-layering.svg)](../assets/figures/m04-ion-layering.svg)

*Ion layers at a charged electrode. Schematic after Bazant, Storey & Kornyshev (2011).*

No independent source gives the capacitance of your liquid on your chip. Measure it.

## A hypothesis, and a test that could sink it

Layers that depend on potential must rearrange when the potential changes. Hence a hypothesis: **changing the potential restructures the ion layers slowly, so what the electrode sees depends on where its potential has been, not only on where it is.** If so, a sensor's baseline depends on how the electrode was last conditioned.

There is evidence. On platinum in [EMIM][NTf₂], capacitance fitted from impedance spectra depended on the direction of the potential scan, through processes lasting minutes to hours ([Drüschler et al. 2010](https://doi.org/10.1021/jp911513k)). On graphene, X-ray reflectivity showed the layer structure answering a potential step with a slow component longer than 10 s ([Uysal et al. 2014](https://doi.org/10.1021/jp4111025)). Neither is gold under a thin sensing film, so for the build it remains a hypothesis.

**The test.** Use the three-electrode chip of stage B3, a dried film and nitrogen.

1. Step the potential in 100 mV steps across the range of the nitrogen blank and back. At each step convert the impedance at one fixed frequency to a capacitance, $$C = -1/(\omega Z'')$$.
2. Repeat with ten times the dwell at each step.
3. Run each loop three times to find the scatter.

| Outcome | Reading |
| --- | --- |
| Up and down branches agree within the scatter | Nothing slow happens. The hypothesis fails for this interface |
| They differ, but the gap closes at the longer dwell | A short lag. Condition for longer than that |
| They differ, and the gap survives the longer dwell | A slow process exists. The hypothesis survives, for now |

A surviving gap is not proof: slow water uptake or a slow reaction would draw the same loop. Integrate the current over several loops, since a rearrangement returns its charge and a reaction does not, then repeat with a wetted film. Until you have run the test, hold the operating potential for a fixed time before each reading.

## Where a dissolved vapour sits

An ionic liquid is not close-packed. At any instant some of its volume is empty: the *free volume*. Dissolving a molecule means opening a cavity large enough to hold it, then collecting the energy of its interactions with the ions that line the cavity. A common estimate is the fractional free volume

$$ \mathrm{FFV} = \frac{V_m - 1.3\,V_w}{V_m} $$

with $$V_m$$ the molar volume, from the measured density, and $$V_w$$ the van der Waals volume of the ion pair.

| Idea | What it predicts | Evidence |
| --- | --- | --- |
| Room | More free volume, more of a weakly interacting gas dissolves | Solubility and selectivity across imidazolium liquids are organised by free volume ([Shannon et al. 2012](https://doi.org/10.1021/ie202916e)) |
| Lining | Charged and alkyl parts of the ions segregate on the nanometre scale, so what lines a cavity depends on where it opens | Scattering and simulation ([Hayes, Warr & Atkin 2015](https://doi.org/10.1021/cr500411q)) |
| Potential | At a charged electrode the ions are layered, so cavities there differ from the bulk and change with potential | The capacitance change caused by a gas peaks at a potential that differs from gas to gas ([Wang et al. 2016](https://doi.org/10.1021/acs.analchem.5b04677)) |

[![Left: ions in the bulk liquid with gaps between them and one dissolved molecule in a gap. Right: ordered ion layers at a charged gold surface, a molecule captured in a gap between layers, and its path to the gold. Below: the four-step working model.](../assets/figures/m04-free-volume.svg)](../assets/figures/m04-free-volume.svg)

Put together, these give a working model of an ionic-liquid vapour sensor:

1. The applied potential orders the ion layers at the gold.
2. The ordered layers offer cavities whose size and lining favour some molecules over others.
3. A captured molecule reaches the gold by diffusion.
4. There it transfers charge, or only displaces ions. Either changes the current or the capacitance against the baseline.

The model is useful because it can fail. It predicts that selectivity shifts with potential even for a vapour that never reacts, and that the shift tracks molecular size and polarity. Each numbered step is a separate claim, and the next section gives each its own test.

## Four claims that need different tests

A sensor response connects an interface to a decision, but the intermediate steps need their own evidence. Keep four propositions separate when selecting a material or changing its operating potential.

| Proposition | Observable test | Essential comparison | What a positive result does not establish |
| --- | --- | --- | --- |
| The interface rearranges with potential | Repeat the capacitance loop above with several dwell times | Reverse scan direction; control water content and temperature | A particular molecular binding geometry |
| The film takes up one vapour more strongly than another | Measure uptake or independently referenced partitioning for each vapour | Equal, verified gas concentrations and a film-free control | That the preferred vapour undergoes an electrode reaction |
| The target produces charge transfer | Record blanks and target voltammograms, then current transients | An interferent, the uncoated electrode and a potential outside the response region | Unique identification in an unknown mixture |
| The recorded pattern distinguishes the intended cases | Fit on training experiments and score held-out mixtures and days | A simple baseline and a humidity-only model | Transfer to untested compounds, concentrations or environments |

The first row follows the interfacial studies above. The next two connect the transport and redox models of [Modules 03](03-transport-and-partitioning.md) and [06](06-electrochemical-methods.md) to measurements. The last is the validation problem of [Module 15](15-machine-learning-and-domain-shift.md).

For the build, write the strongest proposition your apparatus can actually test. A potentiostat can establish a reproducible electrical response; that response alone does not measure molecular geometry or an uptake coefficient. If an independent chemical reference or structural measurement is unavailable, report the electrical result and keep the mechanism as a hypothesis. This distinction lets an unsuccessful mechanism test remain a useful engineering result.

## Two terminals or three

[Module 02](02-thermodynamics-and-redox.md) set out who controls which potential. The build uses both layouts.

[![Plan views of an interdigitated chip and a three-electrode chip, each above a sketch of the potential along its current path.](../assets/figures/m04-electrode-layouts.svg)](../assets/figures/m04-electrode-layouts.svg)

| | Interdigitated chip, two terminals | Three-electrode chip |
| --- | --- | --- |
| The instrument sets | The voltage between two combs | The working electrode against the reference |
| Left unknown | How that voltage divides between two interfaces and the film | The reference's own potential |
| In the build | The sensing element (B2) | The tool that chooses the potential (B3) |

**The split on two terminals.** With no reaction and equal combs, the interfaces are equal capacitors in series. Each takes half of any change in voltage, and the measured capacitance is half that of one comb. Once oxygen is reduced at one comb, the other must pass the same current by an oxidation of its own, and the split is no longer even. So B3 finds the potential on three electrodes and then transfers it.

**Why a quasi-reference drifts.** A true reference holds its potential because a redox couple of fixed composition sits at its surface. The silver pad on a printed chip has none. Whatever the liquid presents to the silver sets its potential, so it moves when the film's composition moves, with water uptake for example. Expect it to hold through a session and to wander between sessions.

**Ferrocene as a ruler.** Ferrocene dissolved in the film gives a reversible one-electron wave in the same voltammogram as everything else. Quote potentials from the midpoint of that wave and the wander cancels ([Gritzner & Kůta 1984](https://doi.org/10.1351/pac198456040461)). The couple is characterised in eight ionic liquids, [EMIM][NTf₂] among them ([Rogers et al. 2008](https://doi.org/10.1021/jp710134e)), and the published potential limits of wet and dry liquids are quoted against it ([O'Mahony et al. 2008](https://doi.org/10.1021/je800678e)). Ferrocene is electroactive, so use it on the chip that finds potentials, not in the sensing film.

## The cell constant

Between the combs the film is a resistor, $$R_\mathrm{film} = K_\mathrm{cell}/\kappa$$, where $$\kappa$$ is the liquid's conductivity and the **cell constant** $$K_\mathrm{cell}$$, in m⁻¹, depends on geometry alone. For $$N$$ fingers of length $$L$$, width $$w$$ and gap $$s$$ ([Olthuis et al. 1995](https://doi.org/10.1016/0925-4005%2895%2985053-8)):

$$ K_\mathrm{cell} = \frac{1}{(N-1)\,L}\cdot\frac{2\,K(k)}{K\big(\sqrt{1-k^2}\big)}, \qquad k = \cos\!\left(\frac{\pi}{2}\,\frac{w}{s+w}\right) $$

with $$K(k)$$ the complete elliptic integral of the first kind.

[![Plan view and cross-section of an interdigitated electrode with its dimensions, and the cell-constant factor plotted against the ratio of finger width to pitch.](../assets/figures/m04-cell-constant.svg)](../assets/figures/m04-cell-constant.svg)

- **Only the ratio $$w/(s+w)$$ enters.** For equal lines and gaps, $$K_\mathrm{cell} = 2/[(N-1)L]$$.
- **The current stays near the surface.** The comb's field decays into the liquid as $$e^{-\pi z/(w+s)}$$, so one pitch, $$w+s$$, above the gold only 4 % is left. The formula assumes a liquid much deeper than that. A 27 µm film over a 10 µm pitch qualifies. Over a 200 µm pitch it reads more resistive than $$K_\mathrm{cell}/\kappa$$.

**Worked example.** A datasheet lists 50 fingers, each 4.3 mm long, with equal lines and gaps: $$K_\mathrm{cell} = 2/(49 \times 0.0043) = 9.5$$ m⁻¹. Stage B2 measures it instead. Filled with 0.01 mol/L potassium chloride ($$\kappa = 0.1413$$ S/m) the chip reads 57.7 Ω, so $$K_\mathrm{cell} = 57.7 \times 0.1413 = 8.16$$ m⁻¹, 14 % below the formula. Olthuis and colleagues also measured constants 10–20 % below prediction. Trust the measurement: under [EMIM][NTf₂] ($$\kappa = 0.91$$ S/m) it predicts $$8.16/0.91 = 9.0$$ Ω.


> **Variants**
>
> - **A true reference.** A silver/silver-ion electrode made for ionic liquids has a defined couple ([Snook et al. 2006](https://doi.org/10.1016/j.elecom.2006.07.004)).
> - **Cobaltocenium.** A second internal standard, much more soluble than ferrocene in these liquids ([Rogers et al. 2008](https://doi.org/10.1021/jp710134e)).
> - **Other planar electrodes.** Screen-printed, thin-film and microarray chips are all used with ionic liquids ([Silvester 2019](https://doi.org/10.1016/j.coelec.2019.03.001)).
{: .variants-box}

> **How to read a claim**
>
> A drawing of ions at a surface is a model, not an observation. Before accepting a mechanism inferred from an electrical signal, look for: potentials quoted against ferrocene; capacitance from a fitted circuit, and which circuit; both sweep directions; the water content; and an independent structural measurement, such as X-ray reflectivity or [three-dimensional atomic force microscopy](https://doi.org/10.1073/pnas.2421635122).
{: .claim-box}

## Check yourself

1. A nitrogen blank shows the two sweep directions 0.6 µA apart at 0.2 V/s. Find the capacitance, and the charging current at 1 V/s.

   <details markdown="1"><summary>Answer</summary>

   $$C = 0.6/(2 \times 0.2) = 1.5$$ µF. At 1 V/s, $$i_c = Cv = 1.5$$ µA each way, more than the 1.3 µA that 1 % oxygen gives in stage B3.
   </details>

2. The chip of the worked example is refilled with [EMIM][BF₄] ($$\kappa = 1.55$$ S/m). Predict the film resistance. What changes if the film is thinner than the pitch?

   <details markdown="1"><summary>Answer</summary>

   Use the measured constant: $$8.16/1.55 = 5.3$$ Ω. A film thinner than about one pitch cuts off the upper current paths, so the resistance rises above $$K_\mathrm{cell}/\kappa$$.
   </details>

3. Capacitance differs by 8 % between the up and down branches; repeated loops scatter by 1 %. At ten times the dwell the gap is 7 %. What can you conclude, and what can you not?

   <details markdown="1"><summary>Answer</summary>

   A process slower than the long dwell is at work, so the hypothesis survives. You cannot yet call it ion rearrangement: water uptake or a slow reaction would look the same. Check the net charge over several loops, and repeat with a wetted film.
   </details>

> **Key papers**
>
> - Kornyshev (2007), [Double-layer in ionic liquids: paradigm change?](https://doi.org/10.1021/jp067857o), *J. Phys. Chem. B* 111, 5545–5557.
> - Bazant, Storey & Kornyshev (2011), [Double layer in ionic liquids: overscreening versus crowding](https://doi.org/10.1103/PhysRevLett.106.046102), *Phys. Rev. Lett.* 106, 046102; [erratum](https://doi.org/10.1103/PhysRevLett.109.149903) 109, 149903.
> - Fedorov & Kornyshev (2014), [Ionic liquids at electrified interfaces](https://doi.org/10.1021/cr400374x), *Chem. Rev.* 114, 2978–3036.
> - Drüschler, Huber, Passerini & Roling (2010), [Hysteresis effects in the potential-dependent double layer capacitance of room temperature ionic liquids at a polycrystalline platinum interface](https://doi.org/10.1021/jp911513k), *J. Phys. Chem. C* 114, 3614–3617.
> - Olthuis, Streekstra & Bergveld (1995), [Theoretical and experimental determination of cell constants of planar-interdigitated electrolyte conductivity sensors](https://doi.org/10.1016/0925-4005%2895%2985053-8), *Sens. Actuators B* 24, 252–256.
> - Rogers, Silvester, Poole, Aldous, Hardacre & Compton (2008), [Voltammetric characterization of the ferrocene\|ferrocenium and cobaltocenium\|cobaltocene redox couples in RTILs](https://doi.org/10.1021/jp710134e), *J. Phys. Chem. C* 112, 2729–2735.
{: .key-papers}
