# Foundations of Machine Olfaction

**Build a chemical sensor from first principles, then teach a robot to use it.**

Read the course: https://kordelfrancetech.github.io/Machine-Olfaction-Course/

A graduate course by Kordel Kade France (Scentience) for students of mathematics, computer science, engineering and the physical sciences. It follows chemical sensing from the molecule to a calibrated reading and then onto a mobile robot, and ends with machines that find a smell, describe it in terms people share, and combine it with sight. **Path A**, recommended, uses the Scentience ODK, its app and its APIs. **Path B** builds an independent ionic-liquid electrochemical vapour sensor from purchased parts.

## What is in it

| Part | Where | What it is |
| --- | --- | --- |
| Path A · ODK | [docs/odk.md](docs/odk.md), [docs/odk-track.md](docs/odk-track.md) | App setup, an API map, first models and eight practical stages (O0–O7) alongside the scientific modules |
| ODK data exercise | [docs/odk-data.md](docs/odk-data.md) | A standalone notebook for inspecting exports, with labelled synthetic practice data |
| ODK quick start | [docs/odk-getting-started.md](docs/odk-getting-started.md) | A page apart from the course: what the kit does, which API to use when, and ten applications to try |
| Path B · The reference build | [docs/the-device.md](docs/the-device.md) | The independent instrument, its design values and where each comes from |
| Build track | [docs/build-ladder.md](docs/build-ladder.md), [docs/build/](docs/build/) | Ten stages (B0–B9), each with an acceptance test and a synthetic dataset |
| Applications | [docs/applications.md](docs/applications.md) | Case studies that map an engineering problem to modules, labs and both paths |
| Modules | [docs/modules/](docs/modules/index.md) | Twenty modules in five parts: foundations, the sensing element, the instrument, signals to meaning, olfaction for robots |
| Labs | [docs/labs/](docs/labs/index.md), [docs/assets/notebooks/](docs/assets/notebooks/) | Eleven computational labs as notebooks |
| Projects | [docs/projects/](docs/projects/index.md) | Design variants, a design dossier template, safe use |
| Milestones | [docs/milestones.md](docs/milestones.md) | Progress tracking and shareable milestone pages |
| Library | [docs/references/](docs/references/index.md) | Annotated reading routes and public datasets |

Every module offers two practical paths. **Path A · Scentience ODK (recommended)** uses the ready-to-use kit for app recording, environmental measurements, repeatability, SDK integration, robotics and OVLM evaluation. **Path B · Independent reference build** develops an instrument through B0–B9. Both retain the same scientific progression; the [course plan](docs/curriculum.md#odk-alongside-the-course) schedules one practical workload. Public data, replay and labelled synthetic datasets support laptop-only study. Undergraduate mathematics, chemistry, physics and computer science are assumed.

The reference build teaches public electrochemical methods; its materials and numerical targets do not describe ODK internals. The ODK route uses documented capabilities and student recordings, keeping Scentience-specific recipes, internal architecture and proprietary calibration data outside the curriculum.

The build is not a medical device and is never tested on people. Synthetic data are labelled as synthetic.

## Prepared release

Version **2.0.0-preview.1** (preview: under peer review and pilot study) is prepared for local review and has not been published or assigned a DOI. Author: **Kordel Kade France**, affiliation **Scentience**. [CITATION.cff](CITATION.cff) records the proposed citation. The release package records its working-tree snapshot and file hashes; its base Git commit alone does not identify the full prepared edition.

## Run the site on your own machine

```bash
cd docs
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000/.

## Regenerate figures, data and notebooks

Use `python3 -m pip install -r requirements.txt` for the direct dependencies used to validate this edition. A Jupyter interface can be installed separately; the lab scripts also run as ordinary Python.

```bash
python3 tools/figures/device.py          # and the other scripts in tools/figures/
python3 tools/make_build_data.py         # and the scripts in tools/datasets/
python3 tools/labs/make_notebooks.py     # lab scripts in tools/labs/ become notebooks
python3 tools/odk/make_notebook.py       # standalone ODK export-inspection exercise
python3 -m unittest discover -s tools/odk -p 'test_*.py'
python3 tools/check_links.py _site       # after a build: internal links, anchors, images
```

Every figure is drawn by a script; none is traced or copied from a publication.

## Cite or reproduce the course

Use the [citation guide](docs/references/citing-the-course.md) to identify the exact revision and sources you used. The [benchmark card](docs/benchmark-card.md) records a reproducible experiment and its limits.

## Found an error?

Open an issue with the erratum template. Say what the page says, what it should say, and how you know.

## Licence

Text, figures and datasets: CC BY-NC-SA 4.0. Code: MIT. See [LICENSE.md](LICENSE.md). Changes between editions are in [CHANGELOG.md](CHANGELOG.md).
