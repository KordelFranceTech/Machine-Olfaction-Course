---
layout: course
title: "Sample storage and the cartridge"
section: modules
kicker: "Module 09 · Part 3: the instrument"
meta: "Graduate · about 4 hours · needs Modules 05, 07 and 08"
math: true
description: "Learn to set a holding time for a stored gas sample, budget the contact resistance and leakage of a removable sensor cartridge, and say when a liquid film will stay where you put it."
---

**After this module you can** set a holding time for a stored gas sample, budget the contact resistance and leakage of a removable sensor cartridge, and say when a liquid film will stay where you put it.

> **Path A · Scentience ODK (recommended)**
>
> Preserve the original export, session notes and configuration at [O1](../odk-track.md#o1). Compare a stationary baseline with a separate handling session at [O2](../odk-track.md#o2), recording changes in position and airflow. If you later study a stored sample, a falling ODK signal alone cannot distinguish storage loss from drift, temperature, humidity or sensor recovery. Use an independent reference and controls before assigning a loss rate.
{: .odk-box}

> **Path B · Independent reference build**
>
> The cartridge is a printed or machined carrier holding a purchased chip, with a rim at least 0.3 mm high around the 37 mm² well and gold pads on spring-loaded pins. [Stage B4](../build/b4-cartridge-and-contacts.md) inserts it twenty times: contact resistance must stay within 0.5 Ω of its first value, insulation between adjacent pins above 1 GΩ, and the gasket must not leak.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## A stored sample keeps changing

If I prepare a test atmosphere in a bag and seal it, how long can I wait before measuring it? The chemistry of the sample continues to evolve inside the sealed bag.

| Process | What happens | How it shows | Test |
| --- | --- | --- | --- |
| Leak | Gas flows through a gap | Pressure falls; room air gets in | Pressure hold |
| Permeation | Molecules dissolve in the wall and diffuse through it, at a rate set by permeability × area × partial-pressure difference ÷ thickness | Loss with no change in pressure; water moves too | Recovery against time |
| Sorption | Molecules stick to the wall or dissolve in it, and return later | Loss at first, then carry-over into the next fill | A clean fill straight after a sample |
| Reaction and background | The sample reacts, or the wall releases vapours of its own | Loss, or a signal from clean gas | A blank stored as long as the sample |

Even a bag that holds pressure can lose vapour through the last three processes. As a first approximation, we can combine the losses into a rate $$k$$ and represent the wall's own emission by a source $$b$$.

$$ \frac{dc}{dt} = -k\,c + b, \qquad c(t) = c_0\,e^{-kt} + \frac{b}{k}\left(1 - e^{-kt}\right) $$

**Worked example.** If we lose a vapour at $$k = 0.015$$ per hour and need to retain 95 % of it, we have $$t \le -\ln(0.95)/k = 3.4$$ h. Leaving it overnight for 8 h retains 89 %. Now suppose the bag releases 0.5 units per hour into a sample initially at 20 units. After 8 h we read 21.5 and the reading is still rising toward $$b/k = 33$$, even as we continue to lose the original sample.

[![Left: vapour remaining in a stored sample against time, crossing the 95 percent limit at 3.4 hours. Right: the original sample falling, container background rising, and their sum rising slowly.](../assets/figures/m09-storage-loss.svg)](../assets/figures/m09-storage-loss.svg)

In general the two effects can cancel, leaving a steady reading. To distinguish $$b$$ from $$k$$ we need a blank bag stored alongside the sample.

Measured rates depend on the compound and the bag. [Beauchamp et al. (2008)](https://doi.org/10.1088/1752-7155/2/4/046001) found compound-dependent losses, and changes in humidity, in Tedlar bags. [Mochalski et al. (2013)](https://doi.org/10.1039/C2AN36193K) compared three bag materials for 41 breath compounds and found that stability depended on the material and on how the bag was filled. There is no universal holding time. In the build, make a test atmosphere and use it in the same session.

## From capture to replay

A detachable sampler lets you collect in one place and measure in another. Use a purchased gas-sampling bag with documented gas compatibility, closures and pressure limits. A compliant bag supplies volume without requiring a pressure vessel. Its material, fill fraction and humidity still affect the result; those effects were measured in the bag comparisons above.

[![Three stages for a stored sample: fill through the inlet, seal both ports and log storage, then draw the sample through the cell with a downstream pump. A matched blank and fresh reference distinguish background, storage change and drift.](../assets/figures/build-sample-fill-seal-replay.svg)](../assets/figures/build-sample-fill-seal-replay.svg)

We now have to distinguish **fill time**, **time in storage**, and **time of delivery to the sensor**. Record all three alongside the sample identifier, bag material, fill volume, temperature, humidity, and every withdrawal. The cartridge has its own identity, so record its identifier separately.

For a two-port sampler, label the inlet and outlet and record the direction of each check valve. During filling the outlet is closed. During storage both ports are sealed. During analysis the inlet stays closed and the downstream pump draws through the outlet, cell and flow meter. Verify the valves and closures with the manufacturer's low-pressure test method before introducing a sample. A check valve's nominal direction does not guarantee a leak-tight storage seal.

Keep a blank bag with the same history. Measure a fresh reference immediately before and after the stored sample, at matched flow and environmental conditions. A declining sample response with an unchanged reference suggests a sample-path effect; a changing reference requires the instrument to be investigated too. Neither comparison identifies the lost compound without a suitable analytical measurement.

[Stage B5](../build/b5-sampling-path.md#stored-sample-check) turns this into a fill, seal, reconnect and replay acceptance test with prepared test gas. In this course, simulated breath comes from the gas-handling setup; no person supplies a sample. Use separate, equally filled bags for different holding times when withdrawing from one bag would materially change its fill fraction.

## Anatomy of a sampler

Although we purchase the sampler, we need to understand each feature to specify and test it.

[![Side view of a two-port sampling bag: two welded polymer sheets, an inlet and an outlet each with a one-way valve and a cap, a flow-direction arrow and a coded label. Below, the bag delivered by a downstream pump and by a press plate.](../assets/figures/m09-sampler-anatomy.svg)](../assets/figures/m09-sampler-anatomy.svg)

| Feature | Why it is there | What to check |
| --- | --- | --- |
| Compliant body: two polymer sheets welded at the edge | It collapses as gas leaves, so pressure stays near ambient and nothing flows in behind the sample | Material on the datasheet; background from a stored blank |
| Inlet with a one-way valve | Fills without flowing back | Opening pressure against the filling method |
| Outlet with a one-way valve | Delivers only when connected to the instrument | Reverse leak at storage pressure |
| Cap or stopper on each port | A check valve is not a storage seal | Recovery over the declared holding time |
| Connector matched to the instrument inlet | One way to connect, with no adaptor volume | Leak-down when connected |
| Flow-direction mark | Stops a sample being pushed in through the outlet | Present and legible |
| Label with a machine-readable code | Sample identity and fill time reach the record without retyping | The code scans into the log before measurement |

A *single-port* bag fills and empties through one valve. It has fewer leak paths, but it cannot be flushed through, so residue from the last sample is harder to clear.

**Two ways to deliver.** A pump downstream draws the sample at a metered flow while the bag collapses. Or a plate presses the bag: a force $$F$$ on a contact area $$A$$ raises the pressure by $$F/A$$, and the flow is that pressure over the path's resistance. The [Module 07](07-sampling-and-fluidics.md) path needs about 200 Pa for 100 mL/min. A 5 N press on 50 cm² gives 1 kPa, so 500 mL/min: five times the calibrated flow, and falling as the bag flattens and the contact area grows. A pressed sample therefore needs a restrictor that dominates the path's resistance, and a logged flow. The build draws with the pump.

[![Left: flow through the path against the force on a press plate for three contact areas, with 5 newtons on 50 square centimetres giving 500 millilitres per minute against a pumped draw of 100. Right: at a constant force the pressed flow falls as the contact area grows, with or without a restrictor, while the pumped draw stays level.](../assets/figures/m09-pumped-or-pressed.svg)](../assets/figures/m09-pumped-or-pressed.svg)

*Calculated from the numbers above: the path needs 200 Pa for 100 mL/min. The restrictor here brings the total resistance to five times the path, so the press starts at 100 mL/min. The flow still falls as the bag flattens, which is why it is logged.*

## The cartridge as an interface

The sensing element is a consumable: films age, pick up contamination, and differ across an array. So the chip sits on a removable *cartridge*: a carrier with the electrode chip and its film on top, a rim around the film, and gold pads underneath that land on spring-loaded pins in the base. A gasket seals it under the flow lid.

Every time we replace the cartridge, we re-establish several interfaces with the base. Each can fail independently.

| Interface | What must hold | Tested in |
| --- | --- | --- |
| Electrical | Contact resistance steady; leakage negligible | [B4](../build/b4-cartridge-and-contacts.md) |
| Fluidic | Gasket seals; no dead volume added | B4 |
| Mechanical | Film stays in its well | B4, by repeating the film check from [B2](../build/b2-electrode-and-film.md) |
| Chemical | Nothing carried over; nothing released by carrier, glue or gasket | Blanks in [B5](../build/b5-sampling-path.md) |
| Data | Identity, cell constant and calibration travel with the cartridge | B6, B7 |

## Contacts

A spring-loaded pin is a gold-plated plunger in a barrel, pushed by a spring with a force $$F$$ of about 1 N. Two metal surfaces touch only at small spots, and current has to squeeze through them. For one round spot of radius $$a$$ between pieces of a metal with resistivity $$\rho$$, the *constriction resistance* is ([Holm 1967](https://doi.org/10.1007/978-3-662-06688-1))

$$ R_c = \frac{\rho}{2a}, \qquad \pi a^2 H \approx F $$

The second relation says the spot grows until the metal's hardness $$H$$ carries the load.

**Worked example.** For gold, $$\rho = 2.4\times10^{-8}$$ Ω·m. Take $$H \approx 1$$ GPa for hard gold plating and $$F = 1$$ N. Then $$a = \sqrt{F/\pi H} = 18$$ µm and $$R_c = 0.7$$ mΩ.

Where, then, do the roughly 2 Ω we subtract in [stage B2](../build/b2-electrode-and-film.md) come from? The clean metal contact contributes very little. Most of the resistance comes from leads, traces, the pin's sliding joint, and surface films of oxide, dust, or ionic liquid. Those films vary between insertions. Gold forms no insulating oxide, but once the plating wears through, the underlying metal oxidises and the resistance changes gradually or abruptly.

Since the contact is in series with the film, we measure the sum of their resistances. With a 9.0 Ω film, a change of 0.5 Ω at the contact amounts to 5.6 % of the film resistance, a third of the B2 tolerance. We could easily mistake this for a vapour response in impedance, hence the limit in stage B4.

[![Left: a spring pin pressing on a gold pad, with the contact spot and its constriction resistance. Right: the pins in series with the film and the carrier surface in parallel with it.](../assets/figures/m09-contact-and-leakage.svg)](../assets/figures/m09-contact-and-leakage.svg)

## Leakage

The carrier's surface between two pads is a second path, in parallel with the film. Its current is $$i_\mathrm{leak} = V/R_\mathrm{leak}$$. At the stage B4 limit of 1 GΩ and 1 V that is 1 nA.

We can readily neglect this leakage when measuring the 27 µA that oxygen produces in air ([stage B3](../build/b3-choose-the-potential.md)). For a trace compound, 1 nA could account for the entire signal. Since surfaces carry a thin layer of water, leakage varies with humidity and can itself imitate a sensor response.

**Worked example.** A smear of ionic liquid 1 µm thick and 1 mm wide bridges 2 mm between pads. With $$\kappa = 0.91$$ S/m its resistance is

$$ R = \frac{\ell}{\kappa\,w\,t} = \frac{2\times10^{-3}}{0.91 \times 10^{-3} \times 10^{-6}} = 2.2\ \mathrm{M\Omega} $$

five hundred times below the limit. Like the film it carries transient and alternating current freely, up to 0.45 µA at 1 V.

[![Log-log plot of leakage current at 1 V against insulation resistance, with the oxygen current, a trace-target current, the 1 gigaohm limit and an ionic-liquid smear marked.](../assets/figures/m09-leakage-current.svg)](../assets/figures/m09-leakage-current.svg)

The usual sources are ionic liquid that has crept over the rim, fingerprints, cleaning residue and condensed water. Handle cartridges by the edges with gloves, and test insulation with a blank cartridge before trusting a small current.

## Keeping the film in the well

Whether a liquid holds its shape against gravity is decided by the *Bond number*, the ratio of its weight to the surface-tension force over a length $$\ell$$ ([de Gennes et al. 2004](https://doi.org/10.1007/978-0-387-21656-0)):

$$ \mathrm{Bo} = \frac{\rho\,g\,\ell^2}{\gamma}, \qquad \ell_c = \sqrt{\frac{\gamma}{\rho g}} $$

It equals 1 at the *capillary length* $$\ell_c$$. For [EMIM][NTf₂] at 25 °C, with density 1,520 kg/m³ and surface tension $$\gamma \approx 36$$ mN/m ([NIST ILThermo](https://ilthermo.boulder.nist.gov)), $$\ell_c = 1.55$$ mm.

| Length | $$\ell$$ | Bo | Verdict |
| --- | --- | --- | --- |
| Rim height | 0.3 mm | 0.04 | Surface tension shapes the edge; the liquid does not slump over the rim |
| 1 µL gathered into a drop | 0.62 mm | 0.16 | Holds together at any angle |
| 5 µL gathered into a drop | 1.06 mm | 0.47 | Still holds |
| Film across the well | 3.45 mm | 4.9 | Gravity wins: a tilted film runs to the low side |

The rim retains the liquid at any orientation. Whether the film stays flat is another question. At an inclination of $$\theta$$, a film of thickness $$h$$ and viscosity $$\mu$$ creeps downhill. Balancing viscous drag against the weight of the layer gives us a mean speed of

$$ u = \frac{\rho\,g\,h^2 \sin\theta}{3\,\mu} $$

[![Left: Bond number against length scale, with the rim, the deposit as a drop and the film across the well marked. Right: time for a film to creep across the well against tilt angle for three thicknesses.](../assets/figures/m09-film-tilt.svg)](../assets/figures/m09-film-tilt.svg)

For the 27 µm film ($$\mu = 32.5$$ mPa·s) that is 0.11 mm/s when vertical: across the 6.9 mm well in about a minute. At 10° it takes six minutes. Speed rises as $$h^2$$, so a 135 µm film crosses in 2.5 s.

A film that has run to one side is thin at the top and thick at the bottom. Its current scales as $$1/L$$ and its response time as $$L^2$$ ([Module 05](05-ionic-liquids-and-materials.md)), so its calibration no longer applies. Levelling again is slower still, because only the slope of the liquid's own surface drives it. The rule for the build: keep cartridges level in use and in storage, tolerate tilts of a few seconds, and after anything longer repeat the film check from stage B2. These are estimates for a smooth surface, to confirm by measurement.

## Carry-over between cartridges

| Route | Example | Guard |
| --- | --- | --- |
| Onto the pads | Ionic liquid, skin salts | Gloves; insulation test |
| Into the film | Vapours from glue, gasket or a freshly printed carrier; cleaning solvent | Air the parts; run a new cartridge in clean gas first |
| From the last sample | Vapour dissolved in gasket, lid and tubing, released into the next run | A blank after each exposure |

Report carry-over as the response to the blank divided by the response to the sample before it.

Two cartridges may fit the same socket yet require different calibrations. Each cartridge carries its own identity, including chip and liquid lot, deposition date, cell constant, and calibration. Whenever we change cartridges we must also change the coefficients.


> **Variants**
>
> - **Four-wire contacts.** Two pins on each pad, one to carry current and one to sense voltage, take contact resistance out of the reading.
> - **Guard trace.** A conductor held at the sensing pad's potential, placed between it and its neighbour, leaves no voltage to drive leakage.
> - **Gel film.** Mixing the liquid into a polymer gives a film that survives tilting ([Lee et al. 2020](https://doi.org/10.1039/C9AN02153A)).
{: .variants-box}

> **How to read a claim**
>
> For stored samples, look for the container material, fill volume, storage time and temperature, recovery for each compound, and a blank stored alongside. For a replaceable sensor, look for contact resistance and leakage after repeated insertions, the spread between cartridges, and whether each cartridge had its own calibration.
{: .claim-box}

## Check yourself

1. A stored sample keeps 90 % of a vapour after 5 h. Estimate $$k$$ and the longest storage that keeps 98 %.

   <details markdown="1"><summary>Answer</summary>

   $$k = -\ln(0.90)/5 = 0.021$$ per hour. $$t = -\ln(0.98)/k = 0.96$$ h, if the loss stays first-order and nothing is released.
   </details>

2. At 1 Hz the film's interface in stage B2 is a constant-phase element with admittance $$Q\omega^{\alpha}$$ at a phase of +81°, where $$Q = 4.5\times10^{-7}\ \mathrm{S\,s^{0.9}}$$ and $$\alpha = 0.9$$. A resistive leak of 2.2 MΩ appears across the pads. What phase does the instrument now read?

   <details markdown="1"><summary>Answer</summary>

   Admittances in parallel add. The interface contributes $$4.5\times10^{-7} \times (2\pi)^{0.9} = 2.35$$ µS at 81°, which is $$0.37 + 2.32j$$ µS. The leak adds 0.45 µS, giving $$0.82 + 2.32j$$ µS, at 70.5°. The impedance phase is −70.5°, which fails the −75° check in B2. A leak can look like a wet film.
   </details>

3. A 54 µm film is held at 30° for 20 s. How far does the liquid move, and does it matter?

   <details markdown="1"><summary>Answer</summary>

   $$u = 1520 \times 9.81 \times (54\times10^{-6})^2 \times 0.5 / (3 \times 0.0325) = 0.22$$ mm/s, so 4.5 mm in 20 s: two-thirds of the well. The film is no longer uniform. A 27 µm film would have moved 1.1 mm.
   </details>

> **Key papers**
>
> - Beauchamp, Herbig, Gutmann & Hansel (2008), [On the use of Tedlar bags for breath-gas sampling and analysis](https://doi.org/10.1088/1752-7155/2/4/046001), *J. Breath Res.* 2, 046001.
> - Mochalski, King, Unterkofler & Amann (2013), [Stability of selected volatile breath constituents in Tedlar, Kynar and Flexfilm sampling bags](https://doi.org/10.1039/C2AN36193K), *Analyst* 138, 1405.
> - Holm (1967), [Electric Contacts](https://doi.org/10.1007/978-3-662-06688-1), Springer.
> - de Gennes, Brochard-Wyart & Quéré (2004), [Capillarity and Wetting Phenomena](https://doi.org/10.1007/978-0-387-21656-0), Springer.
> - Lee, Hussain, López-Salas, MacFarlane & Silvester (2020), [Thin films of poly(vinylidene fluoride-co-hexafluoropropylene)-ionic liquid mixtures as amperometric gas sensing materials for oxygen and ammonia](https://doi.org/10.1039/C9AN02153A), *Analyst* 145, 1915–1924.
{: .key-papers}
