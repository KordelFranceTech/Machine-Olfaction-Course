"""Small illustrations for the "Did you know?" boxes.

A spot is a compact figure (about a third of the page width once placed) that
sits beside two or three sentences of text. Keep it to one idea: one bar chart,
one curve or one pictogram, with at most a dozen words on it.

    from spot import spot, save_spot
    fig, ax = spot()                     # a blank, axis-free canvas, x 0..6, y 0..4
    fig, ax = spot(axes=True)            # a small chart with visible axes
    save_spot(fig, 'fact-example', 'Short title', 'One-sentence description.')

Files are written to docs/assets/figures/ with the prefix the caller gives;
use `fact-` for every spot so they are easy to find.
"""
from style import *  # noqa: F401,F403
from style import figure, save

PINK = '#ff9ecf'      # accent of the fact box in docs/assets/main.scss
GREEN = '#a6e36e'


def spot(axes=False, size=(3.8, 2.6), xlim=(0, 6), ylim=(0, 4)):
    """Return (fig, ax) for a spot illustration. Text on a spot is 12 pt or larger: it is shown at about 270 px wide."""
    fig, ax = figure(size=size)
    if axes:
        ax.tick_params(labelsize=11)
        for side in ('top', 'right'):
            ax.spines[side].set_visible(False)
    else:
        ax.set(xlim=xlim, ylim=ylim)
        ax.axis('off')
    return fig, ax


def save_spot(fig, slug, title, description):
    if not slug.startswith('fact-'):
        raise ValueError('spot slugs start with "fact-"')
    save(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().split('\n')))
