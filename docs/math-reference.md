---
layout: course
title: "Mathematics reference"
kicker: "Study tools · Every equation the course relies on"
meta: "Grouped by part · each with its symbols, its assumptions and the module that derives it"
math: true
description: "Look an equation up here; learn it in the module named beside it. Numbers in the notes belong to the reference build."
---

Look an equation up here; learn it in the module named beside it. Numbers in the notes belong to the [reference build](the-device.md). Results used in one place only, such as contact resistance and film creep, stay in [Module 09](modules/09-sample-storage-and-modularity.md).

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Symbols and constants
{: #symbols}

| Symbol | Meaning | Unit |
| --- | --- | --- |
| $$x$$, $$p$$, $$P$$ | Amount fraction; partial and total pressure | 1 (%, ppm); Pa |
| $$c$$, $$c_g$$ | Amount concentration; in the gas | mol/m³ |
| $$T$$ | Temperature | K, or °C where stated |
| $$D$$, $$K$$ | Diffusion coefficient; film-to-gas partition coefficient | m²/s; 1 |
| $$L$$, $$A$$ | Film thickness; electrode area | m; m² |
| $$E$$, $$\eta$$ | Electrode potential against a stated reference; overpotential | V |
| $$i$$, $$j$$ | Current; current density. In impedance, $$j = \sqrt{-1}$$ | A; A/m² |
| $$n$$ | Electrons per molecule | 1 |
| $$\kappa$$ | Conductivity. In [Part 4](#part-4), the condition number | S/m; 1 |
| $$Q$$ | Volume flow. In impedance, the constant-phase magnitude | m³/s; S·s<sup>α</sup> |
| $$\tau$$, $$t_{90}$$ | Time constant; time to 90 % after a step | s |
| $$u$$, $$\sigma$$ | Standard uncertainty; standard deviation | as the quantity |

Constants: $$R = 8.314$$ J/(mol·K), $$F = 96\,485$$ C/mol, $$k_B = 1.381\times10^{-23}$$ J/K, $$q = 1.602\times10^{-19}$$ C. At 25 °C, $$RT/F = 25.69$$ mV, and a mole of ideal gas at 101.325 kPa fills 24.5 L.

## Part 1 · Foundations
{: #part-1}

| Result | Equation | Notes | Module |
| --- | --- | --- | --- |
| Gas amounts | $$p = xP,\quad c = \dfrac{xP}{RT},\quad \rho = cM$$ | Ideal gas; $$M$$ molar mass. 1 ppm at 25 °C and 101.325 kPa is $$4.09\times10^{-5}$$ mol/m³ | [01](modules/01-molecules-and-measurement.md) |
| Dry basis | $$x_\mathrm{dry} = \dfrac{x_\mathrm{wet}}{1 - x_\mathrm{water}}$$ | Water removed from the denominator | [01](modules/01-molecules-and-measurement.md) |
| Nernst | $$E_\mathrm{eq} = E^{\circ\prime} + \dfrac{RT}{nF}\ln\dfrac{a_\mathrm{Ox}}{a_\mathrm{Red}}$$ | Equilibrium; activities $$a$$; formal potential $$E^{\circ\prime}$$ for one liquid. $$59.16/n$$ mV per decade at 25 °C | [02](modules/02-thermodynamics-and-redox.md) |
| Butler–Volmer | $$j = j_0\left[e^{\alpha_a F\eta/RT} - e^{-\alpha_c F\eta/RT}\right]$$ | One-electron step, no transport limit; exchange current density $$j_0$$; $$\eta = E - E_\mathrm{eq}$$ | [02](modules/02-thermodynamics-and-redox.md) |
| Wave shape | $$\dfrac{i}{i_\mathrm{ss}} = \dfrac{1}{1 + e^{F(E - E_{1/2})/RT}}$$ | Fast one-electron reduction with a transport-limited plateau | [02](modules/02-thermodynamics-and-redox.md) |
| Fick's laws | $$J = -D\,\dfrac{\partial c}{\partial x},\quad \dfrac{\partial c}{\partial t} = D\,\dfrac{\partial^2 c}{\partial x^2}$$ | Flux $$J$$ in mol/(m²·s); constant $$D$$; no flow, no field | [03](modules/03-transport-and-partitioning.md) |
| Diffusion time | $$t \sim \dfrac{L^2}{D}$$ | Order of magnitude only | [03](modules/03-transport-and-partitioning.md) |
| Response time | $$t_{90} = 0.30\,\dfrac{L^2}{D}$$ by amperometry; $$1.03\,\dfrac{L^2}{D}$$ by impedance | Step in the gas above a uniform film. Consuming electrode against no flux at the gold | [03](modules/03-transport-and-partitioning.md) |
| Henry's law | $$c_\mathrm{liquid} = H^{cp}p,\quad K = H^{cp}RT$$ | Equilibrium; $$H^{cp}$$ in mol/(m³·Pa). Oxygen in [EMIM][NTf₂]: $$K = 0.095$$ | [03](modules/03-transport-and-partitioning.md) |
| Cottrell | $$i(t) = nFAc\sqrt{\dfrac{D}{\pi t}}$$ | Potential step; valid until $$t^{*} = L^2/\pi D$$ | [03](modules/03-transport-and-partitioning.md), [06](modules/06-electrochemical-methods.md) |
| Steady current | $$i_\mathrm{ss} = \dfrac{nFADKc_g}{L}$$ | On the plateau; gas supply keeps up. 27 µA for oxygen in air | [03](modules/03-transport-and-partitioning.md) |

[![Six small charts of curves from this page: the wave shape, the Cottrell decay, the step response of a mixing volume, the chance of being on the wrong side of a cut point, the Gaussian kernel weight and the Allan deviation.](assets/figures/math-curve-gallery.svg)](assets/figures/math-curve-gallery.svg)

*Calculated from the equations in the tables; the Allan deviation uses the values of [Problem 24](assessments/problem-set.md#part-5). Six shapes to recognise on sight: a wave, a square-root decay, a rise to a plateau, a tail probability, a bell and a valley.*

## Part 2 · The sensing element
{: #part-2}

| Result | Equation | Notes | Module |
| --- | --- | --- | --- |
| Charging current | $$C = \dfrac{dQ}{dE},\quad i_c = C\,v$$ | Charge $$Q$$ on the metal; sweep rate $$v$$ in V/s | [04](modules/04-electrode-interfaces.md) |
| Film resistance | $$R_\mathrm{film} = \dfrac{K_\mathrm{cell}}{\kappa},\quad K_\mathrm{cell} = R_\mathrm{KCl}\,\kappa_\mathrm{KCl}$$ | Cell constant in m⁻¹, measured with a standard. $$8.16/0.91 = 9.0$$ Ω | [04](modules/04-electrode-interfaces.md) |
| Cell constant from geometry | $$K_\mathrm{cell} = \dfrac{1}{(N-1)\ell}\cdot\dfrac{2K(k)}{K(\sqrt{1-k^2})},\quad k = \cos\!\left(\dfrac{\pi}{2}\dfrac{w}{s+w}\right)$$ | $$N$$ fingers of length $$\ell$$, width $$w$$, gap $$s$$; $$K(k)$$ the complete elliptic integral. Liquid deeper than one pitch | [04](modules/04-electrode-interfaces.md) |
| Film thickness | $$L = \dfrac{V}{A}$$ | Uniform film. 1 µL on 37 mm² is 27 µm | [05](modules/05-ionic-liquids-and-materials.md) |
| Vapour held | $$n_\mathrm{film} = K c_g A L$$ | Amount in mol, at equilibrium | [05](modules/05-ionic-liquids-and-materials.md) |
| Peak in a deep liquid | $$i_p = 0.4463\,nFAc\sqrt{\dfrac{nFvD}{RT}}$$ | Fast couple; film much thicker than the depleted layer | [06](modules/06-electrochemical-methods.md) |
| Impedance | $$Z_R = R,\quad Z_C = \dfrac{1}{j\omega C},\quad \omega = 2\pi f$$ | About 10 mV amplitude; cell steady and linear | [06](modules/06-electrochemical-methods.md) |
| Constant-phase element | $$Z = R_s + \dfrac{1}{Q\,(j\omega)^{\alpha}}$$ | A capacitor when $$\alpha = 1$$; otherwise $$Q$$ is not a capacitance | [06](modules/06-electrochemical-methods.md) |

## Part 3 · The instrument
{: #part-3}

| Result | Equation | Notes | Module |
| --- | --- | --- | --- |
| Tube flow | $$u = \dfrac{Q}{A},\quad \mathrm{Re} = \dfrac{\rho u d}{\mu}$$ | Bore $$d$$, density $$\rho$$, viscosity $$\mu$$. Laminar below about 2,000 | [07](modules/07-sampling-and-fluidics.md) |
| Pressure drop | $$\Delta p = \dfrac{128\,\mu L Q}{\pi d^4}$$ | Steady laminar flow in a round tube of length $$L$$ | [07](modules/07-sampling-and-fluidics.md) |
| Mixing volume | $$V\dfrac{dc}{dt} = Q(c_\mathrm{in} - c),\quad \tau = \dfrac{V}{Q},\quad t_{90} = 2.3\,\tau$$ | Well stirred. A tube is the other limit: a pure delay $$V/Q$$ | [07](modules/07-sampling-and-fluidics.md) |
| Saturation pressure | $$p_\mathrm{sat} = 610.94\,\exp\!\left(\dfrac{17.625\,T}{T + 243.04}\right)\ \mathrm{Pa}$$ | Magnus form over liquid water; $$T$$ in °C. $$\mathrm{RH} = p_w/p_\mathrm{sat}$$ | [08](modules/08-humidity-filtration-and-conditioning.md) |
| Dew point | $$T_d = \dfrac{243.04\,x}{17.625 - x},\quad x = \ln\dfrac{p_w}{610.94\ \mathrm{Pa}}$$ | The same form inverted; $$T_d$$ in °C | [08](modules/08-humidity-filtration-and-conditioning.md) |
| Stored sample | $$c(t) = c_0 e^{-kt} + \dfrac{b}{k}\left(1 - e^{-kt}\right)$$ | First-order loss $$k$$; steady release $$b$$ from the wall | [09](modules/09-sample-storage-and-modularity.md) |
| Transimpedance | $$V_\mathrm{out} = V_\mathrm{mid} - iR_f$$ | Ideal amplifier, inside its output swing | [10](modules/10-electronics-and-embedded-systems.md) |
| Thermal and shot noise | $$i_n = \sqrt{\dfrac{4k_BTB}{R_f}},\quad i_n = \sqrt{2qiB}$$ | RMS current in bandwidth $$B$$ (Hz); $$T$$ in K. Independent terms add in quadrature | [10](modules/10-electronics-and-embedded-systems.md) |
| Averaging window | $$\left\lvert\dfrac{\sin \pi fT}{\pi fT}\right\rvert$$ | Gain at frequency $$f$$ for a window $$T$$; noise bandwidth $$1/2T$$ | [10](modules/10-electronics-and-embedded-systems.md) |
| Calibration | $$y = b + s\,c,\quad \hat c = \dfrac{y_0 - b}{s}$$ | Linear range only; check the residuals | [11](modules/11-calibration-and-uncertainty.md) |
| Uncertainty of $$\hat c$$ | $$u(\hat c) = \dfrac{s_y}{s}\sqrt{\dfrac{1}{m} + \dfrac{1}{n} + \dfrac{(\hat c - \bar c)^2}{\sum_i (c_i - \bar c)^2}}$$ | $$m$$ readings of the unknown, $$n$$ calibration points, residual scatter $$s_y$$ | [11](modules/11-calibration-and-uncertainty.md) |
| Detection | $$L_C = 1.645\,\sigma_0,\quad L_D = 3.29\,\sigma_0$$ | Normal blanks of constant $$\sigma_0$$; 5 % false positives and misses. Divide by $$s$$ for concentration | [11](modules/11-calibration-and-uncertainty.md) |
| Detection from $$n$$ blanks | $$y_C = \bar y_B + t_{0.95,\,n-1}\,s_B\sqrt{1 + \tfrac{1}{n}},\quad c_D \approx \dfrac{2(y_C - \bar y_B)}{s}$$ | With 20 blanks $$t = 1.729$$ and $$c_D = 3.5\,s_B/s$$ | [11](modules/11-calibration-and-uncertainty.md) |
| Propagation | $$u_f^2 = \sum_i \left(\dfrac{\partial f}{\partial x_i}\right)^2 u_i^2$$ | Independent inputs, small errors. For a product, relative uncertainties add in quadrature ([JCGM 100](https://doi.org/10.59161/JCGM100-2008E)) | [11](modules/11-calibration-and-uncertainty.md), [20](modules/20-system-design-and-evidence.md) |

[![A chain of six quantities from amount fraction to reported value, with the name of the equation that makes each step: gas amounts, Henry's law, steady current, transimpedance and calibration, and beneath them the rows that limit each step.](assets/figures/math-chain.svg)](assets/figures/math-chain.svg)

*Where the rows of Parts 1 and 3 sit along the instrument. Five equations carry an amount in the gas to a reported number; the rows beneath say how fast, how noisy and how uncertain each step is.*

## Part 4 · Signals to meaning
{: #part-4}

| Result | Equation | Notes | Module |
| --- | --- | --- | --- |
| Wrong side of a cut point | $$P = \Phi\!\left(-\dfrac{\lvert x - c\rvert}{u}\right)$$ | Normal error; $$\Phi$$ the standard normal distribution function | [12](modules/12-breath-sensing-and-clinical-evidence.md) |
| Predictive value | $$\mathrm{PPV} = \dfrac{\mathrm{sens}\cdot\pi}{\mathrm{sens}\cdot\pi + (1 - \mathrm{spec})(1 - \pi)}$$ | Prevalence $$\pi$$; sensitivity and specificity must transfer to the population | [12](modules/12-breath-sensing-and-clinical-evidence.md) |
| Array model | $$\mathbf y = S\mathbf c + \boldsymbol\varepsilon,\quad \hat{\mathbf c} = (S^\mathsf{T}S)^{-1}S^\mathsf{T}\mathbf y$$ | Linear about clean air; $$S$$ of full column rank; independent noise | [13](modules/13-arrays-and-selectivity.md) |
| Condition number | $$\kappa = \dfrac{s_1}{s_p},\quad \operatorname{Cov}(\hat{\mathbf c}) = \sigma_y^2 (S^\mathsf{T}S)^{-1}$$ | Singular values $$s_1 \ge \dots \ge s_p$$. Depends on units: scale columns first | [13](modules/13-arrays-and-selectivity.md) |
| Mean of correlated elements | $$\operatorname{Var}(\bar y) = \sigma^2\,\dfrac{1 + (n-1)\rho}{n}$$ | Equal variances, pairwise correlation $$\rho$$ | [13](modules/13-arrays-and-selectivity.md) |
| Film as a lag | $$\tau\dfrac{dy}{dt} + y = G\,c(t - t_d),\quad \tau = \dfrac{4L^2}{\pi^2 D},\quad t_d \approx 0.10\,\dfrac{L^2}{D}$$ | Slowest diffusion mode, no flux at the gold; slope $$G$$ | [14](modules/14-signal-processing-and-features.md) |
| Exponential average | $$z_k = z_{k-1} + \alpha(x_k - z_{k-1}),\quad \alpha = 1 - e^{-\Delta t/\tau_f}$$ | Causal; delays by about $$\tau_f$$ | [14](modules/14-signal-processing-and-features.md) |
| Undoing the lag | $$\hat c = \dfrac{1}{G}\left(y + \tau\dfrac{dy}{dt}\right)$$ | Needs the true $$\tau$$; multiplies noise by about $$\tau/\tau_f$$ | [14](modules/14-signal-processing-and-features.md) |
| Calibration transfer | $$x_j' = x_j\,\dfrac{s_j(\mathrm{ref})}{s_j(d)}$$ | One standard on day $$d$$; response still linear | [15](modules/15-machine-learning-and-domain-shift.md) |
| Distance to a class | $$D_k^2 = (\mathbf x - \boldsymbol\mu_k)^{\top}\Sigma^{-1}(\mathbf x - \boldsymbol\mu_k)$$ | Gaussian classes, pooled covariance. Abstain above 13.3 for four features | [15](modules/15-machine-learning-and-domain-shift.md) |

> **Did you know?**
>
> [![Two circles of thirty dots each, drawn in different colours and joined by an approximately-equals sign: two mixtures with no shared component that smell alike.](assets/figures/fact-olfactory-white.svg){: .fact-art}](assets/figures/fact-olfactory-white.svg)
>
> Mixtures of about 30 odorants of equal intensity that span odour space smell alike, even when they share no component: an "olfactory white", by analogy with white light and white noise. The array model above has a similar blind spot: when its columns are not independent, different mixtures give the same readings.
>
> Source: [Weiss et al. 2012](https://doi.org/10.1073/pnas.1208110109), *PNAS*.
> {: .fact-source}
{: .fact-box}

## Part 5 · Olfaction for robots
{: #part-5}

| Result | Equation | Notes | Module |
| --- | --- | --- | --- |
| Averaging in a plume | $$\dfrac{\sigma}{\mu} = \sqrt{\dfrac{2}{rT}}$$ | Whiffs at random, rate $$r$$, exponential sizes, averaged over $$T$$ | [16](modules/16-olfaction-and-active-sampling.md) |
| Film bandwidth | $$H(f) = \dfrac{1}{\cosh\sqrt{j\,2\pi f L^2/D}},\quad f_c = 0.39\,\dfrac{D}{L^2}$$ | Film that does not consume the vapour; $$f_c$$ the half-power corner | [16](modules/16-olfaction-and-active-sampling.md) |
| Smear | $$d = v\,\tau$$ | Robot speed $$v$$; sensor response time $$\tau$$ | [17](modules/17-navigation-by-scent.md) |
| Kernel DM+V | $$w_{ik} = e^{-\lVert \mathbf x_i - \mathbf x_k\rVert^2/2\sigma^2},\quad \Omega_k = \sum_i w_{ik},\quad \alpha_k = 1 - e^{-\Omega_k^2/\sigma_\Omega^2}$$ | Readings $$r_i$$ at $$\mathbf x_i$$; cell $$k$$; kernel width $$\sigma$$; confidence $$\alpha_k$$ | [17](modules/17-navigation-by-scent.md) |
| Map value | $$\hat r_k = \alpha_k\,\dfrac{\sum_i w_{ik}r_i}{\Omega_k} + (1 - \alpha_k)\,\bar r$$ | Falls back to the overall mean $$\bar r$$ where data are sparse | [17](modules/17-navigation-by-scent.md) |
| Infotaxis | $$\overline{\Delta S}(\mathbf r \to \mathbf r_j) = P(\mathbf r_j)[-S] + [1 - P(\mathbf r_j)]\sum_k \rho_k(\mathbf r_j)\,\Delta S_k$$ | Entropy $$S = -\sum P\ln P$$ of the source belief; $$k$$ hits with probability $$\rho_k$$ | [17](modules/17-navigation-by-scent.md) |
| Panel ceiling | $$r_n = \sqrt{\dfrac{n\rho}{1 + (n-1)\rho}}$$ | $$n$$ raters who correlate pairwise at $$\rho$$ | [18](modules/18-human-machine-alignment.md) |
| Representational similarity | $$D_{ij} = \lVert \mathbf x_i - \mathbf x_j\rVert,\quad \rho_{SH} = 1 - \dfrac{6\sum_k d_k^2}{N(N^2 - 1)}$$ | Spearman correlation over the $$N = m(m-1)/2$$ pairs; $$d_k$$ the rank differences; no ties. Test by relabelling stimuli | [18](modules/18-human-machine-alignment.md) |
| Reliability and ceiling | $$R = \dfrac{2r_{hh}}{1 + r_{hh}},\quad \rho_\mathrm{max} = \sqrt{R_S R_H}$$ | Split-half correlation $$r_{hh}$$ on each side | [18](modules/18-human-machine-alignment.md) |
| Bayes' rule on a grid | $$b_t(k) = \dfrac{P(z_t \mid k)\,b_{t-1}(k)}{\sum_j P(z_t \mid j)\,b_{t-1}(j)}$$ | Belief $$b$$ over cells $$k$$; readings independent given the source | [19](modules/19-multimodal-fusion.md) |
| Camera prior | $$b_0(k) = \dfrac{\epsilon}{N} + (1 - \epsilon)\sum_o q_o\,[k = k_o]$$ | Object $$o$$ in cell $$k_o$$ with weight $$q_o$$; floor $$\epsilon$$ for unseen sources | [19](modules/19-multimodal-fusion.md) |
| Chance of a hit | $$P(z = 1 \mid k) = p_f + (p_0 - p_f)\,e^{-d/\lambda}\,e^{-c^2/2(\sigma_0 + \beta d)^2}$$ | Robot $$d > 0$$ downwind and $$c$$ to the side of cell $$k$$; otherwise $$p_f$$. A design model to fit at B9 | [19](modules/19-multimodal-fusion.md) |
| Error budget | $$u = \sqrt{u_1^2 + u_2^2 + \dots + u_m^2}$$ | Independent shares; shared causes add before squaring | [20](modules/20-system-design-and-evidence.md) |
| Allan deviation | $$\sigma(T) = \sqrt{\sigma_s^2\,\dfrac{\Delta t}{T} + \dfrac{(rT)^2}{2}}$$ | White noise $$\sigma_s$$ per sample every $$\Delta t$$, plus linear drift $$r$$ | [20](modules/20-system-design-and-evidence.md) |

## Three checks before you report a number

1. **Units.** Carry them through every step. A current comes out in amperes, a concentration in the unit you defined in [Module 01](modules/01-molecules-and-measurement.md).
2. **Limits.** Put in zero concentration, a very thin film, identical array elements. The answer should do what the physics does.
3. **Kind.** Say whether the number is an equilibrium value, a transient, a fitted parameter or a rate over a population.
