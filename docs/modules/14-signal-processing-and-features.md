---
layout: course
title: "Signal processing and features"
section: modules
kicker: "Module 14 · Part 4: signals to meaning"
meta: "Graduate · about 4 hours · needs Modules 05, 10 and 11"
math: true
description: "Learn to remove a drifting baseline, choose a causal filter and state the delay it adds, deconvolve a slow film response and say what that costs, and compute features that never use a…"
---

**After this module you can** remove a drifting baseline, choose a causal filter and state the delay it adds, deconvolve a slow film response and say what that costs, and compute features that never use a sample from the future.

> **Path A · Scentience ODK (recommended)**
>
> Use an original ODK export from [O1](../odk-track.md#o1) or the repeat sessions from [O3](../odk-track.md#o3). Retain timestamps and missing-data flags while comparing baseline subtraction and causal filters. Report the extra processing delay and check whether onsets survive. Keep the unmodified export so another reader can rerun every step; an arrival timestamp alone does not establish when molecules reached the sensor.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B2](../build/b2-electrode-and-film.md) measures $$t_{90}$$, and so $$\tau$$. The oxygen steps of [stage B3](../build/b3-choose-the-potential.md) carry a drift and a switch-on transient to practise on. [Stage B6](../build/b6-base-electronics.md) should log raw, time-stamped samples so that any filter can be re-run. [Stage B8](../build/b8-four-element-array.md) reduces each exposure to a few features per element. [Stage B9](../build/b9-two-units-on-a-mobile-base.md) compares onset times at two units: give both the same film and the same filter.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## The film is the first filter

By the time our software receives a signal, the film has already filtered it. Vapour must diffuse a distance $$L$$ to reach the gold. With the gas fixing the surface concentration and no flux through the base, the slowest diffusion mode decays as $$\exp(-\pi^2 D t/4L^2)$$. We can model the response as a short dead time followed by a first-order lag.

$$ \tau\,\frac{dy}{dt} + y = G\,c(t - t_d), \qquad \tau = \frac{4L^2}{\pi^2 D} \approx 0.41\,\frac{L^2}{D}, \qquad t_d \approx 0.10\,\frac{L^2}{D} $$

Here $$c$$ is the concentration at the film, $$y$$ the signal above baseline and $$G$$ the calibration slope ([Module 11](11-calibration-and-uncertainty.md)). A step reaches 90 % at $$t_d + \tau\ln 10 = 1.03\,L^2/D$$, the value [stage B2](../build/b2-electrode-and-film.md) tests.

| Film | $$L^2/D$$ | $$\tau$$ | $$t_d$$ | $$t_{90}$$ |
| --- | --- | --- | --- | --- |
| 1 µL, 27 µm | 2.4 s | 1.0 s | 0.24 s | 2.5 s |
| 5 µL, 135 µm | 61 s | 25 s | 5.9 s | 63 s |

Both rows take $$D = 3\times10^{-10}$$ m²/s, a design value to confirm at B2.

With $$\tau = 1$$ s the corner frequency $$1/(2\pi\tau)$$ is 0.16 Hz. A whiff lasting 0.3 s peaks at about a fifth of the response we would observe if the vapour remained there. The flow cell and amplifier introduce further lags in series ([Module 07](07-sampling-and-fluidics.md), [Module 10](10-electronics-and-embedded-systems.md)). Their delays add, and the slowest determines the tail.

The record is $$x(t) = b(t) + y(t) + n(t)$$: a baseline, the lagged response and noise.

## Baseline and drift

Even in the absence of the target, we observe a baseline due to charging current, the oxygen background of stage B3, and the film's water content. As these vary, so does the baseline, which is why we have to measure it.

| Baseline estimate | Samples it needs | Use |
| --- | --- | --- |
| Mean of a window just before the onset | Past | Short exposures |
| Line fitted to the blank before the onset, carried forward | Past | Steady drift |
| Line through the blanks before and after | Future | Offline calibration only |

[![A synthetic exposure: signal on a drifting baseline, with the fitted baseline, onset, 90 percent point and plateau marked, and the smoothed slope below.](../assets/figures/m14-response-features.svg)](../assets/figures/m14-response-features.svg)

*Synthetic data. A drift of 0.04 nA/s looks small, yet a baseline held through the exposure turns a 20 nA plateau into 21.1 nA.*

Express the response as a difference, $$r = x - b$$, when the signal adds to the baseline, as a current does. Use a ratio, $$q = (x - b)/b$$, when it scales with the baseline, as a film resistance does. A current can cross zero, so never take the ratio or logarithm of a raw current.

**Worked example.** $$x = 12.0$$ µA and $$b = 10.0$$ µA, with independent standard uncertainties of 0.2 and 0.1 µA. Then $$r = 2.0 \pm 0.22$$ µA. For $$q = 0.200$$,

$$ u_q^2 = \left(\frac{u_x}{b}\right)^2 + \left(\frac{x\,u_b}{b^2}\right)^2, \qquad u_q = 0.023 $$

which is 12 % of $$q$$. The baseline's uncertainty enters every feature built on it.

## Filtering without smearing onsets

A moving average of the last $$M$$ samples, taken at rate $$f_s$$, divides white noise by $$\sqrt{M}$$ and delays the signal by $$(M-1)/(2f_s)$$. An exponential average needs one stored number:

$$ z_k = z_{k-1} + \alpha\,(x_k - z_{k-1}), \qquad \alpha = 1 - e^{-\Delta t/\tau_f} $$

It delays by about $$\tau_f$$. With $$\alpha = 2/(M+1)$$ it leaves the same noise and adds the same delay as the $$M$$-sample average.

[![Left: a noisy step smoothed by causal averages of 5, 21 and 81 samples and by a centred average that rises early. Right: delay against remaining noise.](../assets/figures/m14-filter-tradeoff.svg)](../assets/figures/m14-filter-tradeoff.svg)

*Synthetic data. The centred average looks best and cannot be built: at each instant it uses two seconds that have not happened yet.*

- **Halving the noise costs four times the delay.** Averaging does nothing for drift; that is the baseline's job.
- **Filter delay adds to film delay.** At 20 Hz a 21-sample average adds 0.5 s to the film's 2.5 s. At 0.3 m/s that is another 0.15 m of smear ([Module 17](17-navigation-by-scent.md)).
- **Centred and forward–backward filters use the future.** Offline they are fine. In real time every output arrives half a window late; declare that latency.
- **Filter before you sample.** Interference at 60 Hz sampled at 50 Hz reappears at 10 Hz, and no digital filter removes it afterwards.

[![The windows of a causal and a centered smoother show which observations are available at the reporting time.](../assets/figures/m14-causal-and-centered.svg)](../assets/figures/m14-causal-and-centered.svg)

*Synthetic example: a centered 21-sample mean at 10 Hz uses one second of future data. [Plotted data](../assets/data/learning/m14-causal-and-centered.csv).*

## Undoing the film

Can we infer the concentration from this delayed response? Rearranging our first-order model gives

$$ \hat c(t) = \frac{1}{G}\left(y + \tau\,\frac{dy}{dt}\right) $$

Differentiating amplifies noise, so smooth first with a time constant $$\tau_f < \tau$$. The result behaves like a sensor with time constant $$\tau_f$$ and about $$\tau/\tau_f$$ times the noise.

[![Three stacked traces: eight short whiffs, the slow merged film output, and the deconvolved estimate showing all eight with more noise.](../assets/figures/m14-deconvolution.svg)](../assets/figures/m14-deconvolution.svg)

*Synthetic data. Here $$\tau = 1.0$$ s and $$\tau_f = 0.15$$ s: all eight whiffs return, with six times the noise.*

It cannot recover everything.

- **Noise.** What the film attenuated below the noise floor stays lost.
- **A wrong $$\tau$$.** Assume $$\tau'$$ when the truth is $$\tau$$ and a step comes out as $$1 + (\tau'/\tau - 1)\,e^{-t/\tau}$$: an overshoot if $$\tau'$$ is too long, a residual lag if too short. $$\tau$$ changes with the vapour, the temperature and the film, so measure it.
- **Dead time.** Nothing reaches the gold before $$t_d$$.
- **Saturation.** The model is linear; a saturated film is not.

