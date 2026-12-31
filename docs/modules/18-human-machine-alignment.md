---
layout: course
title: "Human–machine alignment in scent"
section: modules
kicker: "Module 18 · Part 5: olfaction for robots"
meta: "Graduate · about 5 hours · needs Modules 13 and 15"
math: true
description: "Learn to contrast how people and machines read a smell, say how human odour perception is measured and how far a panel can be trusted, name the models built to join the two, compare a…"
---

**After this module you can** contrast how people and machines read a smell, say how human odour perception is measured and how far a panel can be trusted, name the models built to join the two, compare a sensor array's response space with a perceptual space by representational similarity analysis, and state what the score does and does not show.

> **Path A · Scentience ODK (recommended)**
>
> Use [Lab 10’s synthetic or public ratings](../labs/10-aligning-with-human-ratings.md) to learn representational similarity. An ODK comparison needs repeat recordings and perceptual ratings for the same stimuli under compatible conditions; the kit’s compound labels are not human odour descriptors. At [O7](../odk-track.md#o7), keep any OVLM interpretation as a separate model output and evaluate it against a declared task and reference, rather than assuming it implements the molecular-structure models discussed below. [Models built to bridge the two](#models-built-to-bridge-the-two) lists the API methods made for this comparison.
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

I can communicate a colour to you with three numbers in an agreed coordinate system. In fact, we understand the relationship between wavelength and perceived colour well enough to design two different spectra that look identical to us ([Ravia et al. 2020](https://doi.org/10.1038/s41586-020-2891-7)).

How would I communicate a smell to you in a similar manner? We perceive a molecule or mixture through some 400 types of olfactory receptors, with no single physical axis along which to arrange the stimuli ([Mainland et al. 2014](https://doi.org/10.1038/nn.3598)). The ratings of 480 molecules published by [Keller & Vosshall (2016)](https://doi.org/10.1186/s12868-016-0287-2) give us a common empirical basis for predicting perception from chemistry.

In the absence of generally accepted coordinates for smell, we can ask a simpler question. If two things smell alike to us, how similar do they appear to a machine?

[![Diagram: molecules map to a human percept and to an array response; this module compares the geometry of the last two.](../assets/figures/m18-three-spaces.svg)](../assets/figures/m18-three-spaces.svg)

## Two readers of one molecule

A person may describe a molecule's odour in words, whereas a sensor returns a physical signal. Neither observation tells us what the other will be. Relating the two is the alignment problem.

[![One molecule read two ways. Left: receptors, brain and words. Right: four families of transducer giving a resistance, a time course, a frequency or spectrum, and a colour or absorbed wavelength. A learned map joins the two, tested by held-out agreement.](../assets/figures/m18-two-readers.svg)](../assets/figures/m18-two-readers.svg)

| Reader | Responds to | Reports | Example |
| --- | --- | --- | --- |
| Human | Binding across about 400 receptor types, then memory and language | Words, intensity, pleasantness | "Citrus, fresh" from a descriptor panel |
| Chemical interaction | Sorption, partitioning or reaction at a surface | Resistance, current, capacitance | Metal-oxide, polymer and electrochemical arrays ([Persaud & Dodd 1982](https://doi.org/10.1038/299352a0); [Röck et al. 2008](https://doi.org/10.1021/cr068121q)) |
| Kinetics | How fast a molecule arrives, reacts and leaves | Rise time, onset time, response under modulation | Fast electronic noses ([Dennler et al. 2024](https://doi.org/10.1126/sciadv.adp1764)) |
| Vibration | Mass added to a resonator; a molecule's own vibrational modes | Frequency shift; infrared or Raman spectrum | Quartz-resonator arrays ([Nakamoto et al. 1990](https://doi.org/10.1016/0925-4005(90)80252-U)) |
| Optical | Light absorbed, emitted or shifted in colour | Spectrum or image | Colorimetric dye arrays ([Rakow & Suslick 2000](https://doi.org/10.1038/35021028)) |

No machine row contains a word, and the human row contains no number that a sensor produces. Three consequences follow.

- **A sensor label is not a smell.** "Ethanol, 40 ppm" names a compound and an amount. Whether that smells of anything, and of what, is a separate claim about people.
- **Machines sense what people cannot.** Carbon monoxide and water vapour have no odour and large sensor responses. Alignment is asked only where both readers respond.
- **People sense what a given machine cannot.** An odorant below the array's detection limit, or outside its chemistry, does not exist for that array.

In the reference build we measure a chemical interaction through current and impedance, with kinetics determined by the film ([Module 16](16-olfaction-and-active-sampling.md)). How can we test the correspondence between any such signal and human judgement?

## How perception is measured

| Method | Each subject | Gives | Example |
| --- | --- | --- | --- |
| Descriptor profile | Scores a stimulus against a fixed list of words | One vector per stimulus | The atlas of [Dravnieks (1985)](https://doi.org/10.1520/DS61-EB); 55 subjects, 480 molecules, 20 descriptors ([Keller & Vosshall 2016](https://doi.org/10.1186/s12868-016-0287-2)) |
| Pairwise similarity | Rates how alike two stimuli smell | One dissimilarity per pair | 139 subjects, 64 mixtures ([Snitz et al. 2013](https://doi.org/10.1371/journal.pcbi.1003184)); 199 subjects, 49,788 pairs ([Ravia et al. 2020](https://doi.org/10.1038/s41586-020-2891-7)) |

People differ in vocabulary, receptor function and sensory state.

- **Words.** Familiarity strongly affected how well Keller and Vosshall's subjects could describe a smell.
- **Receptors.** Two people differ in function at more than 30 % of their odorant-receptor alleles ([Mainland et al. 2014](https://doi.org/10.1038/nn.3598)). Across 332 sequenced people, variation in a single receptor was often tied to a change in how strong or how pleasant an odorant seemed ([Trimmer et al. 2019](https://doi.org/10.1073/pnas.1804106115)).

In their [SCENTinel 1.0 study (2021)](https://doi.org/10.1093/chemse/bjab012), Valentina Parma and colleagues measure detection, intensity, and identification separately. I can tell you how strong an odour is without being able to identify it. We should preserve this distinction in our labels. SCENTinel is a human smell test unrelated to the Scentience ODK.

How accurately can we predict a panel's mean rating when the panellists themselves disagree? Let each rating, scaled to unit variance, consist of a shared signal and noise specific to the rater. If two raters correlate at $$\rho$$, the signal has variance $$\rho$$, the mean of $$n$$ ratings has variance $$\rho + (1-\rho)/n$$, and the two correlate at

$$ r_n = \sqrt{\frac{n\rho}{1+(n-1)\rho}} $$

Under this independent-noise model, $$r_n$$ is the population correlation ceiling for a predictor of the shared signal. Finite-sample estimates can exceed it; correlated errors or an unrepresentative panel change the assumptions.

**Worked example.** With $$\rho = 0.3$$, ten raters give $$r_{10} = \sqrt{3/3.7} = 0.90$$ and 55 give 0.98. Two separate panels of ten agree with each other at only $$r_{10}^2 = 0.81$$.

[![Ceiling on model-to-panel correlation against number of raters, for three levels of agreement between raters.](../assets/figures/m18-panel-ceiling.svg)](../assets/figures/m18-panel-ceiling.svg)

*Synthetic data. Curves are the formula; points are a simulated panel. The value 0.3 is an illustration. Measure $$\rho$$ on the panel you use.*

## Predicting perception from structure

Much of the work on digitising smell dispenses with the sensor altogether. Given a molecule's structure, how will a person perceive it?

| Study | Input | Predicts | Result |
| --- | --- | --- | --- |
| [Keller et al. 2017](https://doi.org/10.1126/science.aal2014) | Chemical features of a molecule | Panel ratings | A crowd-sourced challenge; the best models predicted how new molecules would be rated |
| [Lee et al. 2023](https://doi.org/10.1126/science.ade4401) | Molecular graph | Descriptor profile | On 400 new odorants, the model's profile lay closer to the panel mean than the median panellist's did |
| [Snitz et al. 2013](https://doi.org/10.1371/journal.pcbi.1003184) | Structure of mixtures of 4 to 43 components | Pairwise similarity | Treating a mixture as one structural vector reached $$r = 0.85$$ |
| [Ravia et al. 2020](https://doi.org/10.1038/s41586-020-2891-7) | 21 physicochemical features | Similarity, as an angle | Pairs within 0.05 rad were very hard to tell apart, even pairs built with no component in common |
| [Tom et al. 2025](https://doi.org/10.1088/2632-2153/adfffc) | Molecular graphs of a mixture's components | Distance between mixtures | Extends Lee's map from molecules to mixtures |

We can borrow two ideas here. Brian K. Lee, Joel Mainland, and their coauthors scored the principal odor map against the panel mean just as they would a panellist. Snitz and Ravia predicted similarity, which requires no shared vocabulary.

## Models built to bridge the two

Even if we could predict how a person would describe a molecule from its structure, a robot would still have to interpret its sensor readings and locate the source in the scene. Much as vision–language models relate images to captions, a recent family of models learns a common embedding space for molecules, sensor readings, images, and text.

| Question | Input | Output | Where to try it |
| --- | --- | --- | --- |
| What would people call this molecule? | Structure, as a SMILES string | Embedding and ranked odour descriptors | `OVLClient.embed_molecule` |
| What does this sensor window resemble? | A short window of readings | Embedding, nearest substance, descriptors | `OVLClient.embed_sensor`, documented as experimental for kit readings |
| Which object in view is the source? | An image plus a molecule or a sensor window | Scored image regions and an optional heat map | `OVLClient.ground` |
| Can smell and sight share one vector on the robot? | An image and an olfactory vector | A joint embedding of 512 or 2,048 values | `ColipModel`, running locally |
| Can the answer come in words, offline? | Sensor and camera | Text | The edge OVLM in the app |

The methods are in the [Scentience Python package](https://pypi.org/project/scentience/), and the [model cards](https://scentience.github.io/docs-api/) state what each model was trained on and where it has been evaluated. The research behind them is public: [COLIP-2 (France 2026)](https://arxiv.org/abs/2607.17559) for the shared olfaction–vision–language space, and [France & Daescu (2025)](https://arxiv.org/abs/2506.00455) for a diffusion-graph dataset that extends molecule coverage. Both are preprints. Generated molecules and aligned examples need independent experimental validation before they support a sensing claim.

**Score the model as you would a panellist.** A few lines turn the molecule endpoint into one side of the similarity test below.

```python
import os, itertools
import scentience as scn

ovl = scn.OVLClient(api_key=os.environ["SCENTIENCE_API_KEY"])
smiles = {"ethanol": "CCO", "acetone": "CC(C)=O", "isopropanol": "CC(C)O", "limonene": "CC(=C)C1CCC(C)=CC1"}
words = {name: {d["descriptor"] for d in ovl.embed_molecule(s)["descriptors"]} for name, s in smiles.items()}
for a, b in itertools.combinations(words, 2):
    print(a, b, 1 - len(words[a] & words[b]) / len(words[a] | words[b]))   # descriptor distance
```

The distances form a model matrix. We can compare it with the panel matrix using the method below, with the same ceiling and baselines. However fluently the model describes the odour, it has predicted what people might say without measuring the air.

[![Left: ratings of one stimulus on five descriptors by an invented panel of 20, scattered widely around the panel mean. Right: each rater's correlation with the mean of the other 19, from 0.30 to 0.70 with a median of 0.58, below a ceiling of 0.95.](../assets/figures/m18-rater-against-panel.svg)](../assets/figures/m18-rater-against-panel.svg)

*Synthetic data: the invented panel of 20 used in the figures below, in which two raters correlate at 0.32. One rater agrees with the mean of the rest at about 0.58, and the formula above puts the ceiling at 0.95. Read a model's score between those two marks, not against 1.*


## Noses judged against noses

A second line of work takes a trained animal as the judge. In a double-blinded pilot, two dogs detected an aggressive grade of prostate cancer in urine samples with 71 % sensitivity and 70–76 % specificity, and their calls trained a neural network to find regions of interest in chromatograms (compound-by-compound traces) of the same samples ([Guest et al. 2021](https://doi.org/10.1371/journal.pone.0245530)). A later study classified whole chromatograms, with no compound identified, at a recall of 88 %, on a par with similarly trained dogs ([Rotteveel et al. 2025](https://doi.org/10.1371/journal.pone.0314742)).

The latter study first removed bias associated with sample origin. Otherwise, how would we know whether the machine and the judge perceived the same odour or simply recognised where the sample came from?

> **Case study · Scent for people**
>
> In fragrance and flavour quality control, and in olfactory displays, the judge is a panel and not a concentration. The target is what a person would report. [Read the case](../applications.md#scent-for-people): the requirement, the published evidence and a first experiment on either path.
{: .case-box}

## Representational similarity analysis

Which of the four numbers the array returns for each stimulus should we compare with a particular panel rating? The spaces have no common axes. *Representational similarity analysis* compares distances within each space ([Kriegeskorte et al. 2008](https://doi.org/10.3389/neuro.06.004.2008)). For $$m$$ stimuli we proceed as follows.

1. **Array matrix.** From mean response vectors $$\mathbf x_i$$, compute $$D^S_{ij} = \lVert \mathbf x_i - \mathbf x_j \rVert$$.
2. **Panel matrix.** From mean profiles $$\mathbf p_i$$, compute $$D^H_{ij} = \lVert \mathbf p_i - \mathbf p_j \rVert$$, or use rated dissimilarity directly.
3. **Score.** Take the Spearman rank correlation $$\rho_{SH}$$ between the two matrices over the $$m(m-1)/2$$ pairs with $$i<j$$.
4. **Test by relabelling.** Pairs share stimuli, so they are not independent. Shuffle the stimulus labels of one matrix and rescore. The p-value is the share of relabellings that score at least as high ([Nili et al. 2014](https://doi.org/10.1371/journal.pcbi.1003553)).
5. **Find the ceiling.** Split each side's repeats into two halves at random, correlate the two half-matrices to get $$r_{hh}$$, and step up to full length: $$R = 2r_{hh}/(1+r_{hh})$$. Average $$R$$ over many random splits, because one split can flatter. Noise alone caps the score at $$\sqrt{R_S R_H}$$.

[![Dissimilarity matrices from a panel and from an array for six stimuli, and a scatter of their 15 pairwise entries.](../assets/figures/m18-rdm-comparison.svg)](../assets/figures/m18-rdm-comparison.svg)

*Synthetic data. Six stimuli, an invented panel of 20, and the placeholder response matrix of [Module 13](13-arrays-and-selectivity.md) with an invented isopropanol column. $$\rho_{SH} = 0.67$$ under a ceiling of $$\sqrt{0.85 \times 0.95} = 0.90$$. Of 720 relabellings only the true one scores as high: $$p = 0.0014$$.*

[![The six stimuli placed in a plane from the panel matrix and from the array matrix.](../assets/figures/m18-embeddings.svg)](../assets/figures/m18-embeddings.svg)

*Synthetic data. Each matrix drawn as a map by multidimensional scaling. The panel hears acetone as far from both alcohols. The array puts isopropanol halfway between ethanol and acetone.*

A high $$\rho_{SH}$$ tells us that for these stimuli at these concentrations the array ranks differences much as the panel does. Four qualifications apply.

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

We need both the ceiling and the baseline to interpret the score.

[![Left: the contents of six bottles, three pure vapours and their three equal mixtures. Centre: the dissimilarity matrix of those contents, which takes only three values. Right: panel dissimilarity against composition distance for the 15 pairs, Spearman correlation 0.70.](../assets/figures/m18-composition-baseline.svg)](../assets/figures/m18-composition-baseline.svg)

*Synthetic data: the same six stimuli and invented panel as above. The composition baseline uses no sensor at all, and it scores 0.70 against the panel where the array scored 0.67.*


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
> - Persaud & Dodd (1982), [Analysis of discrimination mechanisms in the mammalian olfactory system using a model nose](https://doi.org/10.1038/299352a0), *Nature* 299, 352–355.
> - Dravnieks (1985), [Atlas of odor character profiles](https://doi.org/10.1520/DS61-EB), *ASTM Data Series* DS 61.
> - Kriegeskorte, Mur & Bandettini (2008), [Representational similarity analysis – connecting the branches of systems neuroscience](https://doi.org/10.3389/neuro.06.004.2008), *Front. Syst. Neurosci.* 2, 4.
> - Snitz et al. (2013), [Predicting odor perceptual similarity from odor structure](https://doi.org/10.1371/journal.pcbi.1003184), *PLoS Comput. Biol.* 9, e1003184.
> - Keller & Vosshall (2016), [Olfactory perception of chemically diverse molecules](https://doi.org/10.1186/s12868-016-0287-2), *BMC Neurosci.* 17, 55.
> - Keller et al. (2017), [Predicting human olfactory perception from chemical features of odor molecules](https://doi.org/10.1126/science.aal2014), *Science* 355, 820–826.
> - Ravia et al. (2020), [A measure of smell enables the creation of olfactory metamers](https://doi.org/10.1038/s41586-020-2891-7), *Nature* 588, 118–123.
> - Lee et al. (2023), [A principal odor map unifies diverse tasks in olfactory perception](https://doi.org/10.1126/science.ade4401), *Science* 381, 999–1006.
> - France, K. K. (2026), [COLIP-2: Olfaction-Vision-Language Embeddings](https://arxiv.org/abs/2607.17559), preprint/model card.
> - Parma, Hannum, O’Leary, Pellegrino, Rawson, Reed & Dalton (2021), [SCENTinel 1.0: Development of a Rapid Test to Screen for Smell Loss](https://doi.org/10.1093/chemse/bjab012), *Chemical Senses* 46, bjab012.
{: .key-papers}
