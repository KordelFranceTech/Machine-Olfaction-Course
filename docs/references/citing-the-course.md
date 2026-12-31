---
layout: course
title: "Citing and reproducing the course"
section: library
kicker: "Credit the method, the data and the exact course revision"
meta: "A short citation and provenance guide"
description: "Cite the course when you reuse an explanation, exercise, original teaching figure or benchmark design. Cite the underlying research as well when you use its scientific method or result."
---

Cite the course when you reuse an explanation, exercise, original teaching figure or benchmark design. Cite the underlying research as well when you use its scientific method or result. A course citation does not replace the primary source.

## Cite the version you used

{% assign doi = site.course.doi %}
{% assign citation_title = site.title %}
{% if doi and site.course.archive_title %}
{% assign citation_title = site.course.archive_title %}
The online course is titled *{{ site.title }}*. Cite the archived preview under its original title, *{{ citation_title }}*.
{% endif %}

{% if doi %}The **v{{ site.course.version }}** edition credits **Kordel Kade France**, affiliated with **Scentience**. It is archived on Zenodo with the DOI [{{ doi }}](https://doi.org/{{ doi }}). Use:

> France, K. K. (2026). *{{ citation_title }}* (Version {{ site.course.version }}) [Course materials]. Scentience. https://doi.org/{{ doi }}
{% else %}The prepared **v{{ site.course.version }}** edition credits **Kordel Kade France**, affiliated with **Scentience**. It has not been published as an archived release, and no DOI or publication date is assigned. For this local edition, use:

> France, K. K. (2026). *{{ citation_title }}* (Version {{ site.course.version }}) [Unpublished course materials]. Scentience.
{% endif %}


[![The course citation taken apart line by line: author, year, title in italics, version, status and affiliation, with a note to add the module, lab or figure title and the checksum when citing one part.](../assets/figures/lib-citation-anatomy.svg)](../assets/figures/lib-citation-anatomy.svg)

*The course citation, piece by piece.*

{% if doi %}Add the specific module, lab or figure title when citing one part. The DOI identifies the exact archived files of this version.{% else %}Add the specific module, lab or figure title and the package checksum when citing material from this prepared edition. The package's manifest identifies the exact files. Its base Git commit alone does not describe uncommitted changes included in the snapshot.{% endif %}

The root `CITATION.cff` contains machine-readable author, affiliation, version and preferred course-citation metadata. The [course website](https://kordelfrancetech.github.io/Machine-Olfaction-Course/) is the reading copy; the [source repository](https://github.com/KordelFranceTech/Machine-Olfaction-Course) records revisions. {% if doi %}Both can change; the DOI cannot. Each new version receives its own DOI, so cite the one you read.{% else %}Neither link by itself identifies this unpublished snapshot. Once an archived edition is published, cite its actual release date and version DOI, and update the citation metadata accordingly.{% endif %}

For a paper, put the short citation in the text and the full record in its bibliography. Include the specific module or figure rather than citing only the home page. Preserve attribution and the applicable text, figure, data or code licence listed in the repository.

## Copy a citation

{% if doi %}These entries match the root `CITATION.cff`.{% else %}These entries match the root `CITATION.cff`. They carry no DOI and no publication date because none has been assigned; do not add either.{% endif %}

**BibTeX**

```bibtex
@misc{france2026machineolfaction,
  author       = {France, Kordel Kade},
  title        = { {{- citation_title -}} },
  year         = {2026},
  version      = { {{- site.course.version -}} },
  organization = {Scentience},
  howpublished = {\url{https://kordelfrancetech.github.io/Machine-Olfaction-Course/}},
  url          = {https://kordelfrancetech.github.io/Machine-Olfaction-Course/},
{% if doi %}  doi          = { {{- doi -}} },
  note         = {Course materials}{% else %}  note         = {Unpublished course materials; no DOI assigned}{% endif %}
}
```

**APA**

{% if doi %}> France, K. K. (2026). *{{ citation_title }}* (Version {{ site.course.version }}) [Course materials]. Scentience. https://doi.org/{{ doi }}{% else %}> France, K. K. (2026). *{{ citation_title }}* (Version {{ site.course.version }}) [Unpublished course materials; no DOI assigned]. Scentience. https://kordelfrancetech.github.io/Machine-Olfaction-Course/{% endif %}

### Cite a single page

Give the page title, the course title, the page's own address and the date you read it, because the reading copy can change.

> **Pattern:** France, K. K. (2026). *Page title*. In *{{ site.title }}* [{% if doi %}Course materials{% else %}Unpublished course materials{% endif %}]. Scentience. *Page address* (accessed *date*).
>
> **Example:** France, K. K. (2026). *Calibration and uncertainty*. In *{{ site.title }}* [{% if doi %}Course materials{% else %}Unpublished course materials{% endif %}]. Scentience. https://kordelfrancetech.github.io/Machine-Olfaction-Course/modules/11-calibration-and-uncertainty.html (accessed *date*).

Each course page also carries this record as citation metadata in its header, for reference managers that read it.

## Keep the lesson readable

Read the scientific explanation first. The nearby author–year links support its claims; each module's **Key papers** and the [annotated library](index.md) provide depth when needed. Start with the source most relevant to your experiment. Reviews orient you; original studies establish what was actually tested. Preprints and conference abstracts are labelled separately from journal articles and full conference papers.

A published result establishes evidence under its reported conditions. It does not automatically establish the same performance for the reference build, the ODK, another population or a new environment. App and SDK documentation establish supported interfaces; they are not independent performance studies.

## Make your result reusable

Attach the [benchmark card](../benchmark-card.md), the split manifest, code revision, environment, original data identifiers and reproduction command. Cite public datasets by their own identifiers and versions. Label generated data and simulations. Retain negative results and failed trials, and state what cannot be shared.

A reusable course contribution is a small, reproducible result: one clear question, a suitable reference, a simple baseline and enough evidence for another group to challenge the conclusion.
