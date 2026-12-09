---
layout: course
title: "Transport and storage"
section: labs
kicker: "Lab 02 · goes with stages B0 and B5"
meta: "About 3 hours · needs Modules 03, 07 and 09"
math: true
description: "Lab 2: find how fast a sensing film can answer a change in the gas, what can hide that speed, and how long a test atmosphere keeps in a sample bag."
---

**Question.** How fast can a film of thickness $$L$$ answer a change in the gas, what can hide that speed, and how long can a test atmosphere wait in a bag before it stops being the sample you made?

> **Path A · ODK application · O3 · response and recovery**
>
> Use a repeated recording from [O3](../odk-track.md#o3) to compare response and recovery between sessions, alongside temperature and humidity. Keep the storage-loss tasks below on their synthetic data unless a supervised experiment also measures the inlet concentration and has controls for leaks, adsorption and instrument drift. A declining ODK output in a box alone cannot identify sample loss. **Hand in:** the observed time course, repeatability and at least two competing explanations.
{: .odk-box}

[![Left: the response of a film to a step in the gas, read as the current into the electrode and as the concentration at the electrode, against time in units of thickness squared over diffusion coefficient. Right: ethanol recovered from single-wall and double-wall bags over 24 hours, with fitted decay rates.](../assets/figures/lab02-film-and-bag.svg)](../assets/figures/lab02-film-and-bag.svg)

*Synthetic data on the right; the left panel is calculated. The same film reaches 90 % at 0.30 or 1.03 L²/D depending on how it is read, and a single-wall bag keeps 95 % of its ethanol for 3.4 h.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab02-transport-and-storage.ipynb`](../assets/notebooks/lab02-transport-and-storage.ipynb). It uses numpy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab02_transport_and_storage.py`. {% include colab-badge.html notebook="lab02-transport-and-storage.ipynb" %}
- No data file. The film is computed from the design values of [stage B0](../build/b0-model-and-parts.md). The stored-sample readings are synthetic: the notebook generates them from invented rate constants with a fixed seed.

Two models carry the lab. Inside the film, with the gold at $$x = 0$$ and the gas at $$x = L$$:

$$ \frac{\partial c}{\partial t} = D\,\frac{\partial^2 c}{\partial x^2} $$

At the gold, amperometry consumes every molecule ($$c = 0$$) and impedance consumes none (no flux). In a storage bag, a vapour is lost to the wall and permeates through it towards the concentration outside:

$$ \frac{dc}{dt} = -k_\mathrm{wall}\,c - k_\mathrm{perm}\,(c - c_\mathrm{out}) $$

Permeation is the passage of molecules through the wall material itself. Take it as inversely proportional to wall thickness, and wall loss as independent of it.

## Tasks

1. **Solve and check.** Run the explicit finite-difference solver for the 27 µm film with each condition at the gold. Express both times to 90 % as multiples of $$L^2/D$$. Repeat on 5, 10, 20, 40 and 80 cells, then raise $$r = D\,\Delta t/\Delta x^2$$ until the solution breaks. *Hand in* the two multiples, the error against cell count, and the largest stable time step for oxygen on 40 cells.
2. **Thickness series.** Simulate 1, 2, 3 and 5 µL on the 37 mm² well: oxygen by amperometry ($$D = 7.3\times10^{-10}$$ m²/s) and a vapour by impedance ($$D = 3\times10^{-10}$$ m²/s, a design value). *Hand in* a log–log plot of time to 90 % against thickness, its slope, and the largest film volume that answers within 5 s by impedance.
3. **A step that is not a step.** Let the gas side rise as $$1 - e^{-t/\tau}$$, a stirred volume ahead of the film, and repeat the series for $$\tau$$ = 0.3, 1 and 3 s. *Hand in* the slope for each, the largest $$\tau$$ that still passes the slope test of stage B2 (1.8 to 2.2), and one way to recover the slope without changing the plumbing.
4. **Fit a holding time.** Fit the decay rate to the synthetic ethanol readings from the single-wall bag, with its standard error. *Hand in* the rate, the longest wait that keeps 95 % of the ethanol, and the new figure if the bag is filled to 1 L instead of 3 L.
5. **Split the loss, then decide.** One decay gives only $$k_\mathrm{wall} + k_\mathrm{perm}$$. Use the bag with twice the wall thickness to separate them. Then find when a bag of dry air in a room at 50 % relative humidity passes 5 %. *Hand in* both rates with uncertainties, that time, the holding time you would write into the procedure, and the one change to the bag that lengthens it most.

> **Did you know?**
>
> [![A single hump of airflow labelled one sniff, under 200 ms long, leading to a choice between two odours, A and B.](../assets/figures/fact-one-sniff.svg){: .fact-art}](../assets/figures/fact-one-sniff.svg)
>
> A rat needs one sniff, under 200 ms, to tell two similar odours apart at its best accuracy. This lab asks the same of a film: how fast can it answer, and what hides that speed?
>
> Source: [Uchida & Mainen 2003](https://doi.org/10.1038/nn1142), *Nature Neuroscience*.
> {: .fact-source}
{: .fact-box}

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** The current reaches 90 % at $$0.304\,L^2/D$$ and the concentration at a blocked base at $$1.031\,L^2/D$$: 0.30 s for oxygen and 2.5 s for the vapour. Forty cells give both within 0.1 %. The error falls fourfold for each halving of the spacing. Above $$r = 0.5$$ the solution oscillates and grows without limit, so the largest step on 40 cells is 0.31 ms.

**Task 2.** Both slopes are 2.00. Times to 90 % run from 0.30 s to 7.6 s by amperometry and from 2.5 s to 63 s by impedance. A 5 s limit by impedance allows 38 µm, or 1.4 µL.

**Task 3.**

| $$\tau$$ (s) | 0 | 0.3 | 1 | 3 |
| --- | --- | --- | --- | --- |
| Slope | 2.00 | 1.92 | 1.70 | 1.28 |

The slope passes up to about 0.7 s. Behind the 5 mL dryer (3 s) the thinnest film seems to take 8.3 s instead of 2.5 s, and the test fails although the film is sound. The thin films are hidden first. Fitting only the 2, 3 and 5 µL films brings the slope back to 1.92 at 0.8 s, but not at 3 s. A slope below 2 accuses the plumbing, not the diffusion equation.

[![Left: time to 90 % against film thickness on logarithmic axes, for an ideal step and for inlet time constants of 0.3, 1 and 3 seconds. Right: the fitted slope against the inlet time constant, with the band of 1.8 to 2.2 that stage B2 accepts.](../assets/figures/lab02-inlet-hides-slope.svg)](../assets/figures/lab02-inlet-hides-slope.svg)

*Calculated with the lab's solver, not measured. A slow volume ahead of the film hides the thin films first, and a sound film then fails the slope test: 1.70 at 1 s and 1.28 at 3 s.*

**Task 4.** $$k = 0.015 \pm 0.0004$$ per hour. Ninety-five percent survives 3.4 h, or 3.3 h if the rate is taken two standard errors high; 89 % is left after 8 h. Both rates scale as wall area over gas volume, so a bag one-third full holds for 1.1 h.

**Task 5.** $$k_\mathrm{perm} = 0.011 \pm 0.001$$ and $$k_\mathrm{wall} = 0.004 \pm 0.001$$ per hour. Each is far less certain than their sum: a difference of two fits inherits both errors. Water reaches 5 % relative humidity after 2.1 h, when 97 % of the ethanol is still there. So water, not ethanol, sets the holding time: write 2 h. A wall twice as thick halves both permeation rates and gives about 4 h. A better lining removes only the smaller term and does nothing about the water.

</details>

> **In the build**
>
> [Stage B0](../build/b0-model-and-parts.md) uses $$L^2/D$$ to choose 1 µL. [Stage B2](../build/b2-electrode-and-film.md) tests the slope of 2 with a humidity step, which must be faster than the thinnest film. [Stage B5](../build/b5-sampling-path.md) makes each test atmosphere in a 3 L bag, keeps a blank bag beside it and uses both the same day. The rates in this lab are invented. Your own bag needs its own recovery curve.
{: .build-box}

## Going further

- **A lossy path looks faster.** Add a wall loss $$k$$ to a stirred volume: $$dc/dt = a\,(c_\mathrm{in} - c) - kc$$ with $$a = Q/V$$. Show that the plateau is $$a/(a+k)$$ of the inlet and that 90 % of that plateau is reached in $$2.3/(a+k)$$. Always state which plateau a response time refers to, then compare areas as well as plateaus in [`b5-step-responses.csv`](../assets/data/build/b5-step-responses.csv) (synthetic).
- **Background.** Add the constant source $$b$$ of [Module 09](../modules/09-sample-storage-and-modularity.md) to the bag model and find a pair $$(k, b)$$ that gives a steady reading while the sample is being lost.
- **Published bag studies.** [Beauchamp et al. (2008)](https://doi.org/10.1088/1752-7155/2/4/046001) and [Mochalski et al. (2013)](https://doi.org/10.1039/C2AN36193K) measured recovery against storage time in polymer sampling bags. List the controls each used that this lab's model leaves out.
