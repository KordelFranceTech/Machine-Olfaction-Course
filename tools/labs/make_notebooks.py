"""Turn each lab script in tools/labs/ into a Jupyter notebook in docs/assets/notebooks/.

A lab script is plain Python in "percent" format:

    # %% [markdown]
    # # Lab 03: impedance and identifiability
    # Text of a markdown cell, one comment line per line.

    # %%
    import numpy as np          # a code cell

Run from the repository root:  python3 tools/labs/make_notebooks.py
Notebooks are written unexecuted, with no author or machine metadata.
"""
from pathlib import Path
import re
import sys

import nbformat
from nbformat.v4 import new_notebook, new_markdown_cell, new_code_cell

ROOT = Path(__file__).resolve().parents[2]
SRC = ROOT / 'tools' / 'labs'
OUT = ROOT / 'docs' / 'assets' / 'notebooks'


def cells(text):
    parts = re.split(r'^# %%(.*)$', text, flags=re.M)
    head = parts[0].strip()
    if head:
        yield 'code', head
    for tag, body in zip(parts[1::2], parts[2::2]):
        body = body.strip('\n')
        if not body.strip():
            continue
        if 'markdown' in tag:
            lines = [re.sub(r'^# ?', '', line) for line in body.splitlines()]
            yield 'markdown', '\n'.join(lines).strip()
        else:
            yield 'code', body.strip()


def convert(path):
    nb = new_notebook()
    nb.metadata = {'kernelspec': {'display_name': 'Python 3', 'language': 'python', 'name': 'python3'},
                   'language_info': {'name': 'python'}}
    for i, (kind, body) in enumerate(cells(path.read_text())):
        cell = new_markdown_cell(body) if kind == 'markdown' else new_code_cell(body)
        cell['id'] = '%s-%02d' % (path.stem.replace('_', '-')[:40], i)
        nb.cells.append(cell)
    target = OUT / (path.stem.replace('_', '-') + '.ipynb')
    nbformat.write(nb, str(target))
    return target, len(nb.cells)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    names = sys.argv[1:]
    scripts = sorted(p for p in SRC.glob('lab*.py') if not names or p.stem in names)
    for script in scripts:
        target, n = convert(script)
        print('wrote', target.relative_to(ROOT), n, 'cells')


if __name__ == '__main__':
    main()
