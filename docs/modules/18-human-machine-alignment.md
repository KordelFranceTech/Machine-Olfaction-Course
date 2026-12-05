---
layout: course
title: "Human–machine alignment in scent"
section: modules
kicker: "Module 18 · Part 5: olfaction for robots"
meta: "Graduate · about 5 hours · needs Modules 13 and 15"
math: true
---

**After this module you can** say how human odour perception is measured and how far a panel can be trusted, compare a sensor array's response space with a perceptual space by representational similarity analysis, and state what the score does and does not show.

> **Path A · Scentience ODK (recommended)**
>
> Use [Lab 10’s synthetic or public ratings](../labs/10-aligning-with-human-ratings.md) to learn representational similarity. An ODK comparison needs repeat recordings and perceptual ratings for the same stimuli under compatible conditions; the kit’s compound labels are not human odour descriptors. At [O7](../odk-track.md#o7), keep any OVLM interpretation as a separate model output and evaluate it against a declared task and reference, rather than assuming it implements the molecular-structure models discussed below.
{: .odk-box}

> **Path B · Independent reference build**
>
> [Stage B8](../build/b8-four-element-array.md) already produces what this analysis needs: four numbers per run, scaled to unit length, and a redundant pair that flags bad runs. Alignment adds no hardware and no acceptance test. [Lab 10](../labs/10-aligning-with-human-ratings.md) carries out the six-stimulus test on synthetic data. On the robot of [stage B9](../build/b9-two-units-on-a-mobile-base.md), report a distinction in human terms only where the array has been shown to share it.
{: .build-box}

<details markdown="1">
<summary>On this page</summary>

* TOC
{:toc}

</details>

## Smell has no coordinates

Colour has a coordinate system. Light has a physical measure, wavelength, and its link to perceived colour is understood well enough to design two different spectra that look identical ([Ravia et al. 2020](https://doi.org/10.1038/s41586-020-2891-7)). Three numbers specify a colour.

Smell has no such system. The stimulus is a molecule or a mixture, with no single physical axis, and the nose reads it with about 400 receptor types ([Mainland et al. 2014](https://doi.org/10.1038/nn.3598)). The ratings of 480 molecules published by [Keller & Vosshall (2016)](https://doi.org/10.1186/s12868-016-0287-2) provide a shared empirical target for predicting perception from chemistry.

So a machine cannot report a smell in coordinates that everyone accepts. It can be asked a weaker question that has an answer: do stimuli that people judge alike also look alike to the machine?

[![Diagram: molecules map to a human percept and to an array response; this module compares the geometry of the last two.](../assets/figures/m18-three-spaces.svg)](../assets/figures/m18-three-spaces.svg)

## How perception is measured

| Method | Each subject | Gives | Example |
| --- | --- | --- | --- |
| Descriptor profile | Scores a stimulus against a fixed list of words | One vector per stimulus | The atlas of [Dravnieks (1985)](https://doi.org/10.1520/DS61-EB); 55 subjects, 480 molecules, 20 descriptors ([Keller & Vosshall 2016](https://doi.org/10.1186/s12868-016-0287-2)) |
| Pairwise similarity | Rates how alike two stimuli smell | One dissimilarity per pair | 139 subjects, 64 mixtures ([Snitz et al. 2013](https://doi.org/10.1371/journal.pcbi.1003184)); 199 subjects, 49,788 pairs ([Ravia et al. 2020](https://doi.org/10.1038/s41586-020-2891-7)) |

People differ in vocabulary, receptor function and sensory state.

- **Words.** Familiarity strongly affected how well Keller and Vosshall's subjects could describe a smell.
- **Receptors.** Two people differ in function at more than 30 % of their odorant-receptor alleles ([Mainland et al. 2014](https://doi.org/10.1038/nn.3598)). Across 332 sequenced people, variation in a single receptor was often tied to a change in how strong or how pleasant an odorant seemed ([Trimmer et al. 2019](https://doi.org/10.1073/pnas.1804106115)).

Valentina Parma and colleagues' [SCENTinel 1.0 study (2021)](https://doi.org/10.1093/chemse/bjab012) measures detection, intensity and identification separately. Preserve that distinction in a human-labelled dataset: identifying a stimulus and judging its strength are different targets. SCENTinel is a human smell test, unrelated to the Scentience ODK.

The target is therefore a panel mean, and a panel mean is noisy. Model each rater's score as a shared signal plus that rater's own noise, scaled to unit variance, and let two raters correlate at $$\rho$$. The signal then has variance $$\rho$$, the mean of $$n$$ raters has variance $$\rho + (1-\rho)/n$$, and the two correlate at

$$ r_n = \sqrt{\frac{n\rho}{1+(n-1)\rho}} $$

Under this independent-noise model, $$r_n$$ is the population correlation ceiling for a predictor of the shared signal. Finite-sample estimates can exceed it; correlated errors or an unrepresentative panel change the assumptions.

**Worked example.** With $$\rho = 0.3$$, ten raters give $$r_{10} = \sqrt{3/3.7} = 0.90$$ and 55 give 0.98. Two separate panels of ten agree with each other at only $$r_{10}^2 = 0.81$$.

[![Ceiling on model-to-panel correlation against number of raters, for three levels of agreement between raters.](../assets/figures/m18-panel-ceiling.svg)](../assets/figures/m18-panel-ceiling.svg)

*Synthetic data. Curves are the formula; points are a simulated panel. The value 0.3 is an illustration. Measure $$\rho$$ on the panel you use.*

## Predicting perception from structure

Most work on digitising smell maps molecular structure to perception, with no sensor involved.

| Study | Input | Predicts | Result |
| --- | --- | --- | --- |
| [Keller et al. 2017](https://doi.org/10.1126/science.aal2014) | Chemical features of a molecule | Panel ratings | A crowd-sourced challenge; the best models predicted how new molecules would be rated |
| [Lee et al. 2023](https://doi.org/10.1126/science.ade4401) | Molecular graph | Descriptor profile | On 400 new odorants, the model's profile lay closer to the panel mean than the median panellist's did |
| [Snitz et al. 2013](https://doi.org/10.1371/journal.pcbi.1003184) | Structure of mixtures of 4 to 43 components | Pairwise similarity | Treating a mixture as one structural vector reached $$r = 0.85$$ |
| [Ravia et al. 2020](https://doi.org/10.1038/s41586-020-2891-7) | 21 physicochemical features | Similarity, as an angle | Pairs within 0.05 rad were very hard to tell apart, even pairs built with no component in common |
| [Tom et al. 2025](https://doi.org/10.1088/2632-2153/adfffc) | Molecular graphs of a mixture's components | Distance between mixtures | Extends Lee's map from molecules to mixtures |

Brian K. Lee, Joel Mainland and their coauthors scored the principal odor map as a panellist is scored, against the panel mean. Snitz and Ravia predicted similarity, which needs no vocabulary. Copy both habits.

**From molecules to sensor representations.** [France & Daescu (2025)](https://arxiv.org/abs/2506.00455) propose a diffusion-graph dataset and representation approach in a preprint. Compare its inputs and labels with the principal odor map: generated molecules or aligned examples need independent experimental validation before supporting a sensing claim.

## Noses judged against noses

A second line of work takes a trained animal as the judge. In a double-blinded pilot, two dogs detected an aggressive grade of prostate cancer in urine samples with 71 % sensitivity and 70–76 % specificity, and their calls trained a neural network to find regions of interest in chromatograms (compound-by-compound traces) of the same samples ([Guest et al. 2021](https://doi.org/10.1371/journal.pone.0245530)). A later study classified whole chromatograms, with no compound identified, at a recall of 88 %, on a par with similarly trained dogs ([Rotteveel et al. 2025](https://doi.org/10.1371/journal.pone.0314742)).

That study first removed bias from the source of each sample. A machine can agree with a judge because both smell the same thing, or because both follow where the sample came from.

## Representational similarity analysis

The array gives four numbers per stimulus and the panel a profile of ratings. The two share no axes. *Representational similarity analysis* compares distances within each space instead of values across them ([Kriegeskorte et al. 2008](https://doi.org/10.3389/neuro.06.004.2008)). For $$m$$ stimuli:

1. **Array matrix.** From mean response vectors $$\mathbf x_i$$, compute $$D^S_{ij} = \lVert \mathbf x_i - \mathbf x_j \rVert$$.
2. **Panel matrix.** From mean profiles $$\mathbf p_i$$, compute $$D^H_{ij} = \lVert \mathbf p_i - \mathbf p_j \rVert$$, or use rated dissimilarity directly.
3. **Score.** Take the Spearman rank correlation $$\rho_{SH}$$ between the two matrices over the $$m(m-1)/2$$ pairs with $$i<j$$.
4. **Test by relabelling.** Pairs share stimuli, so they are not independent. Shuffle the stimulus labels of one matrix and rescore. The p-value is the share of relabellings that score at least as high ([Nili et al. 2014](https://doi.org/10.1371/journal.pcbi.1003553)).
5. **Find the ceiling.** Split each side's repeats into two halves at random, correlate the two half-matrices to get $$r_{hh}$$, and step up to full length: $$R = 2r_{hh}/(1+r_{hh})$$. Average $$R$$ over many random splits, because one split can flatter. Noise alone caps the score at $$\sqrt{R_S R_H}$$.

[![Dissimilarity matrices from a panel and from an array for six stimuli, and a scatter of their 15 pairwise entries.](../assets/figures/m18-rdm-comparison.svg)](../assets/figures/m18-rdm-comparison.svg)

*Synthetic data. Six stimuli, an invented panel of 20, and the placeholder response matrix of [Module 13](13-arrays-and-selectivity.md) with an invented isopropanol column. $$\rho_{SH} = 0.67$$ under a ceiling of $$\sqrt{0.85 \times 0.95} = 0.90$$. Of 720 relabellings only the true one scores as high: $$p = 0.0014$$.*

[![The six stimuli placed in a plane from the panel matrix and from the array matrix.](../assets/figures/m18-embeddings.svg)](../assets/figures/m18-embeddings.svg)

*Synthetic data. Each matrix drawn as a map by multidimensional scaling. The panel hears acetone as far from both alcohols. The array puts isopropanol halfway between ethanol and acetone.*

A high $$\rho_{SH}$$ says one thing: on these stimuli, at these concentrations, the array orders differences as the panel does. Four limits apply.

- **The array transduces chemistry, not perception.** A film responds to what dissolves in it. Water vapour has no smell and dominates the response ([Module 13](13-arrays-and-selectivity.md)). An odorant below the detection limit of stage B7 does not exist for the array.
- **Agreement can come free.** In the figure, a table of what was in each bottle scores 0.70 against the panel, as much as the array's 0.67. Most of the agreement comes from one fact both spaces share: a mixture lies between its components.
- **Small sets.** Four stimuli give 6 pairs and 24 relabellings, so no result can have $$p$$ below 0.04. And the stimuli were chosen, not sampled: nothing transfers to other vapours.
- **Concentration.** Perceived intensity and sensor response both grow with concentration. Unless each response is scaled to unit length, the score measures agreement about strength.

## A test for the four-element array

1. **Stimuli.** Ethanol, acetone and isopropanol headspace and their three equal mixtures, 2000 ppm in total, in the 30 % RH carrier of [stage B8](../build/b8-four-element-array.md).
2. **Array side.** Six runs of each, in random order, over two days. Take the stage B8 feature, apply its fault rule, scale each run to unit length and average.
3. **Human side.** Use ratings that already exist: published panel data if it covers your stimuli, otherwise the synthetic panel of Lab 10. Recruiting raters is research on human subjects and is outside this course.
4. **Score.** Report $$\rho_{SH}$$, its p-value, both reliabilities and the ceiling.
5. **Baselines.** Score composition alone. Score the array again without E3, then without E4, to see whether diversity matters.

A score without its ceiling and its baseline is not a result.


> **Variants**
>
> - **Rated similarity.** Use pairwise similarity judgements as the panel matrix, with no descriptors ([Snitz et al. 2013](https://doi.org/10.1371/journal.pcbi.1003184)).
> - **A model as the panel.** Take perceptual distances from a structure-based model ([Lee et al. 2023](https://doi.org/10.1126/science.ade4401)). Its error then adds to yours.
> - **A learned map.** Fit a linear map from array space to descriptor space and test it on held-out stimuli. This needs far more than six.
{: .variants-box}

> **How to read a claim**
>
> Five questions for any paper in which a machine "smells like" people or animals. How many stimuli, and who chose them? How many raters, and what is the ceiling? Does a trivial baseline (composition, concentration, sample source, run order) score as well? Is the model compared with the panel mean, as a single rater would be? Were the test stimuli new, or repeats of the training ones?
{: .claim-box}

## Check yourself

1. Two raters correlate at $$\rho = 0.2$$. How many raters does a panel need for a ceiling of 0.90?

   <details markdown="1"><summary>Answer</summary>

   Solve $$n\rho/(1+(n-1)\rho) = 0.81$$: $$n = 0.81(1-\rho)/(0.19\rho) = 17.1$$, so 18 raters.
   </details>

2. An array and a panel agree perfectly, $$\rho_{SH} = 1$$, on four stimuli. Why is this weak evidence?

   <details markdown="1"><summary>Answer</summary>

   The smallest possible p-value is $$1/24 = 0.04$$. A baseline such as concentration could order six pairs as well, and four chosen stimuli say nothing about a fifth.
   </details>

3. The array scores 0.67 against the panel and composition scores 0.70. What stimuli would separate the two explanations, and why is that hard here?

   <details markdown="1"><summary>Answer</summary>

   Single vapours only, so that every pair is equally different in composition. Three vapours give only 3 pairs. The test needs many more single vapours than the build's benign list provides, so on this list the question stays open.
   </details>

> **Key papers**
>
> - Dravnieks (1985), [Atlas of odor character profiles](https://doi.org/10.1520/DS61-EB), *ASTM Data Series* DS 61.
> - Kriegeskorte, Mur & Bandettini (2008), [Representational similarity analysis – connecting the branches of systems neuroscience](https://doi.org/10.3389/neuro.06.004.2008), *Front. Syst. Neurosci.* 2, 4.
> - Snitz et al. (2013), [Predicting odor perceptual similarity from odor structure](https://doi.org/10.1371/journal.pcbi.1003184), *PLoS Comput. Biol.* 9, e1003184.
> - Keller & Vosshall (2016), [Olfactory perception of chemically diverse molecules](https://doi.org/10.1186/s12868-016-0287-2), *BMC Neurosci.* 17, 55.
> - Keller et al. (2017), [Predicting human olfactory perception from chemical features of odor molecules](https://doi.org/10.1126/science.aal2014), *Science* 355, 820–826.
> - Ravia et al. (2020), [A measure of smell enables the creation of olfactory metamers](https://doi.org/10.1038/s41586-020-2891-7), *Nature* 588, 118–123.
> - Lee et al. (2023), [A principal odor map unifies diverse tasks in olfactory perception](https://doi.org/10.1126/science.ade4401), *Science* 381, 999–1006.
> - Parma, Hannum, O’Leary, Pellegrino, Rawson, Reed & Dalton (2021), [SCENTinel 1.0: Development of a Rapid Test to Screen for Smell Loss](https://doi.org/10.1093/chemse/bjab012), *Chemical Senses* 46, bjab012.
{: .key-papers}
