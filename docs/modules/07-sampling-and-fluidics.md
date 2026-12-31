---
layout: course
title: "Sampling and fluidics"
section: modules
kicker: "Module 07 · Part 3: the instrument"
meta: "Graduate · about 4 hours · needs Modules 03 and 06"
math: true
description: "Learn to size a gas path for flow, delay and pressure drop, predict how a mixing volume blunts a step or a pulse, trace a slow tail to the part of the path that causes it, and lay out a…"
---

**After this module you can** size a gas path for flow, delay and pressure drop, predict how a mixing volume blunts a step or a pulse, trace a slow tail to the part of the path that causes it, and lay out a side-stream breath inlet.

> **Path A · Scentience ODK (recommended)**
>
> At [O3](../odk-track.md#o3), describe where air reaches the ODK and record any enclosure or external sampling path. A supervised comparison can change one path component at a time while holding the source and flow conditions fixed. Use the volume-over-flow calculations below as predictions to test. A changed time course can include delivery, mixing and device response; do not assign the whole change to the sensor.
{: .odk-box}

> **Path B · Independent reference build**
>
> Flow is 100 mL/min through 0.2 m of 2 mm PTFE tube, a 1 µm particle filter, a dryer with a bypass, and one straight channel over the film; flow meter and pump come last. The path adds 0.8 s on bypass and 3.8 s through the dryer, against about 2.5 s for the film. [Stage B4](../build/b4-cartridge-and-contacts.md) builds and leak-tests the cell. [Stage B5](../build/b5-sampling-path.md) measures delay and recovery, element by element.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What reaches the film

If I calibrate my film perfectly, how accurately can I tell you what is in the air at the inlet? The film responds only to the molecules that reach it. The tube, filter, dryer, and cell each delay and disperse the sample and may retain some of it. I can therefore measure the gas at the film quite precisely and still misrepresent the gas at the inlet.

[![Block diagram of the gas path: sample, inlet tube, particle filter, dryer or bypass, flow cell, flow meter and pump, with the volume, transit time and pressure drop of each element.](../assets/figures/m07-gas-path.svg)](../assets/figures/m07-gas-path.svg)

Ask three things of every element:

| Question | Quantity | Sets |
| --- | --- | --- |
| How long does gas spend in it? | Transit time $$t = V/Q$$, volume over flow | The delay |
| Does it mix? | Time constant $$\tau = V/Q$$ of a stirred volume | The smearing |
| What do its walls hold? | Wall capacity and area | Loss and memory |

The reference build draws $$Q = 100$$ mL/min, which is $$1.67\times10^{-6}$$ m³/s. Every number below is a design value to confirm by measurement in [stage B5](../build/b5-sampling-path.md).

## Flow in a tube

For a tube of bore $$d$$ and cross-section $$A = \pi d^2/4$$, the mean speed and the Reynolds number are

$$ u = \frac{Q}{A}, \qquad \mathrm{Re} = \frac{\rho\,u\,d}{\mu} $$

with $$\rho$$ the gas density and $$\mu$$ its viscosity. The *Reynolds number* compares inertia with viscous drag. In a straight tube the flow is [laminar below about 2,000](https://openstax.org/books/university-physics-volume-1/pages/14-7-viscosity-and-turbulence): smooth layers, fastest at the centre, at rest at the wall. Laminar flow through a tube of length $$L$$ costs a pressure drop

$$ \Delta p = \frac{128\,\mu\,L\,Q}{\pi\,d^4} $$

**Worked example: the inlet tube.** PTFE, $$d = 2$$ mm, $$L = 0.20$$ m, air with $$\rho = 1.18$$ kg/m³ and $$\mu = 1.85\times10^{-5}$$ Pa·s.

| Quantity | Value |
| --- | --- |
| Mean speed | $$1.67\times10^{-6} / 3.14\times10^{-6} = 0.53$$ m/s |
| Reynolds number | $$1.18 \times 0.53 \times 0.002 / 1.85\times10^{-5} = 68$$ |
| Volume | 0.63 mL |
| Transit time | 0.38 s |
| Pressure drop | 16 Pa |

Even in laminar flow, gas at the centre of the tube travels at twice the mean speed. Molecules move between layers by diffusion alone, which takes about $$r^2/D = (1\ \mathrm{mm})^2/10^{-5}\ \mathrm{m^2/s} = 0.1$$ s across the radius.

Suppose we halve the bore to shorten the transit time. At fixed flow and length, what else changes?

| Quantity | Scales as | Half the bore gives |
| --- | --- | --- |
| Speed | $$d^{-2}$$ | four times faster |
| Reynolds number | $$d^{-1}$$ | twice |
| Volume and transit time | $$d^{2}$$ | one quarter |
| Pressure drop | $$d^{-4}$$ | sixteen times |
| Wall area per volume of gas, $$4/d$$ | $$d^{-1}$$ | twice |

**The filter sets the pressure.** A membrane filter is rated on its datasheet as a flow per unit area at a stated pressure, and its resistance is close to linear in flow. Suppose a 1 µm membrane is rated at 10 L/min per cm² at 70 kPa and is used as a 25 mm disc with 3.9 cm² open. At 100 mL/min it needs $$70\ \mathrm{kPa} \times 0.1/(10 \times 3.9) \approx 180$$ Pa: ten times the tube. As the filter loads with dust the drop rises, a small diaphragm pump delivers less, and every transit time stretches. So the build measures flow instead of trusting the pump's rating.

The pump and flow meter go last, after the cell, so the sample never touches the pump's diaphragm. The path then runs slightly below room pressure, and any leak draws room air in. [Stage B4](../build/b4-cartridge-and-contacts.md) tests for that.

## A mixing volume smears

For a well-mixed chamber of volume $$V$$, conservation of mass gives us

$$ V\,\frac{dc}{dt} = Q\,(c_\mathrm{in} - c), \qquad \tau = \frac{V}{Q} $$

After a step at the inlet, $$c = c_\mathrm{in}\,(1 - e^{-t/\tau})$$, reaching 90 % at $$t_{90} = 2.3\,\tau$$. At the other extreme, plug flow through a tube would reproduce the step with only a delay. Actual components fall between these extremes.

[![Two panels: a step and a one-second pulse passing through a 5 mL dryer and a 0.5 mL filter housing at 100 mL/min.](../assets/figures/m07-mixing-volume.svg)](../assets/figures/m07-mixing-volume.svg)

| Element | Volume | $$\tau$$ | $$t_{90}$$ | A 1 s pulse leaves at |
| --- | --- | --- | --- | --- |
| Filter housing | 0.5 mL | 0.3 s | 0.7 s | 96 % of its height |
| Dryer bed | 5 mL | 3.0 s | 6.9 s | 28 % |

Our film has a $$t_{90}$$ of about 2.5 s at 27 µm ([Module 05](05-ionic-liquids-and-materials.md)). On bypass the sample traverses the path in 0.8 s and the film limits our response. With the dryer in place the path takes 3.8 s and becomes the limiting factor. While successive delays add, the 90 % times do not. We have to simulate or measure the overall response.

In Part 5 we will see how much information a robot can extract from brief whiffs in a plume ([Schmuker et al. 2016](https://doi.org/10.1016/j.snb.2016.05.098)). Once a 3 s mixing volume has averaged them away, sampling the film more frequently cannot recover them.

## Walls keep and return

Vapour dissolves in or sticks to a wall, then comes off after the sample has passed. Suppose a wall holds an amount $$K_w c$$ per unit area when the gas beside it has concentration $$c$$. A tube's wall then stores $$\pi d L K_w c$$, the flow delivers $$Qc$$ per second, and a front is delayed by

$$ t_\mathrm{delay} = \frac{\pi\,d\,L\,K_w}{Q} $$

[Pagonis et al. (2017)](https://doi.org/10.5194/amt-10-4687-2017) measured delays in PTFE tubing proportional to length and bore, inversely proportional to flow, and longer for less volatile compounds. In effect, we have built a short chromatography column into our sampling line. Its behaviour depends on the material we chose for the tube ([Deming et al. 2019](https://doi.org/10.5194/amt-12-3453-2019)).

| Wall | Mechanism | Delay depends on |
| --- | --- | --- |
| PTFE, PFA and other polymers | Vapour dissolves in the wall | The compound only; PFA did best |
| Glass, steel, aluminium | Vapour sticks to a limited number of sites | Concentration, humidity, the mixture and what came before |

The compounds delayed in the PTFE study had saturation concentrations between $$3\times10^{4}$$ and $$10^{7}$$ µg/m³. Ethanol, from its [vapour pressure](https://webbook.nist.gov/cgi/cbook.cgi?ID=C64175&Mask=4) of 7.9 kPa at 25 °C, is at $$1.5\times10^{8}$$ µg/m³, so expect clean, dry PTFE to delay the build's vapours little. That is an expectation. A wet wall is a different sorbent ([Module 08](08-humidity-filtration-and-conditioning.md)), and stage B5 measures the result.

When a trace looks slow, find which element is responsible before blaming the film:

| Symptom | Likely cause | Test |
| --- | --- | --- |
| Slow rise, the same for every vapour | A mixing volume | Bypass it; compare with $$V/Q$$ |
| Long tail on polar vapours only | Sorption on a wall or in the dryer | Shorten the tube; change the material |
| Tail unchanged when the cell is made smaller | Dead volume or sorption upstream | Change one element at a time |
| Response changes with flow | Delivery limits the signal, or the filter is loading | Log the flow |

> **Case study · Trace detection**
>
> Screening looks for parts per trillion in seconds, and most of the target never reaches the detector. The wall and mixing losses above decide the result before any sensor does. [Read the case](../applications.md#trace-detection): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

## Why the cell is straight-through

The flow lid has one channel, 8 mm wide, 1 mm high and 20 mm long, that runs across the 6.9 mm well. Gas enters at one end and leaves at the other.

| Quantity | Value |
| --- | --- |
| Volume | 0.16 mL |
| Mean speed | 0.21 m/s |
| Reynolds number, on the hydraulic diameter of 1.8 mm | 24 |
| Transit time | 0.10 s |
| Pressure drop, $$\approx 12\mu L Q/(w h^3)$$ | 1 Pa |
| Diffusion across the 1 mm of gas, $$h^2/D$$ | 0.1 s |

The gas above the film is renewed, and vapour diffuses across it, about twenty-five times faster than the film responds. We can therefore neglect the cell's contribution to response time.

[![Side views of a straight flow channel over the film, every part swept, and of a channel with a blind pocket that exchanges only by diffusion.](../assets/figures/m07-flow-cell.svg)](../assets/figures/m07-flow-cell.svg)

With the inlet and outlet at opposite ends of a single channel, the flow sweeps the entire volume. Suppose, however, that we leave a small pocket alongside the channel. Gas in the pocket can exchange with the stream only by diffusion, in a time $$\ell^2/D$$. For a pocket 10 mm deep this takes about 10 s, a hundred transit times. What we might interpret as sensor memory in the tail of a signal could be gas escaping from a tee, an unused port, an oversized fitting, or a recessed sensor mount.

## A breath inlet is a sampling system

Exhaled breath arrives warm, saturated, and carrying droplets, at a flow determined by the person exhaling. To reproduce the conditions under which we calibrated the film, the breath inlet has six additional functions upstream of our sampling path.

[![Side view of a breath inlet: mouthpiece tube, one-way valve, droplet trap, pressure tap and vent, with a side-stream port feeding a filter, a dryer, the flow cell and a pump.](../assets/figures/m07-breath-inlet.svg)](../assets/figures/m07-breath-inlet.svg)

| Part | Job | Design rule |
| --- | --- | --- |
| Mouthpiece tube | Carry the whole exhalation at low resistance | 20–25 mm bore; a certified single-use part |
| One-way valve | Stop air being drawn back through the device | Low opening pressure; flow direction marked on the part |
| Droplet trap | Keep saliva and aerosol out of everything downstream | Perforated discs with offset holes, or a bacterial–viral filter made for spirometry |
| Coarse filter, desiccant, fine filter | Keep droplets off the desiccant and desiccant dust off the film | Sized in [Module 08](08-humidity-filtration-and-conditioning.md); replaced on a schedule |
| Pressure sensor | Show when an exhalation starts and whether it was steady and long enough | Reads across a known resistance; logged with the record |
| Side-stream port | Feed the cell at its own fixed flow | Pump downstream; the rest of the breath vents |
| Identifier | Tie the inlet's lot and its single use to the record | Printed code or NFC tag, read before sampling |

**Why not blow straight through the cell?** The exhaled nitric oxide standard asks for a steady 50 mL/s against 5–20 cm H₂O, which closes the soft palate and keeps nasal air out ([ATS/ERS 2005](https://doi.org/10.1164/rccm.200406-710ST)). Send that flow two ways:

| Path for 50 mL/s | Mean speed | Reynolds number | Consequence |
| --- | --- | --- | --- |
| 20 mm mouthpiece tube | 0.16 m/s | 200 | Laminar; almost no back-pressure |
| The 8 × 1 mm cell channel | 6.3 m/s | 710 | Thirty times the calibrated flow, and the person sets it |

So the inlet is *side-stream*. The person exhales through the wide tube, and the pump draws 100 mL/min, 3 % of the exhalation, from the tube's axis into the path of this module. The film sees its calibrated flow whatever the person does. The price is delay: the volume of the sampling line over 100 mL/min.

**Was the breath valid?** Flow through a known resistance reads as pressure, and exhaled volume is the integral of flow. At 50 mL/s a 6 s exhalation delivers 300 mL, twice the roughly 150 mL of airway dead space that never exchanged gas with blood. Firmware accepts a breath only if the pressure stayed in its band for the required time. Otherwise the record is flagged, not averaged ([Module 10](10-electronics-and-embedded-systems.md#time-records-and-flags)).

**Changes of section.** Narrow the bore gradually. A sudden step sheds a recirculating eddy, and an eddy is a mixing volume with its own $$\tau$$.

**Feeding several elements.** Parallel branches share one pressure drop, so each takes flow in inverse proportion to its resistance. For round branches that is $$d^4$$: a bore 10 % wide carries 1.46 times the flow. Either make each branch's resistance large against the manifold that feeds it and measure every branch, or do what the [stage B8](../build/b8-four-element-array.md) array does and pass one straight channel over all the elements in turn.

[![Left: flow in one of four parallel branches against its bore error, for round and slot branches. Right: sampling-line delay against line volume at three side-stream flows.](../assets/figures/m07-branch-balance.svg)](../assets/figures/m07-branch-balance.svg)

*Calculated from the laminar-flow formulas above. A slot's flow goes as the cube of its height, a round bore's as the fourth power.*

**Hygiene is part of the design.** Everything a mouth touches is single-use and bought certified for that purpose; spirometry practice adds an in-line filter and cleaning of whatever is downstream of it ([Graham et al. 2019](https://doi.org/10.1164/rccm.201908-1590ST)). A keyed fit that accepts the inlet only one way round, and a wipeable sleeve over the hand-held base, remove two ways to get it wrong. The course validates this inlet with simulated breath only ([stage B5](../build/b5-sampling-path.md#breath-inlet-extension)). Use with people needs an approved study protocol ([Module 12](12-breath-sensing-and-clinical-evidence.md)).


> **Variants**
>
> - **PFA tubing.** The best of the polymers tested for delay ([Deming et al. 2019](https://doi.org/10.5194/amt-12-3453-2019)).
> - **Higher flow.** A faster path, at the cost of pressure drop and more water delivered to the dryer each minute.
> - **Open sampling.** No enclosure: the sensors sit in the moving air, as in wind-tunnel array studies ([Vergara et al. 2013](https://doi.org/10.1016/j.snb.2013.05.027)). Fast, but the flow over the sensor is then whatever the room provides.
> - **Main-stream breath sensing.** The film sits in the full exhalation, so there is no sampling-line delay. Flow, water and droplets all reach the film, and the calibration must then cover every flow a person can produce.
{: .variants-box}

> **How to read a claim**
>
> A response time means little until you know where the clock started (the valve command, or arrival at the sensor), the flow, the volume between valve and sensor, and whether tubing, filter and dryer were in the path. Look for a bypass trace and for the same step at two flows.
{: .claim-box}

## Check yourself

1. A 2 mL cell that mixes well is fed at 60 mL/min. How long until it reaches 95 % of a step?

   <details markdown="1"><summary>Answer</summary>

   $$\tau = 2/60$$ min $$= 2$$ s. $$t_{95} = -\tau \ln 0.05 = 6.0$$ s.
   </details>

2. You double the length of a tube and halve its bore at the same flow. What happens to the pressure drop, the volume and the wall delay?

   <details markdown="1"><summary>Answer</summary>

   Pressure drop scales as $$L/d^4$$: $$2 \times 16 = 32$$ times. Volume scales as $$L d^2$$: half. Wall delay scales as $$dL$$: unchanged. The tube is faster to flush and no better for sticky vapours.
   </details>

3. A step response has a long tail. You halve the cell volume and the tail does not change. Is the film to blame?

   <details markdown="1"><summary>Answer</summary>

   Not shown. The cell was not the cause, but tubing, filter, dryer and any dead volume upstream remain. Bypass them one at a time, and compare a polar vapour with carbon dioxide: a tail on the polar vapour only points to sorption, a tail on both to dead volume.
   </details>

4. A side-stream line of 2 mm bore and 0.30 m length feeds the cell at 100 mL/min. How late does breath reach the film, and how much of a 6 s exhalation at 50 mL/s does the pump take?

   <details markdown="1"><summary>Answer</summary>

   Line volume is $$\pi (1\ \mathrm{mm})^2 \times 0.30\ \mathrm{m} = 0.94$$ mL, so the delay is $$0.94/1.67 = 0.57$$ s. The pump takes $$1.67 \times 6 = 10$$ mL of the 300 mL exhaled: 3 %.
   </details>

> **Key papers**
>
> - Pagonis, Krechmer, de Gouw, Jimenez & Ziemann (2017), [Effects of gas–wall partitioning in Teflon tubing and instrumentation on time-resolved measurements of gas-phase organic compounds](https://doi.org/10.5194/amt-10-4687-2017), *Atmos. Meas. Tech.* 10, 4687–4696.
> - Deming, Pagonis, Liu, Day, Talukdar, Krechmer, de Gouw, Jimenez & Ziemann (2019), [Measurements of delays of gas-phase compounds in a wide variety of tubing materials due to gas–wall interactions](https://doi.org/10.5194/amt-12-3453-2019), *Atmos. Meas. Tech.* 12, 3453–3461.
> - Vergara, Fonollosa, Mahiques, Trincavelli, Rulkov & Huerta (2013), [On the performance of gas sensor arrays in open sampling systems using Inhibitory Support Vector Machines](https://doi.org/10.1016/j.snb.2013.05.027), *Sens. Actuators B* 185, 462–477.
> - Schmuker, Bahr & Huerta (2016), [Exploiting plume structure to decode gas source distance using metal-oxide gas sensors](https://doi.org/10.1016/j.snb.2016.05.098), *Sens. Actuators B* 235, 636–646.
> - American Thoracic Society & European Respiratory Society (2005), [ATS/ERS recommendations for standardized procedures for the online and offline measurement of exhaled lower respiratory nitric oxide and nasal nitric oxide](https://doi.org/10.1164/rccm.200406-710ST), *Am. J. Respir. Crit. Care Med.* 171, 912–930.
{: .key-papers}