On metal-oxide sensors, both a digital differentiator ([Burgués & Marco 2019](https://doi.org/10.1109/ACCESS.2019.2940936)) and an inverse model fitted from two sensors with different dynamics ([Martinez et al. 2019](https://doi.org/10.3390/s19184029)) recovered turbulent-plume signals close to those recorded by a fast photo-ionisation detector. How well this works with an ionic-liquid film remains to be measured.

## Transient and steady-state features

A feature is one number computed from one exposure.

| Feature | Definition | Ready after | Carries |
| --- | --- | --- | --- |
| Plateau | Mean of $$r$$ over a settled window | Several $$\tau$$ | Concentration |
| Peak slope | Largest smoothed $$dr/dt$$ | About $$t_d + \tau_f$$ | Concentration divided by $$\tau$$ |
| Onset time | First crossing of a slope threshold | About $$t_d + \tau_f$$ | Arrival time |
| Rise time | From 10 % to 90 % of the plateau | About $$2.2\,\tau$$ | $$D$$, hence which vapour |

To use a steady-state feature we have to assume that the concentration remains constant for several $$\tau$$. In a plume it rarely does. Transient features are available sooner, allowing [Muezzinoglu et al. (2009)](https://doi.org/10.1016/j.snb.2008.10.065) to accelerate classification with chemical sensors.

[![Top: the signal after a step in vapour, with the onset flagged at 0.4 s, the 90 percent point at 2.5 s and a settled window from about 5 s. Bottom: bars showing when onset time, peak slope, rise time and plateau are each ready.](../assets/figures/m14-feature-timeline.svg)](../assets/figures/m14-feature-timeline.svg)

*Calculated from the first-order model with the 27 µm film's values, $$\tau = 1.0$$ s and $$t_d = 0.24$$ s, and $$\tau_f = 0.15$$ s. The transient features are ready in 0.4 s; the plateau needs a stimulus that holds still for about five seconds.*

The slope also carries information about distance. [Schmuker et al. (2016)](https://doi.org/10.1016/j.snb.2016.05.098) counted "bouts", periods of large and consistent change in a metal-oxide signal. In a wind tunnel the bout rate predicted distance to the source largely independently of concentration, with computation simple enough for a microcontroller. We return to this result in [Module 16](16-olfaction-and-active-sampling.md).

A robot deciding where to move next can use only measurements it has already made. Four common offline practices violate this requirement of causality.

| Offline habit | What it takes from the future | Causal replacement |
| --- | --- | --- |
| Centred or forward–backward filter | Half a window | Trailing filter, delay declared |
| Normalising by the run's maximum | A peak not yet seen | Normalise by baseline or by calibration |
| Detrending the whole trace | Its end | Baseline tracked up to the last blank |
| Scaling with whole-dataset statistics | The test data | Constants fitted on training data only ([Module 15](15-machine-learning-and-domain-shift.md)) |


> **Variants**
>
> - **Kalman filter.** Baseline, lag and noise in one state-space model. [Drix & Schmuker (2021)](https://doi.org/10.1021/acssensors.0c02006) used one to time odour onsets on a pair of metal-oxide sensors precisely enough to estimate source direction.
> - **Local polynomial slope.** A Savitzky–Golay filter fits a polynomial to each window and differentiates it ([Savitzky & Golay 1964](https://doi.org/10.1021/ac60214a047)). Library versions are centred.
> - **A thinner film.** $$\tau \propto L^2$$: half the thickness gives the speed of a fourfold deconvolution without the noise.
{: .variants-box}

> **How to read a claim**
>
> Five questions for any reported response time or feature. Is the time that of the sensor, the flow cell, or the whole chain including the filter? Was the filter causal? What were the sampling rate and the analogue bandwidth? Was the baseline taken only from before the exposure? Was a deconvolved signal checked against an independent fast reference?
{: .claim-box}

## Check yourself

1. A 21-sample moving average runs at 20 Hz on a robot moving at 0.3 m/s. Give the delay, the noise reduction and the distance travelled during the delay.

   <details markdown="1"><summary>Answer</summary>

   Delay $$(21-1)/(2\times20) = 0.5$$ s. Noise falls by $$\sqrt{21} = 4.6$$. The robot travels 0.15 m, on top of 0.75 m during the film's 2.5 s.
   </details>

2. You deconvolve with $$\tau' = 2$$ s, but for this vapour the film has $$\tau = 1$$ s. What does a step look like in the estimate?

   <details markdown="1"><summary>Answer</summary>

   $$\hat c = 1 + (2/1 - 1)\,e^{-t/\tau}$$. The estimate jumps to twice the true value and decays to it over about a second. Every whiff reads too strong at its onset.
   </details>

3. An offline detector smooths with a centred 2 s window and reports onsets 0.4 s before the raw signal crosses its threshold. What latency can you claim on the robot?

   <details markdown="1"><summary>Answer</summary>

   Not that one. The centred window uses 1 s of future samples, so in real time each output arrives 1 s late and the onset is flagged 0.6 s after the raw crossing. Re-run with a trailing filter and report its delay.
   </details>

> **Key papers**
>
> - Muezzinoglu, Vergara, Huerta, Rulkov, Rabinovich, Selverston & Abarbanel (2009), [Acceleration of chemo-sensory information processing using transient features](https://doi.org/10.1016/j.snb.2008.10.065), *Sens. Actuators B* 137, 507–512.
> - Marco & Gutierrez-Galvez (2012), [Signal and data processing for machine olfaction and chemical sensing: a review](https://doi.org/10.1109/JSEN.2012.2192920), *IEEE Sens. J.* 12, 3189–3214.
> - Schmuker, Bahr & Huerta (2016), [Exploiting plume structure to decode gas source distance using metal-oxide gas sensors](https://doi.org/10.1016/j.snb.2016.05.098), *Sens. Actuators B* 235, 636–646.
> - Martinez, Burgués & Marco (2019), [Fast measurements with MOX sensors: a least-squares approach to blind deconvolution](https://doi.org/10.3390/s19184029), *Sensors* 19, 4029.
> - Drix & Schmuker (2021), [Resolving fast gas transients with metal oxide sensors](https://doi.org/10.1021/acssensors.0c02006), *ACS Sens.* 6, 688–692.
{: .key-papers}
