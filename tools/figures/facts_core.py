"""Spot illustrations for the "Did you know?" boxes on the course-level pages.

Run from the repository root:  python3 tools/figures/facts_core.py
"""
from spot import *  # noqa: F401,F403
from spot import spot, save_spot


def smell_switch_off():
    """Hydrogen sulfide: where smell starts and where it stops. Values from the OSHA hazard table."""
    fig, ax = spot(axes=True)
    ax.set_xscale('log')
    ax.set(xlim=(0.003, 1000), ylim=(0, 1))
    ax.yaxis.set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.axvspan(0.01, 1.5, ymin=0.08, ymax=0.46, color=TEAL, alpha=0.85, lw=0)
    ax.text(0.12, 0.56, 'smell first\nnoticed', ha='center', color=TEAL, fontsize=12.5)
    ax.axvline(100, ymin=0.08, ymax=0.62, color=RED, lw=3)
    ax.text(60, 0.70, 'smell lost\nin 2–15 min', ha='center', color=RED, fontsize=12.5)
    ax.set_xticks([0.01, 1, 100])
    ax.set_xticklabels(['0.01', '1', '100'])
    ax.minorticks_off()
    ax.set_xlabel('hydrogen sulfide in air (ppm)', fontsize=12)
    ax.tick_params(labelsize=12)
    save_spot(fig, 'fact-smell-switch-off', 'Hydrogen sulfide: smell starts near 0.01 ppm and is lost at 100 ppm',
              'A logarithmic concentration axis. A band from 0.01 to 1.5 parts per million marks where the smell is '
              'first noticed; a line at 100 parts per million marks where the sense of smell is lost within 2 to 15 minutes.')


def smell_switches_on_sight():
    """A mosquito's three cues in the order it uses them (van Breugel et al. 2015)."""
    fig, ax = spot()
    steps = [(1.0, 'smell', 'CO₂ plume', TEAL), (3.0, 'sight', 'a visible shape', ORANGE), (5.0, 'heat', 'close by', RED)]
    for x, head, sub, color in steps:
        ax.add_patch(Circle((x, 2.45), 0.62, facecolor=BG, edgecolor=color, linewidth=3))
        ax.text(x, 2.45, head, ha='center', va='center', fontsize=13, color=color, fontweight='bold')
        ax.text(x, 1.35, sub, ha='center', va='center', fontsize=12, color=FG)
    for x in (1.72, 3.72):
        ax.add_patch(FancyArrowPatch((x, 2.45), (x + 0.56, 2.45), arrowstyle='-|>', mutation_scale=16, color=MUTED, lw=2))
    ax.text(3.0, 3.55, 'smell switches on the search by sight', ha='center', fontsize=12.5, color=FG)
    ax.text(3.0, 0.5, 'far  →  near', ha='center', fontsize=12, color=MUTED)
    save_spot(fig, 'fact-smell-switches-on-sight', 'A mosquito uses smell, then sight, then heat',
              'Three circles in a row joined by arrows: smell, a carbon dioxide plume; sight, a visible shape; heat, close by. '
              'Smell switches on the search by sight, from far to near.')


if __name__ == '__main__':
    smell_switch_off()
    smell_switches_on_sight()
