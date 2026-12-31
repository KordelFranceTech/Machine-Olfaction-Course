---
layout: course
title: "Integrated example"
section: projects
kicker: "Projects · One reading, end to end"
meta: "About 1 hour · Python standard library only · goes with stages B0 and B3"
math: true
description: "You follow one synthetic reading through the reference build: gas with 10 % oxygen goes in, and '10.0 ± 0.3 % oxygen' comes out. Every input is a design value from stage B3."
---

**You follow** one synthetic reading through the reference build: gas with 10 % oxygen goes in, and "10.0 ± 0.3 % oxygen" comes out. Every input is a design value from [stage B3](build/b3-choose-the-potential.md). Nothing here is a measurement or an ODK performance specification. For an ODK integration, the [data guide](odk-data.md) follows an unchanged export into an auditable analysis.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## The chain

| Step | Relation | At 10 % oxygen |
| --- | --- | --- |
| Gas | $$c_g = x\,p/(RT)$$ | 4.09 mol/m³ at 25 °C and 1 atm |
| Partitioning | $$c_f = K c_g$$ | $$K = 0.095$$, so 0.390 mol/m³ |
| Film transport | $$t_{90} = 0.30\,L^2/D$$ | 0.30 s |
| Current | $$i_\mathrm{ss} = nFADc_f/L$$ | 12.8 µA |
| Noise | $$\sigma_s/\sqrt{N}$$ | 0.10 µA per sample; 0.010 µA over 20 s |
| Calibration | $$x_0 = (y_0 - a)/b$$ | $$b = 1.28$$ µA per percent |
| Decision | Value with uncertainty, below the limit, or invalid | 10.0 ± 0.3 % |

**Partitioning.** The solubility of oxygen in [EMIM][NTf₂], taken as 3.9 mol/m³ under one atmosphere of oxygen, is the least certain input. Dividing it by the gas concentration at one atmosphere, 40.9 mol/m³, gives $$K$$.

**Film transport.** The electrode consumes every oxygen molecule that reaches it. After a step at the top of the film, the current follows

$$ \frac{i(t)}{i_\mathrm{ss}} = 1 + 2\sum_{n=1}^{\infty}(-1)^n \exp\!\left(-\frac{n^2\pi^2 D t}{L^2}\right) $$

and reaches 90 % at $$0.30\,L^2/D = 0.30$$ s in the 27 µm film. This is faster than the $$1.03\,L^2/D$$ we obtained in stage B2, where the base consumed nothing. However, the gas cell with a 3 s flush time needs 14 s to come within 1 %. This is why in B3 we hold each step for 60 s and average the last 20 s.

**Uncertainty.** A straight-line fit to $$n$$ standards, with residual standard deviation $$s$$, gives

$$ u_\mathrm{fit} = \frac{s}{b}\sqrt{1 + \frac{1}{n} + \frac{(x_0-\bar x)^2}{S_{xx}}}, \qquad u = \sqrt{u_\mathrm{fit}^2 + (0.015\,x_0)^2} $$

where $$S_{xx} = \sum_i (x_i-\bar x)^2$$. The 1.5 % is the uncertainty of a gas standard blended with two 2 % flow meters ([Module 11](modules/11-calibration-and-uncertainty.md)), taken as common to all levels. The report is $$x_0 \pm 2u$$.

## Run it

