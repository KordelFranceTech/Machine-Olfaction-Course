"""Figures for the course-level pages that had none (About, Projects).

Run from the repository root:  python3 tools/figures/visuals_core.py
"""
from style import *  # noqa: F401,F403
from style import figure, diagram, box, arrow, save

GREEN = '#a6e36e'
YELLOW = '#ffd166'


def _save(fig, slug, title, description):
    save(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().split('\n')))


def course_in_numbers():
    fig, ax = diagram(None, size=(10, 2.9), xlim=(0, 10), ylim=(0, 3))
    tiles = [('20', 'modules\nin five parts', TEAL), ('11', 'labs, each with\na notebook', BLUE),
             ('2', 'practical paths:\nODK or own build', GREEN), ('10', 'application\ncase studies', YELLOW),
             ('14', 'milestones\nto share', PURPLE)]
    w = 1.84
    for i, (n, label, color) in enumerate(tiles):
        x = 0.12 + i * (w + 0.14)
        ax.add_patch(FancyBboxPatch((x, 0.15), w, 2.7, boxstyle='round,pad=0.02,rounding_size=0.12',
                                    facecolor=BG, edgecolor=GRID, linewidth=1.4))
        ax.text(x + w / 2, 1.95, n, ha='center', va='center', fontsize=46, fontweight='bold', color=color)
        ax.text(x + w / 2, 0.75, label, ha='center', va='center', fontsize=12.5, color=FG, linespacing=1.35)
    _save(fig, 'about-course-in-numbers', 'The course in numbers',
          'Five tiles: 20 modules in five parts; 11 labs, each with a notebook; 2 practical paths, the ODK or your own '
          'build; 10 application case studies; 14 milestones to share.')


def one_change():
    """A project as one controlled comparison. Synthetic, seeded data."""
    rng = np.random.default_rng(11)
    fig, (a, b) = figure(1, 2, size=(10, 4.6), gridspec_kw={'width_ratios': [1.25, 1]})
    a.set(xlim=(0, 6), ylim=(0, 6)); a.axis('off')
    a.set_title('One project, one controlled change', pad=10)
    steps = [('A working instrument', 'Path A kit or Path B build', TEAL),
             ('Change one thing', 'everything else held fixed', ORANGE),
             ('Run the same test on both', 'repeated, in mixed order', BLUE),
             ('Report the difference', 'with its spread', PURPLE)]
    y = 5.05
    for i, (head, sub, color) in enumerate(steps):
        a.add_patch(FancyBboxPatch((0.5, y - 0.52), 5.0, 1.04, boxstyle='round,pad=0.02,rounding_size=0.10',
                                    facecolor=BG, edgecolor=color, linewidth=1.7))
        a.text(3.0, y + 0.16, head, ha='center', va='center', fontsize=13, color=FG, fontweight='bold')
        a.text(3.0, y - 0.24, sub, ha='center', va='center', fontsize=11.5, color=MUTED)
        if i < len(steps) - 1:
            arrow(a, (3.0, y - 0.58), (3.0, y - 0.92), color=MUTED)
        y -= 1.5
    base = 8.0 + rng.normal(0, 0.45, 6)
    var = 5.6 + rng.normal(0, 0.45, 6)
    for x0, vals, color in ((0, base, TEAL), (1, var, ORANGE)):
        b.scatter(x0 + rng.uniform(-0.09, 0.09, vals.size), vals, s=46, color=color, alpha=0.9, zorder=3)
        m, s = vals.mean(), vals.std(ddof=1)
        b.errorbar(x0 + 0.28, m, yerr=s, color=FG, capsize=5, lw=1.8, marker='_', ms=14, zorder=4)
    b.set_xticks([0, 1]); b.set_xticklabels(['baseline', 'one change'], fontsize=12.5)
    b.set(xlim=(-0.55, 1.75), ylim=(3.5, 10), ylabel='time to 90 % of the response (s)')
    b.set_title('The comparison', pad=10)
    b.grid(axis='y', alpha=0.5)
    b.annotate('', xy=(1.56, var.mean()), xytext=(1.56, base.mean()),
               arrowprops=dict(arrowstyle='<->', color=MUTED, lw=1.5))
    b.text(1.5, (base.mean() + var.mean()) / 2, 'difference', ha='right', va='center', color=MUTED, fontsize=11.5)
    for side in ('top', 'right'):
        b.spines[side].set_visible(False)
    _save(fig, 'projects-one-change', 'A project is one controlled change and one comparison',
          'Left, four steps: a working instrument, change one thing, run the same test on both, report the difference '
          'with its spread. Right, synthetic response times for six repeats of a baseline near 8 seconds and of a changed '
          'design near 5.6 seconds, each with its mean and standard deviation.')
    return base, var


if __name__ == '__main__':
    course_in_numbers()
    b, v = one_change()
    print('baseline %.2f ± %.2f s, variant %.2f ± %.2f s' % (b.mean(), b.std(ddof=1), v.mean(), v.std(ddof=1)))
