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

If I measured one vapour on Monday and another on Friday, how would I know whether my classifier had learned to distinguish the vapours or the days of the week?

I can divide a single exposure into 100 windows without having conducted 100 experiments. The windows share the dose, the film's state and the day. With 20 exposures, randomly assigning 1,600 windows to training and 400 to testing almost certainly puts each exposure in both sets. A grouped split trains on 16 whole exposures and tests on four.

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

A model adept at memorising benefits most from leakage. Even withholding a day midway through the record gives it an advantage, since it has seen what happened both before and afterwards. To test its ability to predict ahead, use days following the last training day.

The same rule applies inside the pipeline. Fit every scaling constant, feature choice and threshold on the training groups only, and keep one test set that you use once.

## Drift is a change in the input distribution

We assume that future observations will come from the same distribution as our training data. [Moreno-Torres et al. (2012)](https://doi.org/10.1016/j.patcog.2011.06.019) describe three ways this assumption can fail.

| Shift | What changes | In a sensor |
| --- | --- | --- |
| Covariate | Which inputs occur, $$p(\mathbf x)$$ | A concentration range not in the training set |
| Prior | How often each class occurs, $$p(y)$$ | A vapour rarer in use than in the lab |
| Concept | What a class looks like, $$p(\mathbf x \mid y)$$ | The film ages: same vapour, different response |

Sensor drift is the third. Water uptake, ageing and electrode fouling change sensitivity, baseline and time constant, so each class moves through feature space while the boundaries stay where training put them.

[![Left: class clusters on day 1, day 6 and day 10 moving across fixed decision boundaries. Right: accuracy by day for a frozen model and for one corrected with daily standards.](../assets/figures/m15-cluster-drift.svg)](../assets/figures/m15-cluster-drift.svg)

*Synthetic data. Axes are in within-class standard deviations. The frozen model falls from 99 % on day 1 to 61 % on day 10.*

A standard public [metal-oxide dataset](https://doi.org/10.24432/C5RP6W) follows 16 sensors exposed to six gases over 13,910 measurements in ten batches spanning 36 months. Each measurement yields two steady-state and six transient features per sensor ([Module 14](14-signal-processing-and-features.md)). [Vergara et al. (2012)](https://doi.org/10.1016/j.snb.2012.01.074) released these data to test drift compensation with an ensemble of classifiers. We can study their method without drawing conclusions about ionic-liquid films.

## Calibration transfer

Retraining requires new labelled exposures. To transfer the calibration with a few standards, measure the same standard on the reference days and on day $$d$$, then rescale each element $$j$$.

$$ \hat g_j(d) = \frac{s_j(d)}{s_j(\mathrm{ref})}, \qquad x_j' = \frac{x_j}{\hat g_j(d)} $$

In the figure above, four ethanol standards at the start of each day hold accuracy between 91 % and 95 % through day 10.

Why should ethanol tell us how to correct for another vapour? Here the synthetic drift scales every vapour alike on a given element. Check that assumption on a real film with a second standard. More generally, direct standardisation fits a matrix mapping new responses onto reference responses. Determining it requires at least as many standards as features ([Wang et al. 1991](https://doi.org/10.1021/ac00023a016) and, for sensor arrays, [Fonollosa et al. 2016](https://doi.org/10.1016/j.snb.2016.05.089)).

A blank corrects an offset but tells us nothing about the slope. Neither it nor the model's predictions can serve as transfer standards. Updating on predictions reinforces errors.

**Continual learning.** [France & Daescu (2026)](https://arxiv.org/abs/2605.25170) propose grow–prune–freeze adaptation for olfactory navigation in a workshop contribution. As the robot learns about a new environment, how much does it forget about previous ones? Measure adaptation against a frozen policy in the new environment, then revisit old ones to assess retention. Specify exactly when new observations or labels become available.

## Unknown inputs and abstention

Given only three possible answers, our classifier will choose one even for an unfamiliar vapour. We can allow it to abstain in two cases. With class means $$\boldsymbol\mu_k$$ and a pooled covariance $$\Sigma$$, the squared distance of a feature vector to class $$k$$ is

$$ D_k^2(\mathbf x) = (\mathbf x - \boldsymbol\mu_k)^{\top}\,\Sigma^{-1}\,(\mathbf x - \boldsymbol\mu_k) $$

- **Unfamiliar.** Abstain when the smallest $$D_k^2$$ exceeds the 99 % point of a chi-squared distribution: 13.3 for four features. For Gaussian classes this rejects 1 % of genuine members.
- **Ambiguous.** Abstain when the gap between the two smallest $$D_k^2$$ is small. A gap of 4 means odds of $$e^2 \approx 7$$ to 1.

[![Left: histograms of distance to the nearest class for familiar, drifted and unknown inputs with the abstention limit. Right: accuracy on answered exposures against coverage for two rules.](../assets/figures/m15-abstention.svg)](../assets/figures/m15-abstention.svg)

*Synthetic data. Without the distance rule, every isopropanol exposure would have been reported as ethanol.*

The distance rule rejects 96 % of exposures to the unknown vapour. However, as a cluster drifts towards another class's mean, the readings look increasingly familiar to the classifier. On days 8 to 10 it rejects 28 % of exposures while 34 % are misclassified. Abstention cannot correct drift.

Always report coverage with accuracy ([Chow 1970](https://doi.org/10.1109/TIT.1970.1054406)). On days 4 to 10 the frozen model is 78 % right when it answers everything and 90 % right when the gap rule lets it answer 60 %.

Robots meet unknowns routinely. For emergency response, where the gases cannot be listed in advance, the Lilienthal group learns classes online without labels ([Fan et al. 2019](https://doi.org/10.3390/s19030685)) and detects "something new" with one-class models trained on clean air alone ([Fan et al. 2022](https://doi.org/10.3389/fchem.2022.863838)).

> **Case study · Emergency response**
>
> After a fire or spill nobody can list the gases in advance. A classifier trained on known gases will name a stranger as a friend unless it is allowed to say "unknown". [Read the case](../applications.md#emergency-response): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

**Two kinds of label.** We can check a chemical label, such as ethanol at 40 ppm, against a reference instrument. For a perceptual label like "fruity", we have to ask people, who may disagree. Pretrained olfaction–vision–language embeddings such as [COLIP](https://huggingface.co/kordelfrance/Olfaction-Vision-Language-Embeddings) provide useful features for both. These, too, can shift between domains, so evaluate them on held-out sessions ([Module 18](18-human-machine-alignment.md#models-built-to-bridge-the-two)).

## Benchmark hygiene

Consider our example of telling one day from another. A second public dataset covers [72 metal-oxide sensors in a wind tunnel](https://doi.org/10.24432/C5JP5N) exposed to ten gases over 16 months ([Vergara et al. 2013](https://doi.org/10.1016/j.snb.2013.05.027)). Examining the time stamps, [Dennler et al. (2022)](https://doi.org/10.1016/j.snb.2022.131668) found that recordings of each gas clustered in time. One could often predict the gas from the sensor response *before* its release. Subtracting the offset failed to eliminate the leakage, and accuracy was substantially lower on a subset with little drift.

[![Whole recording groups are separated into training, validation and test sets; preprocessing is fitted on training data only.](../assets/figures/m15-grouped-evaluation.svg)](../assets/figures/m15-grouped-evaluation.svg)

*Keeping recording groups whole across the split.*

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
