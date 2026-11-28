# Reproducing the original teaching figures

These sources generate the course's 23 original SVG diagrams and plots. A separate [hero-art record](hero.md) documents the AI-generated landing-page illustration; it is not reproduced by the plotting scripts. They visualize public textbook relationships, conceptual distinctions, or explicitly synthetic examples. No external illustration or dataset is copied. Scientific references remain in the adjacent lessons; the [visual guide](../docs/references/visual-guide.md) connects each figure to its learning context.

All source code is kept in Markdown. The generated SVG files live in `docs/assets/figures/` and are ordinary static site assets. They include a title and description, contain no scripts or remote dependencies, and retain selectable text. They can be opened at full size from the linked images in the course. No new redistribution license has been assigned to the course artwork.

## Regenerate

Use Python 3 with NumPy and Matplotlib. The checked environment used NumPy 1.24.1 and Matplotlib 3.9.4. From the repository root, run this block to extract the scripts into a temporary directory and execute them. It rewrites the original SVG assets; run it on a clean working tree or inspect the resulting diff. The scripts also write temporary PNG previews outside the repository. The default helper uses `/private/tmp` on macOS; change those temporary-cache/preview paths in `style.md` if working on another platform.

```python
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile

root = Path.cwd()
names = ['style', 'foundations', 'instruments', 'learning', 'overview']
with tempfile.TemporaryDirectory(prefix='course-figures-') as directory:
    work = Path(directory)
    for name in names:
        text = (root / 'visual-sources' / (name + '.md')).read_text()
        code = re.search(r'```python\n(.*?)\n```', text, re.S).group(1)
        (work / (name + '.py')).write_text(code + '\n')
    env = dict(os.environ, CURRICULUM_ROOT=str(root))
    for name in names[1:]:
        subprocess.run([sys.executable, str(work / (name + '.py'))],
                       cwd=root, env=env, check=True)
```

## What to check after editing

Check numerical assertions, assumptions, labels, units, axis limits, legend meaning, and the corresponding lesson caption. Inspect the PNG previews and rendered site at a narrow width; a formula can be correct while its diagram remains misleading. Ensure SVG image links still work from nested pages and from the chosen Pages path prefix.

The overview generator executes the existing integrated-example code to plot that model. If its variables or function interfaces change, update the generator alongside the lesson. Do not reinterpret model parameters as measured device specifications. Reused figures in labs are explicitly labeled when their numerical parameters differ from the lab's calculation.

Visual revision: **28 November 2026**. This revision does not change the literature-review checkpoint or represent new experimental evidence.

## Validation for this revision

All generation scripts completed with their numerical assertions. The 23 SVGs parsed successfully, include accessible titles/descriptions, and contain no scripts or external asset references. The independent scientific review found no blocking equation, interpretation, or content-boundary issue.

Both a project-prefix and a domain-root Jekyll build passed: 50 pages, 2,024 internal page/asset references, and 33 image placements, with no missing target or fragment. Every one of the 18 modules and eight labs has a teaching visual. The landing page has three visuals, including the original hero image. Representative local browser inspection verified hero placement and SVG font fallbacks at the available narrow viewport. This was not an exhaustive accessibility or cross-browser audit. No hosted deployment was performed for this update.
