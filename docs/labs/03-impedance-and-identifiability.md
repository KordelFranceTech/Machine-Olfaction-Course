---
layout: course
title: "Impedance and identifiability"
section: labs
kicker: "Lab 03 · goes with stage B2"
meta: "About 3 hours · needs Modules 04 to 06"
math: true
description: "Lab 3: fit an impedance spectrum and decide which parameters the measured band fixed, which it only seemed to fix, and which films pass on numbers you can trust."
---

**Question.** A fit to an impedance spectrum always returns numbers. Which of them did the measured band fix, which did it only seem to fix, and which films of stage B2 pass on numbers you can trust?

> **Path A · ODK application · O2 · what a fit can identify**
>
> Complete the synthetic impedance tasks below. The ODK course route uses documented exported readings; it does not require access to impedance spectra or internal electrode parameters. **Hand in:** the existing fit results and one example of a claim an ODK output alone cannot establish. Apply that distinction to [O2](../odk-track.md#o2).
{: .odk-box}

[![Magnitude and phase of the impedance of five films from 1 Hz to 100 kHz: three good films, one left in room air and one dewetted, with the fitted series resistance of film 1 and the phase limit of stage B2.](../assets/figures/lab03-five-spectra.svg)](../assets/figures/lab03-five-spectra.svg)

*Synthetic data. The magnitude is still 18.6 Ω at 100 kHz, well above the fitted 11.0 Ω. No point on the curve is the resistance, so it has to come from a fit.*

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What you need

- The notebook [`lab03-impedance-and-identifiability.ipynb`](../assets/notebooks/lab03-impedance-and-identifiability.ipynb). It uses numpy, scipy, pandas and matplotlib and runs offline. The same code is in the repository as `tools/labs/lab03_impedance_and_identifiability.py`. {% include colab-badge.html notebook="lab03-impedance-and-identifiability.ipynb" %}
- [`b2-impedance.csv`](../assets/data/build/b2-impedance.csv): spectra of five films, 41 frequencies from 1 Hz to 100 kHz. Synthetic.
- [`b1-impedance.csv`](../assets/data/build/b1-impedance.csv): its `shorting_chip` rows give the contact resistance. Synthetic.

The model is that of [stage B2](../build/b2-electrode-and-film.md) and [Module 06](../modules/06-electrochemical-methods.md): a series resistance and a constant-phase element,

$$ Z = R_s + \frac{1}{Q\,(j\omega)^{\alpha}} $$

A parameter is *identifiable* when the data could have fixed it. That depends on the model, the band and the noise.

## Tasks

1. **Look, then fit.** Plot magnitude and phase of the five spectra. Fit $$R_s$$, $$Q$$ and $$\alpha$$ to each by least squares, with every residual divided by $$\lvert Z\rvert$$. *Hand in* a table of parameters with standard errors, and the residuals of one fit against frequency.
2. **Decide.** Take the contact resistance from the shorting chip, subtract it, and apply the two checks of stage B2: film resistance within 15 % of 9.0 Ω, and phase below −75° at 1 Hz. Repeat the first check with $$\lvert Z\rvert$$ at 100 kHz in place of the fitted $$R_s$$. *Hand in* pass or fail for each film, the likely cause of each failure, and what the shortcut does to the good films.
3. **Cut the top.** Simulate the good film 200 times with fresh 1 % noise and fit each copy, with the band stopping at 100 kHz, 10 kHz, 1 kHz and 100 Hz. Do it once with noise in the magnitude only, as in the data file, and once with independent noise on the real and imaginary parts. *Hand in* the central 90 % of $$R_s$$ for each case, beside 1.645 standard errors from the Jacobian, and say how high the band must reach.
4. **Cut the bottom.** Add a leak resistance in parallel with the element. For bands starting at 1, 10 and 100 Hz, find the smallest leak that the data cannot exclude. Then simulate a film with a 2.2 MΩ leak, measure it from 100 Hz up, fit the model without a leak and extrapolate the phase to 1 Hz. *Hand in* the three bounds, the frequency needed to see a 1 GΩ leak, and a one-sentence rule for the build log.
5. **What no band can fix.** Split $$R_s$$ into contacts and film and compute the rank of the Jacobian. Then fit the film left in room air two ways: $$\alpha$$ free with no leak, and $$\alpha = 0.90$$ with a leak. *Hand in* the rank, the measurement that separates contacts from film, and which explanation the data support.

## What good work shows

<details markdown="1">
<summary>Show</summary>

**Task 1.** At 100 kHz the phase of the good films is still near −45°, so the magnitude has not reached its floor and no point on the curve is $$R_s$$.

| Film | $$R_s$$ (Ω) | $$\alpha$$ |
| --- | --- | --- |
| 1 | 11.04 ± 0.08 | 0.900 |
| 2 | 10.76 ± 0.06 | 0.911 |
| 3 | 11.38 ± 0.07 | 0.900 |
| Left in room air | 9.11 ± 0.21 | 0.800 |
| Dewetted | 25.55 ± 0.23 | 0.880 |

Residuals are about 0.7 % of $$\lvert Z\rvert$$ and show no pattern. For film 1 the element is 425 kΩ at 1 Hz and falls to $$R_s$$ only near 125 kHz.

**Task 2.** Contacts are 2.0 Ω. Films 1 to 3 give 9.0, 8.8 and 9.4 Ω with phases of −81° to −82°: pass. The film left in room air gives 7.1 Ω, 21 % low, at −72°: it fails both checks, as a film that has taken up water does. The dewetted film gives 23.6 Ω at −79°: it fails on resistance alone, because liquid has pulled back from some fingers. With $$\lvert Z\rvert$$ at 100 kHz the three good films read 59 to 94 % high and all fail.

**Task 3.** The check needs $$R_s$$ to within 1.35 Ω.

| Band stops at | Magnitude noise only | Noise on both parts | Jacobian |
| --- | --- | --- | --- |
| 100 kHz | ± 0.09 Ω | ± 0.13 Ω | ± 0.13 Ω |
| 10 kHz | ± 0.26 Ω | ± 0.9 Ω | ± 0.9 Ω |
| 1 kHz | ± 2.5 Ω | ± 7 Ω | ± 7.5 Ω |
| 100 Hz | ± 27 Ω | ± 58 Ω | ± 59 Ω |

The Jacobian assumes independent, equal noise on the two parts, and matches the simulation that has it. Noise in the magnitude alone leaves the phase exact, and far from its floor the phase is what locates $$R_s$$. A band that stops at 10 kHz is comfortable if the phase is clean and uses two-thirds of the tolerance if it is not. One that stops at 1 kHz fails either way. Measure the noise of both parts on the dummy cell of stage B1 before you trust either column. Module 06 quotes ± 2.9 Ω at 1 kHz for magnitude noise with a little added noise on the real part. The estimator matters too: a fit that only scans $$\alpha$$ in steps of 0.002 returns ± 4.8 Ω from the same simulation, because one step in $$\alpha$$ moves $$R_s$$ by ohms.

**Task 4.** The smallest leak not excluded is 56 MΩ from 1 Hz, 7.5 MΩ from 10 Hz and 0.75 MΩ from 100 Hz: about a hundred times the element's impedance at the bottom of the band, the reciprocal of the noise. A 1 GΩ leak would need 0.03 Hz, 33 s a cycle. The film with a 2.2 MΩ leak, fitted from 100 Hz, leaves residuals like a sound film's and extrapolates to −81° at 1 Hz. Measured there it reads −70.5° and fails. Rule: a check stated at 1 Hz is passed only by a measurement at 1 Hz.

[![Left: film resistance against phase at 1 Hz for the five films, with the pass region of stage B2; open circles show the three good films when the magnitude at 100 kHz is used in place of the fit. Right: the phase of a film with a 2.2 MΩ leak, measured down to 1 Hz and extrapolated from a fit that starts at 100 Hz.](../assets/figures/lab03-pass-or-fail.svg)](../assets/figures/lab03-pass-or-fail.svg)

*Synthetic data. Three films pass both checks; reading the magnitude at 100 kHz would fail all three. A leak that a band from 100 Hz cannot see shows at 1 Hz: −70.5° measured against −81° extrapolated.*

**Task 5.** Four parameters, rank three: only the sum of contacts and film is identifiable, at any band and any noise. The shorting chip supplies the missing number. For the film left in room air, the wet-film model leaves 0.7 % residuals and the dry-film-with-leak model 22 %: a leak bends the phase only at the bottom of the band, while $$\alpha = 0.80$$ tilts all five decades. Drying the film and repeating the spectrum would confirm it.

</details>

> **In the build**
>
> [Stage B2](../build/b2-electrode-and-film.md) accepts a film on its fitted resistance and its phase at 1 Hz. This lab shows why the fit needs the whole band to 100 kHz, why the contact resistance must come from the shorting chip of [stage B1](../build/b1-potentiostat-check.md), and why [stage B4](../build/b4-cartridge-and-contacts.md) tests insulation with a direct current instead of a spectrum.
{: .build-box}

## Going further

- **Is the spectrum valid at all?** Test the five spectra against the Kramers–Kronig relations ([Boukamp 1995](https://doi.org/10.1149/1.2044210)) with the open package [impedance.py](https://doi.org/10.21105/joss.02349), then compare its fit with yours.
- **Model choice.** Replace the constant-phase element by an ideal capacitor and look at the residuals. [Lazanas & Prodromidis (2023)](https://doi.org/10.1021/acsmeasuresciau.2c00070) review what each circuit element can and cannot stand for.
