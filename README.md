# Electrochemical sensing and machine olfaction

Access the course site here: https://kordelfrancetech.github.io/Machine-Olfaction-Course/


A university-level engineering curriculum that follows a molecule from its environment through sampling, interfacial chemistry, electrical measurement, statistical inference, and a defensible decision.

**Start with the [course home](docs/index.md), [module directory](docs/modules/index.md), or [site map](docs/navigation.md).**

The course is designed for senior undergraduate students, beginning graduate students, and engineers entering chemical sensing from another discipline. It combines chemical engineering, electrochemistry, instrumentation, statistics, and machine learning. A learner with stronger preparation in one area can use the prerequisite links to enter another area without assuming that electronics, chemistry, and machine learning share the same vocabulary.

## Contents

| Location | Purpose |
| --- | --- |
| [docs/index.md](docs/index.md) | Learner-facing site entrance |
| [docs/curriculum.md](docs/curriculum.md) | Course tree, module sequence, schedules, and outcome coverage |
| [docs/modules/index.md](docs/modules/index.md) | Eighteen teaching modules organized into six subject groups |
| [docs/navigation.md](docs/navigation.md) | Complete site map and subject finder |
| [docs/projects/index.md](docs/projects/index.md) | Guided project routes and resource choices |
| [docs/labs/index.md](docs/labs/index.md) | Eight computational and engineering-design labs |
| [docs/design-studio.md](docs/design-studio.md) | Project-specific design questions and dossier |
| [docs/integrated-example.md](docs/integrated-example.md) | Executable concentration-to-decision signal chain |
| [docs/build-ladder.md](docs/build-ladder.md) | Staged physical demonstrator with acceptance tests |
| [docs/derivative-projects.md](docs/derivative-projects.md) | Nine nearby project proposals |
| [docs/responsible-innovation.md](docs/responsible-innovation.md) | Independent design provenance and scoped IP-review workflow |
| [docs/assessments/index.md](docs/assessments/index.md) | Problem sets, solutions, and assessment rubrics |
| [docs/references/index.md](docs/references/index.md) | Annotated public literature and reading routes |
| [docs/references/data-and-reproducibility.md](docs/references/data-and-reproducibility.md) | Dataset selection, provenance, and reproducibility |
| [docs/glossary.md](docs/glossary.md) | Shared terminology across disciplines |
| [docs/references/visual-guide.md](docs/references/visual-guide.md) | Original teaching diagrams and analytical plots |
| [visual-sources/README.md](visual-sources/README.md) | Reproducible figure-generation sources |
| [docs/math-reference.md](docs/math-reference.md) | Equations, assumptions, units, and numerical sanity checks |
| [docs/teaching-guide.md](docs/teaching-guide.md) | Instructor pacing and facilitation |
| [docs/_config.yml](docs/_config.yml) | Minima theme, rendering, and menu settings |
| [docs/assets/main.scss](docs/assets/main.scss) | Black background, Avenir typography, teal links, and dark code styling |

## How to read the material

Each module moves from an intuitive question to an explicit model, then tests where that model fails. Exercises ask for numerical answers and an explanation of whether the answer is meaningful. Experimental and clinical results are attributed to their original public sources. Teaching examples use invented parameters and are labeled accordingly; they are not measurements from a commercial device.

All curriculum and maintainer documents are Markdown. Original SVG figures support every module and lab; captions identify assumptions and distinguish synthetic examples from measurements. The [visual guide](docs/references/visual-guide.md) provides an illustrated-topic index. Four support files enable the requested Minima theme: `docs/_config.yml`, `docs/assets/main.scss`, and header/footer includes in `docs/_includes/`. Code and data needed for the introductory labs appear inside Markdown code blocks and tables. Equations use text notation that remains legible without a JavaScript mathematics renderer. Navigation uses relative Markdown links, suitable for reading in a repository and for conversion by GitHub Pages. Every learner page has a common menu, breadcrumbs where applicable, and return links. Long pages have collapsible contents; modules, labs, and project lessons have previous/next links. The module, lab, project, and library hubs support both sequential study and topic browsing.

## Publication boundary

`docs/` is the complete learner-facing publication directory. For the cleanest release, copy only `docs/` into a new publishing repository and select that repository's `/docs` directory as the Pages source. The maintainer documents in this directory can remain local. There is no requirement to copy the enclosing workspace.

This visual update changes local source files only. Hosting and access settings are managed separately in the publishing repository.

The material explains public scientific principles. It does not specify a commercial formulation, a product's operating settings, or a production manufacturing process. No open-source license or redistribution rights have been assigned to the original course text; the owner can choose those separately. External publications and datasets retain their own terms.

Research checked: **22 November 2026**. This is a curated educational synthesis, not an exhaustive systematic review or a claim that every cited technology has achieved field deployment.