```python
import random
import statistics as st
from math import exp, log, pi, sqrt

F, R, T, P = 96485.0, 8.314, 298.15, 101325.0   # C/mol, J/(mol K), K, Pa
A, L = 1.26e-5, 27e-6       # m² (4 mm gold disc); m (1 µL over 37 mm²)
D, S = 7.3e-10, 3.9         # m²/s; mol/m³ under 1 atm of oxygen (assumed)
BASELINE, NOISE, DT = 0.40, 0.10, 0.2   # µA; µA rms per sample; s between samples
TAU_CELL, FULL_SCALE = 3.0, 100.0       # s to flush the gas cell; µA input range
U_STANDARD = 0.015          # relative; gas blended with two 2 % flow meters


def gas_concentration(x):   # percent by volume -> mol/m³
    return x / 100 * P / (R * T)


K = S / gas_concentration(100)          # partition coefficient, film over gas


def steady_current(x):      # µA, one electron per oxygen molecule
    return F * A * D * K * gas_concentration(x) / L * 1e6


def film_fraction(t):       # i(t)/i_ss after a step at the top of the film
    return 1 + 2 * sum((-1) ** n * exp(-(n * pi) ** 2 * D * t / L ** 2) for n in range(1, 40))


def reading(x, rng, seconds=20):        # mean current over the end of a step, µA
    samples = round(seconds / DT)
    return st.fmean(BASELINE + steady_current(x) + rng.gauss(0, NOISE) for _ in range(samples))


rng = random.Random(4)
levels = [0, 5, 10, 15, 21]             # percent oxygen in dry nitrogen
means = [reading(x, rng) for x in levels]
n, xbar, ybar = len(levels), st.fmean(levels), st.fmean(means)
sxx = sum((x - xbar) ** 2 for x in levels)
slope = sum((x - xbar) * (y - ybar) for x, y in zip(levels, means)) / sxx
intercept = ybar - slope * xbar
s_fit = sqrt(sum((y - intercept - slope * x) ** 2 for x, y in zip(levels, means)) / (n - 2))
blank = [BASELINE + rng.gauss(0, NOISE) for _ in range(100)]
limit = 3.3 * st.stdev(blank) / slope   # detection limit for one sample, percent


def uncertainty(x0):        # standard uncertainties in percent oxygen: fit, gas standard
    u_fit = s_fit / slope * sqrt(1 + 1 / n + (x0 - xbar) ** 2 / sxx)
    return u_fit, U_STANDARD * x0


def report(current, status="ok"):
    if status != "ok" or not 0 <= current < 0.95 * FULL_SCALE:
        return "invalid"
    x0 = (current - intercept) / slope
    if x0 < limit:
        return f"below the detection limit of {limit:.2f} %"
    u = sqrt(sum(term ** 2 for term in uncertainty(x0)))
    return f"{x0:.1f} ± {2 * u:.1f} % oxygen (k = 2)"


t90_film = 0.3035 * L ** 2 / D
assert abs(film_fraction(t90_film) - 0.90) < 0.001
assert abs(steady_current(21) - 26.9) < 0.1 and abs(slope - 1.28) < 0.01
print(f"gas      {gas_concentration(10):.2f} mol/m³")
print(f"film     {K * gas_concentration(10):.3f} mol/m³ (K = {K:.4f})")
print(f"settling film {t90_film:.2f} s to 90 %; cell {TAU_CELL * log(100):.0f} s to 99 %")
print(f"current  {steady_current(10):.2f} µA above a {BASELINE:.2f} µA baseline")
print(f"fit      slope {slope:.3f} µA per %, intercept {intercept:.2f} µA, residual {s_fit:.3f} µA")
print("budget   fit %.3f %%, gas standard %.3f %%" % uncertainty(10))
print("unknown ", report(reading(10, rng)))
print("blank   ", report(reading(0, rng)))
print("overload", report(250.0))
print("lifted  ", report(0.0, status="contact"))
```

It prints:

```text
gas      4.09 mol/m³
film     0.390 mol/m³ (K = 0.0954)
settling film 0.30 s to 90 %; cell 14 s to 99 %
current  12.82 µA above a 0.40 µA baseline
fit      slope 1.282 µA per %, intercept 0.41 µA, residual 0.009 µA
budget   fit 0.008 %, gas standard 0.150 %
unknown  10.0 ± 0.3 % oxygen (k = 2)
blank    below the detection limit of 0.26 %
overload invalid
lifted   invalid
```

## Read the result

[![Left: the current after a step to 10 percent oxygen, limited by the gas cell and not by the film. Right: the calibration line, with the unknown reading mapped back to oxygen and its uncertainty band.](assets/figures/proj-integrated-walk.svg)](assets/figures/proj-integrated-walk.svg)

*Synthetic data. Drawn by running the code above; the model that made the unknown also made the calibration.*

- **Noise is not the uncertainty.** The fit contributes 0.008 % oxygen and the gas standard 0.15 %. A quieter amplifier would change nothing. A better flow meter would.
- **One session only.** [Module 11](modules/11-calibration-and-uncertainty.md) adds the 6 % shift in sensitivity found on a second day at stage B7, and the interval grows to ± 0.8 %.
- **Calibration absorbs the model.** Errors in $$K$$, $$D$$, $$A$$ and $$L$$ cancel while they stay the same between calibration and use, which is why stage B0 accepts a factor of two. So hold temperature, film thickness and water content steady.
- **Dry gas only.** In humid air the same oxygen gives a larger current (stage B3), and this calibration would read high.
- **Three outcomes.** A blank reports "below the detection limit". An overload or a lifted cartridge reports "invalid", although the lifted cartridge reads zero current.

The limit of 0.26 % is for one 0.2 s sample, as in stage B3. [Module 20](modules/20-system-design-and-evidence.md) shows how far averaging can lower it.

## Break it

1. Set `L = 135e-6`, the 5 µL film. Predict the current and the film's settling time before you run it.
2. Multiply the unknown's current by 1.5, the humid-air factor in the synthetic B3 data, and leave the calibration alone. What does the report say, and which extra measurement would catch it?
3. Replace oxygen with ethanol read by impedance. Which rows of the table survive?

> **Path A · With the Scentience ODK**
>
> The transferable chain is export → field and unit audit → baseline → repeated trials → held-out decision → qualified report. Use the [ODK data guide](odk-data.md) and your actual output units. Do not substitute kit outputs into the code's oxygen-percent or microamp columns. A separate concentration calibration requires independently known standards and an appropriate uncertainty model; nominal liquid additions to a box do not supply that evidence. Without standards, report observed response and repeatability, leaving concentration accuracy and detection limits unestablished.
{: .odk-box}

Then write your own chain into a [design dossier](design-studio.md), one row per step, each with its source.
