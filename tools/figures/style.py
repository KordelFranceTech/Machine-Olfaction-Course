"""Shared style and export helper for the course's teaching figures.

Run any figure script from the repository root, for example:

    python3 tools/figures/device.py

SVGs are written to docs/assets/figures/. PNG previews go to a temporary
directory (override with FIGURE_PREVIEW_DIR) and are not part of the site.
"""
from pathlib import Path
import html
import os
import re
import tempfile

os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'course-mpl-cache'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np  # noqa: F401  (re-exported for figure scripts)
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle, Polygon  # noqa: F401

ROOT = Path(os.environ.get('CURRICULUM_ROOT', Path(__file__).resolve().parents[2]))
OUT = ROOT / 'docs/assets/figures'
DATA = ROOT / 'docs/assets/data'
PREVIEW = Path(os.environ.get('FIGURE_PREVIEW_DIR', Path(tempfile.gettempdir()) / 'course-figure-previews'))
OUT.mkdir(parents=True, exist_ok=True)
PREVIEW.mkdir(parents=True, exist_ok=True)

BG = '#0c1419'; FG = '#e5edf0'; MUTED = '#aebec7'; GRID = '#33454e'
TEAL = '#56d9c9'; ORANGE = '#ffbe78'; BLUE = '#8dbdff'; PURPLE = '#c1a5ff'; RED = '#ff8f8f'

plt.rcParams.update({
    'figure.facecolor': BG, 'axes.facecolor': BG, 'savefig.facecolor': BG,
    'text.color': FG, 'axes.labelcolor': FG, 'xtick.color': MUTED, 'ytick.color': MUTED,
    'axes.edgecolor': GRID, 'grid.color': GRID, 'font.family': 'DejaVu Sans', 'font.size': 13,
    'axes.titlesize': 15, 'axes.titleweight': 'bold', 'axes.labelsize': 13,
    'legend.fontsize': 11, 'legend.facecolor': BG, 'legend.edgecolor': GRID,
    'svg.fonttype': 'none', 'svg.hashsalt': 'course-visuals', 'lines.linewidth': 2.5,
})


def figure(nrows=1, ncols=1, size=(10, 5.8), **kw):
    return plt.subplots(nrows, ncols, figsize=size, layout='constrained', **kw)


def diagram(title, size=(10, 5.8), xlim=(0, 10), ylim=(0, 6)):
    fig, ax = figure(size=size)
    ax.set(xlim=xlim, ylim=ylim)
    ax.axis('off')
    if title:
        ax.set_title(title, pad=14)
    return fig, ax


def box(ax, x, y, w, h, text, color=TEAL, fontsize=12, fill=BG, text_color=FG, lw=1.7):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.10',
                                facecolor=fill, edgecolor=color, linewidth=lw))
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center', fontsize=fontsize, color=text_color)


def arrow(ax, start, end, color=MUTED, label=None, lw=1.8, style='-|>', fontsize=11, dy=0.15):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle=style, mutation_scale=15, color=color, lw=lw))
    if label:
        ax.text((start[0] + end[0]) / 2, (start[1] + end[1]) / 2 + dy, label, ha='center',
                color=color, fontsize=fontsize)


def save(fig, slug, title, description):
    """Write an accessible SVG (title and description embedded) and a PNG preview."""
    svgpath = OUT / f'{slug}.svg'
    fig.savefig(svgpath, metadata={'Title': title, 'Description': description,
                                   'Creator': 'Original curriculum teaching figure', 'Date': None})
    svg = svgpath.read_text().replace("'DejaVu Sans'", "'DejaVu Sans', Arial, sans-serif")
    svg = re.sub(r'(<svg\b[^>]*)(>)',
                 lambda m: (m.group(1) + ' role="img" aria-labelledby="figure-title figure-description"'
                            + m.group(2) + '\n<title id="figure-title">' + html.escape(title)
                            + '</title>\n<desc id="figure-description">' + html.escape(description) + '</desc>'),
                 svg, count=1, flags=re.S)
    svgpath.write_text(svg)
    fig.savefig(PREVIEW / f'{slug}.png', dpi=110)
    plt.close(fig)
    print('wrote', svgpath.relative_to(ROOT))
