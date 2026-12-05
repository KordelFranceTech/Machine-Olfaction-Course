---
layout: course
title: "Prerequisite check"
kicker: "Start here · Ten questions and a route"
meta: "About 30 minutes · the course assumes calculus, linear algebra, probability and basic programming"
math: true
---

**After this check you know** which gaps to close before Module 01, and which of the three routes through the course suits what you have.

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## What is assumed

Questions 1 to 7 cover what the course assumes. Miss more than two and you should close the gap first; each answer names a bridge. Questions 8 to 10 cover chemistry and circuits, which the course does not assume. A miss there only tells you which module to read slowly.

Work each question on paper before you open its answer.

## Ten questions

1. **Calculus.** A sensor obeys $$\tau\,dy/dt + y = x$$. The input $$x$$ steps from 0 to 1. What is $$y$$ after one time constant, and when does it reach 0.9?

   <details markdown="1"><summary>Answer</summary>

   $$y = 1 - e^{-t/\tau}$$, so 0.63 at $$t = \tau$$, and 0.9 at $$t = \tau\ln 10 = 2.3\,\tau$$. Bridge: first-order linear equations in [OpenStax Calculus, volume 2, chapter 4](https://openstax.org/books/calculus-volume-2/pages/4-introduction). Used in [Module 07](modules/07-sampling-and-fluidics.md#a-mixing-volume-smears) and [Module 14](modules/14-signal-processing-and-features.md#the-film-is-the-first-filter).
   </details>

2. **Calculus.** Diffusion across a layer of thickness $$L$$ takes a time of order $$L^2/D$$. What are the units of $$D$$? What does halving $$L$$ do?

   <details markdown="1"><summary>Answer</summary>

   m²/s. The time falls fourfold: 2.4 s becomes 0.6 s for 27 µm and $$D = 3\times10^{-10}$$ m²/s. Bridge: [Module 03](modules/03-transport-and-partitioning.md#diffusion-and-its-clock) derives it; you need only partial derivatives to follow.
   </details>

3. **Probability.** A test is positive for 90 % of affected people and negative for 95 % of unaffected people. One person in a hundred is affected. What fraction of positives are true?

   <details markdown="1"><summary>Answer</summary>

   $$0.90\times0.01/(0.90\times0.01 + 0.05\times0.99) = 15$$ %. Bridge: conditional probability in [Blitzstein & Hwang, *Introduction to Probability*](https://doi.org/10.1201/9780429428357), chapter 2. Used in [Module 12](modules/12-breath-sensing-and-clinical-evidence.md#three-traps-in-one-study) and [Module 19](modules/19-multimodal-fusion.md).
   </details>

4. **Probability.** One reading has a standard deviation of 0.2. What is the standard deviation of the mean of 100 independent readings? Name one error that averaging does not remove.

   <details markdown="1"><summary>Answer</summary>

   $$0.2/\sqrt{100} = 0.02$$. Anything the readings share survives: an offset, a drift, a wrong standard. Bridge: [Module 13](modules/13-arrays-and-selectivity.md#redundancy-and-shared-error).
   </details>

5. **Linear algebra.** Two sensors read $$y_1 = c_A + c_B$$ and $$y_2 = 2c_A + 2c_B$$. Can you recover both concentrations?

   <details markdown="1"><summary>Answer</summary>

   No. The second row is twice the first, so the matrix has rank 1: one equation, two unknowns. Bridge: [Boyd & Vandenberghe, *Introduction to Applied Linear Algebra*](https://doi.org/10.1017/9781108583664), chapters on linear independence and least squares.
   </details>

6. **Linear algebra.** Solve $$2a + 0.5b = 6.5$$, $$0.5a + 2b = 3.5$$. Then say why rows (1, 1) and (1, 1.01) would make a poor pair of sensors.

   <details markdown="1"><summary>Answer</summary>

   $$a = 3$$, $$b = 1$$. The second pair is almost parallel: the readings differ by $$0.01\,b$$, so a small error in either moves $$b$$ a hundredfold. Its condition number is 402 against 1.7. Bridge: [Module 13](modules/13-arrays-and-selectivity.md#rank-and-conditioning).
   </details>

7. **Programming.** Write a few lines that load [`b3-oxygen-steps.csv`](assets/data/build/b3-oxygen-steps.csv), skip its comment lines, and print the mean current at each oxygen level.

   <details markdown="1"><summary>Answer</summary>

   ```python
   import pandas as pd
   df = pd.read_csv("b3-oxygen-steps.csv", comment="#")
   print(df.groupby("oxygen_percent")["current_ua"].mean())
   ```

   Any language will do; the labs use Python with numpy, scipy, pandas and matplotlib. Bridge: the [Python tutorial](https://docs.python.org/3/tutorial/), then [10 minutes to pandas](https://pandas.pydata.org/docs/user_guide/10min.html).
   </details>

8. **Chemistry.** Air is 21 % oxygen. How many moles of oxygen are in a cubic metre at 25 °C and 101.325 kPa?

   <details markdown="1"><summary>Answer</summary>

   $$c = xP/RT = 0.21 \times 101\,325/(8.314 \times 298.15) = 8.6$$ mol/m³. Taught in [Module 01](modules/01-molecules-and-measurement.md#four-ways-to-state-an-amount).
   </details>

9. **Chemistry.** A molecule gains one electron at an electrode. Is it oxidised or reduced? What current flows when $$2.8\times10^{-10}$$ mol/s react?

   <details markdown="1"><summary>Answer</summary>

   Reduced. Each mole carries $$F = 96\,485$$ C, so $$i = 96\,485 \times 2.8\times10^{-10} = 27$$ µA. Taught in [Module 02](modules/02-thermodynamics-and-redox.md#an-electrode-sets-the-energy-of-electrons).
   </details>

10. **Circuits.** 27 µA flows through a 10 kΩ resistor. What voltage appears across it? What is the impedance of a 1.2 µF capacitor at 1 Hz?

    <details markdown="1"><summary>Answer</summary>

    $$V = iR = 0.27$$ V. $$\lvert Z\rvert = 1/(2\pi f C) = 133$$ kΩ, with the current leading the voltage by 90°. Taught in [Module 10](modules/10-electronics-and-embedded-systems.md#two-amplifiers-around-a-cell) and [Module 06](modules/06-electrochemical-methods.md#impedance-and-what-a-band-cannot-fix).
    </details>

## Read slowly if you come from

| Background | Slow down for | Because |
| --- | --- | --- |
| Mathematics, computer science | Modules [02](modules/02-thermodynamics-and-redox.md), [04](modules/04-electrode-interfaces.md) and [10](modules/10-electronics-and-embedded-systems.md) | Potentials, interfaces and amplifiers are new vocabulary |
| Chemistry | Modules [10](modules/10-electronics-and-embedded-systems.md), [13](modules/13-arrays-and-selectivity.md) and [15](modules/15-machine-learning-and-domain-shift.md) | Noise, conditioning and held-out tests decide what a result means |
| Electrical or mechanical engineering | Modules [02](modules/02-thermodynamics-and-redox.md), [03](modules/03-transport-and-partitioning.md) and [05](modules/05-ionic-liquids-and-materials.md) | The film, not the circuit, sets speed and sensitivity |

The [glossary](glossary.md) defines every term once. The [mathematics reference](math-reference.md) lists every equation with its assumptions.

## Choose a route

| Route | You need | You do |
| --- | --- | --- |
| [Bench build](build-ladder.md) | A bench, a potentiostat, about a semester | Every stage in hardware |
| [ODK](odk.md) | A ready-made kit, the Scentience Olfactory Development Kit; a computer with Bluetooth | Stages B5 to B9 on your own recordings; B1 to B4 on synthetic data |
| Data only | A laptop | Every stage on its synthetic dataset |

All three read the same twenty [modules](modules/index.md) and do the same eleven [labs](labs/index.md). The [course plan](curriculum.md) schedules each route. Then start with [what you will build](the-device.md).
