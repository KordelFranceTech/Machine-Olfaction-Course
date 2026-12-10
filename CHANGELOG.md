# Changelog

## v2.0.0-preview.1 — preview (5 December 2026)

Preview edition of v2.0.0 for peer review and a pilot study. Course content is unchanged from the prepared v2.0.0.

- Every page carries a banner, "Preview: under peer review and pilot study.", with a link that opens a feedback issue for that page (`.github/ISSUE_TEMPLATE/preview-feedback.yml`). The banner is controlled by the `preview:` block in `docs/_config.yml`.
- Version set to 2.0.0-preview.1 in `CITATION.cff`, the site configuration and the citation guide; the citation guide and About page now read the version from the site configuration.
- Added `.zenodo.json` archive metadata.
- Added a competing-interest disclosure to the About and Path A pages, a "Sponsored by Scentience" line with the Scentience mark in the footer, and the Scentience mark as the site icon.
- The banner's feedback link now opens the course feedback form at scentience.ai; GitHub issues remain open for reviewers who prefer them.
- Added a "Reviewers and contributors" section to the About page, a branded "page not found" page, and a one-line privacy note in the footer.
- Added "Open in Colab" badges to the eleven labs. On Colab, the six notebooks that read course data fetch only the data folder from the repository; elsewhere they run offline as before.
- Added Module 21, Continual learning, as a "coming soon" page.
- Added `tools/make_pdf.py`, which prints the site to a PDF edition with a cover, contents, bookmarks and page numbers.
- Archived on Zenodo with the DOI 10.5281/zenodo.25050635, set in the site configuration, `CITATION.cff` and the README; the PDF edition carries it on its cover.
- A `doi` setting in the site configuration switches the citation guide, About page and citation metadata to the archived wording once a DOI is assigned.

## v2.0.0 — prepared, unpublished (5 December 2026)

Prepared the current second edition as a versioned local release package. Added author/affiliation citation metadata, pinned direct computational dependencies, a file manifest and checksums. No DOI, publication date, Git release tag or public release has been assigned. The curriculum changes included in this edition are listed below.

## Coverage, alignment and applications (5 December 2026)

- Put Path A first on the home page, in the navigation and in every build-stage note; the reference build is labelled Path B throughout.
- Extended the independent build's coverage: a side-stream breath inlet tested with a breath simulator (Module 07, stage B5), sampler anatomy and delivery (Module 09), the systems around the base unit with a power budget (Module 10, stage B6), free volume and a four-step working model of sensing (Module 04), film deposition methods (Module 05), breath covariates and candidate marker families (Module 12), and two further design variants.
- Added "Two readers of one molecule" and "Models built to bridge the two" to Module 18, with short alignment notes in Modules 01, 13, 15, 17, 19 and 20.
- Added an API map, local and hosted model examples and a four-step application route to the ODK guide; corrected the API documentation link.
- Added an applications page of case studies, example-output figures for every lab, milestone pages with sharing, an author page, and citation and search metadata.
- Added a case-study note to ten modules, each linking to its case on the applications page.
- Added 45 original figures drawn by `tools/figures/coverage.py`, `applications.py`, `labs_gallery.py` and `course_maps.py`; every new reference was checked against its DOI record.
- Added a search description to every page.
- Added 81 further visuals to pages that were mostly text: diagrams and calculated or synthetic charts on the assessment, reference, glossary, syllabus, teaching, project, build-stage and ODK pages and in ten modules, and 18 "Did you know?" boxes, each a fact checked against its source with a small illustration (`tools/figures/spot.py`, `facts_core.py` and the `visuals_*.py` scripts). Every content page now has at least one visual.
- Added "ODK: Getting Started", a quick-start page apart from the course flow: the kit's capabilities, a guide to which API to use when, and ten applications that do not need the course, with four new figures (`tools/figures/odk_start.py`). It is the last entry in the menu and is linked from an "In a hurry?" box at the foot of the home page.

## Graduate curriculum and research integration (5 December 2026)

- Made the recommended Scentience ODK path and independent reference-build path explicit in every module, preserving the five parts, twenty modules and eleven labs.
- Clarified undergraduate prerequisites and shared experimental outcomes; added a reusable benchmark card and course-citation guide.
- Extended the reference build with sample storage/replay, cartridge replacement checks, acquisition and decision states, recovery validation and three design variants.
- Added ten original explanatory diagrams and plots, with four downloadable synthetic datasets, while retaining existing artwork.
- Expanded claim-linked scientific citations and optional library readings; separated peer-reviewed results, conference material, preprints and product documentation.

## ODK integration (5 December 2026)

The existing five-part scientific progression, twenty modules, B0–B9 build, eleven labs and robotics direction are retained. ODK activities now accompany them throughout the course.

- Expanded the ODK guide with app onboarding, eleven compound outputs, temperature and humidity, local export, development interfaces and edge/cloud model use.
- Added O0–O7 experiment checkpoints and a schedule alongside the established course; retained separate evidence requirements for kit, bench and synthetic work.
- Added an offline export-inspection notebook, explicit field mapping and labelled synthetic practice data.
- Updated ODK notes in modules, labs and notebooks; preserved the scientific calculations and existing artwork, updating only the two ODK workflow diagrams.
- Corrected assumptions about pressure availability, missing values, calibration, clock synchrony and model predictions. Generic reference-build methods remain distinct from Scentience internals.

## Second edition (December 2026)

The course is now titled **Foundations of Machine Olfaction** and is organised around one instrument, the reference build.

- New: "What you will build", a build track of ten stages (B0–B9), each with an acceptance test and a synthetic dataset, so the course can be followed with or without a bench.
- New: the ODK route. A ready-made kit, the Scentience Olfactory Development Kit, can stand in for the sensor from stage B5 on. Every stage, module and lab says what to do with one.
- New modules: Navigation by scent (17), Human–machine alignment in scent (18), Multimodal fusion (19). The two closing modules of the first edition are merged into System design and evidence (20).
- All modules rewritten for entry-level graduate readers, with typeset equations, an "In the build" box, a "Variants" box, self-check problems and key papers.
- Eleven labs, each a runnable notebook; most also accept a bench log or a kit recording. Three new labs cover search strategies, alignment with human ratings, and fusion of vision, gas and wind.
- About ninety diagrams and plots, all generated by scripts in `tools/figures/`, and 28 labelled synthetic datasets from `tools/datasets/`. Decorative images cut to the home page and one banner per part; the first edition's artwork and figures removed.
- Site: shared page layout, generated navigation, search, a link checker, and a licence.

## First edition (November 2026)

Eighteen modules, eight labs, annotated library.
