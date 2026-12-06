# Foundations of Machine Olfaction

**Build a chemical sensor from first principles, then teach a robot to use it.**

Read the course: https://kordelfrancetech.github.io/Machine-Olfaction-Course/

An entry-level graduate course for students of mathematics, computer science, engineering and the physical sciences. It follows one instrument, an ionic-liquid electrochemical vapour sensor, from the molecule to a calibrated reading, and then onto a mobile robot.

## What is in it

| Part | Where | What it is |
| --- | --- | --- |
| The reference build | [docs/the-device.md](docs/the-device.md) | The instrument, its design values and where each comes from |
| Build track | [docs/build-ladder.md](docs/build-ladder.md), [docs/build/](docs/build/) | Ten stages, each with an acceptance test and a synthetic dataset |
| ODK route | [docs/odk.md](docs/odk.md) | The same experiments on a ready-made kit, the Scentience Olfactory Development Kit, with no sensor to build |
| Modules | [docs/modules/](docs/modules/index.md) | Twenty modules in five parts: foundations, the sensing element, the instrument, signals to meaning, olfaction for robots |
| Labs | [docs/labs/](docs/labs/index.md), [docs/assets/notebooks/](docs/assets/notebooks/) | Eleven computational labs as notebooks |
| Projects | [docs/projects/](docs/projects/index.md) | Design variants, a design dossier template, safe use |
| Library | [docs/references/](docs/references/index.md) | Annotated reading routes and public datasets |

There are three ways through. With a bench and a potentiostat, follow the build track and read each module before its stage. With a Scentience Olfactory Development Kit, skip the sensor build and record with the kit from stage B5 on. With only a laptop, read the modules and do each stage's analysis on its synthetic dataset.

The build is not a medical device and is never tested on people. Synthetic data are labelled as synthetic.

## Run the site on your own machine

```bash
cd docs
bundle install
bundle exec jekyll serve
```

Then open http://localhost:4000/.

## Regenerate figures, data and notebooks

Python 3 with NumPy, SciPy, pandas, Matplotlib and nbformat.

```bash
python3 tools/figures/device.py          # and the other scripts in tools/figures/
python3 tools/make_build_data.py         # and the scripts in tools/datasets/
python3 tools/labs/make_notebooks.py     # lab scripts in tools/labs/ become notebooks
python3 tools/check_links.py _site       # after a build: internal links, anchors, images
```

Every figure is drawn by a script; none is traced or copied from a publication.

## Found an error?

Open an issue with the erratum template. Say what the page says, what it should say, and how you know.

## Licence

Text, figures and datasets: CC BY-NC-SA 4.0. Code: MIT. See [LICENSE.md](LICENSE.md). Changes between editions are in [CHANGELOG.md](CHANGELOG.md).
