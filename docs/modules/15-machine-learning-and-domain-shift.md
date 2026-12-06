---
layout: course
title: "Machine learning and domain shift"
section: modules
kicker: "Module 15 · Part 4: signals to meaning"
meta: "Graduate · about 4 hours · needs Modules 11, 13 and 14"
math: true
description: "Learn to split sensor data so that the test matches the claim, recognise drift as a change in the input distribution, restore a model with a few transfer standards, and decide when a…"
---

**After this module you can** split sensor data so that the test matches the claim, recognise drift as a change in the input distribution, restore a model with a few transfer standards, and decide when a classifier should answer "unknown".

> **Path A · Scentience ODK (recommended)**
>
> At [O4](../odk-track.md#o4), record the same planned conditions across sessions and days. Train preprocessing and a simple model on whole training sessions, then score a later held-out session. Compare with a random row split to expose leakage. Record firmware, app or SDK version and channel availability: an update can change the input representation. Evaluate the labels you established experimentally, and include an unknown condition where practical.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B8](../build/b8-four-element-array.md) passes only on a day the model has not seen; make it a later day. It randomises the order of vapours within each day and opens and closes the day with a reference step, which is its transfer standard. If that correction is not enough, add one standard of each vapour at the start of the day, the stage's second variant. The stage's classifier has no "unknown" class: with four features, add one at $$D^2 = 13.3$$ and report coverage. [Lab 06](../labs/06-drift-and-validation.md) practises the splits.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Count experiments, not rows

A classifier can learn the circumstances of an experiment instead of its chemistry. If one vapour was measured on Monday and another on Friday, it can learn the day.

One exposure cut into 100 windows is one experiment, not 100: the windows share the dose, the film's state and the day. With 20 such exposures, a random split of rows, 1,600 to train and 400 to test, puts every exposure on both sides. A grouped split trains on 16 whole exposures and tests on four.

What you hold out decides what the test asks.

| Hold out whole | The test asks whether the model works on |
| --- | --- |
| Windows | Nothing new: each exposure is on both sides |
| Exposures | A new exposure on a day already seen |
| Days | A new day: fresh standards, different humidity, an older film |
| Cartridges | A new film and chip |
| Lots | A new bottle of liquid or batch of electrodes |

Hold out the largest unit that will be new in use.

[![Bar chart of accuracy for a linear model and a nearest-neighbour model under four ways of holding data out, falling from near 100 percent to about 75 percent.](../assets/figures/m15-split-accuracy.svg)](../assets/figures/m15-split-accuracy.svg)

*Synthetic data: a four-element array, three classes, ten days, with sensitivities that fall from day to day. The nearest-neighbour model scores 100 % on random windows because it has memorised their siblings.*

Two things stand out. The model that memorises gains most from a leaky split. And holding out a day in the middle of the record is easier than predicting forward, because the model has seen days on both sides. Test on days after the last training day.

The same rule applies inside the pipeline. Fit every scaling constant, feature choice and threshold on the training groups only, and keep one test set that you use once.

## Drift is a change in the input distribution

Training assumes that the data met in use are drawn like the training data. [Moreno-Torres et al. (2012)](https://doi.org/10.1016/j.patcog.2011.06.019) name three ways this fails.

| Shift | What changes | In a sensor |
| --- | --- | --- |
| Covariate | Which inputs occur, $$p(\mathbf x)$$ | A concentration range not in the training set |
| Prior | How often each class occurs, $$p(y)$$ | A vapour rarer in use than in the lab |
| Concept | What a class looks like, $$p(\mathbf x \mid y)$$ | The film ages: same vapour, different response |

Sensor drift is the third. Water uptake, ageing and electrode fouling change sensitivity, baseline and time constant, so each class moves through feature space while the boundaries stay where training put them.

[![Left: class clusters on day 1, day 6 and day 10 moving across fixed decision boundaries. Right: accuracy by day for a frozen model and for one corrected with daily standards.](../assets/figures/m15-cluster-drift.svg)](../assets/figures/m15-cluster-drift.svg)

*Synthetic data. Axes are in within-class standard deviations. The frozen model falls from 99 % on day 1 to 61 % on day 10.*

The standard public test of this is a [metal-oxide dataset](https://doi.org/10.24432/C5RP6W): 16 sensors, six gases, 13,910 measurements in ten batches spanning 36 months, each reduced to two steady-state and six transient features per sensor ([Module 14](14-signal-processing-and-features.md)). [Vergara et al. (2012)](https://doi.org/10.1016/j.snb.2012.01.074) released it to test drift compensation by an ensemble of classifiers. It teaches method. It says nothing about ionic-liquid films.

## Calibration transfer

Retraining needs a new labelled campaign. Transfer needs a few standards. Measure the same standard on the reference days and on day $$d$$, and rescale each element $$j$$:

$$ \hat g_j(d) = \frac{s_j(d)}{s_j(\mathrm{ref})}, \qquad x_j' = \frac{x_j}{\hat g_j(d)} $$

In the figure above, four ethanol standards at the start of each day hold accuracy between 91 % and 95 % through day 10.

That works because the synthetic drift scales every vapour alike on a given element. A real film need not, so check with a second standard. The general form, direct standardisation, fits a matrix that maps new responses onto reference responses; it is determined only with at least as many standards as features ([Wang et al. 1991](https://doi.org/10.1021/ac00023a016); for sensor arrays, [Fonollosa et al. 2016](https://doi.org/10.1016/j.snb.2016.05.089)).

A blank is not a transfer standard. It corrects an offset and leaves the slope wrong. Nor are the model's own predictions: updating on them reinforces its errors.

**Continual learning.** [France & Daescu (2026)](https://arxiv.org/abs/2605.25170) propose grow–prune–freeze adaptation for olfactory navigation in a workshop contribution. Evaluate adaptation and retention separately: compare with a frozen policy on the new environment, then revisit old environments to measure forgetting. State exactly when new observations or labels become available.

## Unknown inputs and abstention

A model trained on three classes will label anything as one of them. Give it two ways to decline. With class means $$\boldsymbol\mu_k$$ and a pooled covariance $$\Sigma$$, the squared distance of a feature vector to class $$k$$ is

$$ D_k^2(\mathbf x) = (\mathbf x - \boldsymbol\mu_k)^{\top}\,\Sigma^{-1}\,(\mathbf x - \boldsymbol\mu_k) $$

- **Unfamiliar.** Abstain when the smallest $$D_k^2$$ exceeds the 99 % point of a chi-squared distribution: 13.3 for four features. For Gaussian classes this rejects 1 % of genuine members.
- **Ambiguous.** Abstain when the gap between the two smallest $$D_k^2$$ is small. A gap of 4 means odds of $$e^2 \approx 7$$ to 1.

[![Left: histograms of distance to the nearest class for familiar, drifted and unknown inputs with the abstention limit. Right: accuracy on answered exposures against coverage for two rules.](../assets/figures/m15-abstention.svg)](../assets/figures/m15-abstention.svg)

*Synthetic data. Without the distance rule, every isopropanol exposure would have been reported as ethanol.*

The distance rule catches the unknown vapour: 96 % rejected. It does not catch drift. On days 8 to 10 it rejects 28 % of exposures while 34 % are misclassified, because drift carries a cluster toward another class's mean. Abstention is a safety net, not a drift correction.

Always report coverage with accuracy ([Chow 1970](https://doi.org/10.1109/TIT.1970.1054406)). On days 4 to 10 the frozen model is 78 % right when it answers everything and 90 % right when the gap rule lets it answer 60 %.

Robots meet unknowns routinely. For emergency response, where the gases cannot be listed in advance, the Lilienthal group learns classes online without labels ([Fan et al. 2019](https://doi.org/10.3390/s19030685)) and detects "something new" with one-class models trained on clean air alone ([Fan et al. 2022](https://doi.org/10.3389/fchem.2022.863838)).

> **Case study · Emergency response**
>
> After a fire or spill nobody can list the gases in advance. A classifier trained on known gases will name a stranger as a friend unless it is allowed to say "unknown". [Read the case](../applications.md#emergency-response): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

**Two kinds of label.** A chemical label, such as ethanol at 40 ppm, can be checked against a reference instrument. A perceptual label, such as "fruity", can be checked only against people and carries their disagreement. Pretrained olfaction–vision–language embeddings such as [COLIP](https://huggingface.co/kordelfrance/Olfaction-Vision-Language-Embeddings) are useful features for both kinds. They are also one more thing that shifts between domains, so score them on held-out sessions like any other feature ([Module 18](18-human-machine-alignment.md#models-built-to-bridge-the-two)).

## Benchmark hygiene

A second public dataset shows how a benchmark fails: [72 metal-oxide sensors in a wind tunnel](https://doi.org/10.24432/C5JP5N), ten gases, recorded over 16 months ([Vergara et al. 2013](https://doi.org/10.1016/j.snb.2013.05.027)). [Dennler et al. (2022)](https://doi.org/10.1016/j.snb.2022.131668) read the time stamps and found that the gases were recorded in clusters in time. The sensor response *before* the gas was released often sufficed to predict which gas would come. Subtracting that offset did not remove the leak. On a subset with little drift, accuracy was substantially lower.

[![Whole recording groups are separated into training, validation and test sets; preprocessing is fitted on training data only.](../assets/figures/m15-grouped-evaluation.svg)](../assets/figures/m15-grouped-evaluation.svg)

*Keep recording groups intact and fit preprocessing on training data before evaluating held-out groups.*

Five rules follow.

1. Randomise the order of classes within every session, and record time stamps.
2. Split by the largest unit that is new in use, and say which.
3. Run a null model that sees only the time stamp or the pre-stimulus baseline. If it beats chance, the benchmark leaks.
4. Report the number of independent test groups and an interval, not the number of rows.
5. Say what any adaptive method was allowed to see: future inputs, future labels, or neither.


> **Variants**
>
> - **Remove the drift subspace.** Orthogonal signal correction strips variance unrelated to the labels, drift included ([Padilla et al. 2010](https://doi.org/10.1016/j.chemolab.2009.10.002)).
> - **Calibrated probabilities.** A network's confidence is not a probability until it is checked on held-out data ([Guo et al. 2017](https://proceedings.mlr.press/v70/guo17a.html)), and the check does not reach beyond the training distribution.
> - **Neuromorphic classifiers.** A neuromorphic olfactory circuit learns odours online ([Imam & Cleland 2020](https://doi.org/10.1038/s42256-020-0159-4)). A replication found its test data drifting and non-randomised, and matched the result with a hash table ([Dennler et al. 2024](https://doi.org/10.1038/s42256-024-00952-1)).
{: .variants-box}

> **How to read a claim**
>
> Six questions for any classification result. What was held out: rows, exposures, days or devices? Were the classes presented in random order over time? What does a model score from the time stamp or the baseline alone? Was any scaling or selection fitted on test data? How many independent test groups were there? What did the model do with an input it had never seen?
{: .claim-box}

## Check yourself

1. Twenty exposures give 100 windows each. A random split scores 99 % on 400 test windows. A grouped split tests four whole exposures and gets all four right. What can you claim?

   <details markdown="1"><summary>Answer</summary>

   The 99 % measures recall of exposures already seen. The grouped test has four independent trials. Four out of four is compatible, at 95 % confidence, with a true accuracy as low as $$0.05^{1/4} = 47$$ %. Report "4 of 4 exposures" and collect more.
   </details>

2. An oxygen calibration reads $$i = 1.3\,c + b$$, in µA with $$c$$ in percent, as in stage B3. A month later the slope has fallen to 1.0. You re-zero on a blank and keep the old slope. What does the instrument report at 10 % oxygen, and what fixes it?

   <details markdown="1"><summary>Answer</summary>

   The blank removes $$b$$. The remaining 10 µA divided by 1.3 gives 7.7 %: 23 % low. One standard of known concentration restores the slope if the response is still linear; a second checks that.
   </details>

3. A classifier sees 100 exposures, abstains on 10 and gets 80 of the rest right. Give the coverage, the accuracy on answered cases and the fraction of all cases answered correctly. Why report all three?

   <details markdown="1"><summary>Answer</summary>

   90 %, $$80/90 = 89$$ % and 80 %. The 89 % alone hides ten refusals. If all ten came from one humid day, the instrument does not work on humid days.
   </details>

> **Key papers**
>
> - Vergara, Vembu, Ayhan, Ryan, Homer & Huerta (2012), [Chemical gas sensor drift compensation using classifier ensembles](https://doi.org/10.1016/j.snb.2012.01.074), *Sens. Actuators B* 166–167, 320–329.
> - Dennler, Rastogi, Fonollosa, van Schaik & Schmuker (2022), [Drift in a popular metal oxide sensor dataset reveals limitations for gas classification benchmarks](https://doi.org/10.1016/j.snb.2022.131668), *Sens. Actuators B* 361, 131668.
> - Fonollosa, Fernández, Gutiérrez-Gálvez, Huerta & Marco (2016), [Calibration transfer and drift counteraction in chemical sensor arrays using direct standardization](https://doi.org/10.1016/j.snb.2016.05.089), *Sens. Actuators B* 236, 1044–1053.
> - Moreno-Torres, Raeder, Alaiz-Rodríguez, Chawla & Herrera (2012), [A unifying view on dataset shift in classification](https://doi.org/10.1016/j.patcog.2011.06.019), *Pattern Recognit.* 45, 521–530.
> - Chow (1970), [On optimum recognition error and reject tradeoff](https://doi.org/10.1109/TIT.1970.1054406), *IEEE Trans. Inf. Theory* 16, 41–46.
> - Fan, Schaffernicht & Lilienthal (2022), [Ensemble learning-based approach for gas detection using an electronic nose in robotic applications](https://doi.org/10.3389/fchem.2022.863838), *Front. Chem.* 10, 863838.
> - France & Daescu (2026), [Grow-Prune-Freeze Networks: Adaptive & Continual Learning Technique for Olfactory Navigation](https://arxiv.org/abs/2605.25170), Accepted RLC 2026 Reinforcement Learning in Big Worlds Workshop poster, per the arXiv record.
{: .key-papers}
