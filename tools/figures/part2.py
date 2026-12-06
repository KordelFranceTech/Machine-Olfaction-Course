"""Figures for Part 2: Module 04 (electrode interfaces) and Module 06 (electrochemical methods).

    python3 tools/figures/part2.py

Slugs are prefixed m04- and m06-. Curves that look like instrument output are either read from the
synthetic build datasets in docs/assets/data/build/ or calculated from the models stated on the pages;
none of them is a measurement. Every number quoted on the two pages is recomputed and asserted here.
"""
import csv
import numpy as np
from matplotlib.patches import Wedge
from style import (figure, save, DATA, Rectangle, Circle, FancyArrowPatch,
                   BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED)

BUILD = DATA / 'build'
GOLD, GOLD_FILL, SUBSTRATE, SILVER = '#d9b44a', '#4a3f1c', '#1b2a32', '#cfd8dc'
F, R, T = 96485.0, 8.314, 298.15

# Design values of the reference build (docs/the-device.md and stages B2, B3)
AREA = 1.26e-5                 # m2, 4 mm gold disc of the three-electrode chip
D_O2, D_SUPEROXIDE = 7.3e-10, 2.7e-10      # m2/s in [EMIM][NTf2], Buzzeo et al. 2003
C_AIR = 0.21 * 3.9             # mol/m3 of oxygen in the film under air (assumed solubility, see stage B3)
K_CELL, KAPPA, CONTACTS = 8.16, 0.91, 2.1  # 1/m, S/m, ohm
Q_CPE, ALPHA = 4.5e-7, 0.90    # constant-phase element of film_1 in b2-impedance.csv
R_SERIES = K_CELL / KAPPA + CONTACTS


def read(name):
    with (BUILD / name).open() as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith('#')))


def double_arrow(ax, start, end, color=FG, lw=1.3):
    ax.add_patch(FancyArrowPatch(start, end, arrowstyle='<|-|>', mutation_scale=11, color=color, lw=lw,
                                 shrinkA=0, shrinkB=0))


# ------------------------------------------------------------------ Module 04: ion layering
def ion_layering():
    """Schematic of the double layer in a dilute electrolyte and in an ionic liquid at small and large voltage."""
    fig, axes = figure(2, 3, size=(10.5, 6.6), gridspec_kw={'height_ratios': [2.5, 1]})
    rows, pitch, radius, dx = 8, 0.78, 0.35, 0.675
    xs = 0.42 + dx * np.arange(7)
    height = rows * pitch + 0.2

    def electrode(ax, charges):
        ax.add_patch(Rectangle((-1.05, 0), 1.05, height, facecolor=GOLD_FILL, edgecolor=GOLD, lw=1.2))
        cols = 1 if charges <= 6 else 2
        per = charges // cols
        for c in range(cols):
            x = -0.52 if cols == 1 else (-0.76, -0.30)[c]
            for y in np.linspace(height / (per + 1), height * per / (per + 1), per):
                ax.text(x, y, '−', color=FG, fontsize=13, ha='center', va='center', fontweight='bold')
        ax.text(-0.52, height + 0.18, 'gold', color=GOLD, fontsize=10.5, ha='center', va='bottom')

    def ion(ax, x, y, positive, r=radius):
        ax.add_patch(Circle((x, y), r, facecolor=ORANGE if positive else BLUE, edgecolor=BG, lw=0.8))
        ax.text(x, y, '+' if positive else '−', color=BG, fontsize=9.5 if r > 0.3 else 8, ha='center',
                va='center', fontweight='bold')

    def packed(ax, cations_per_layer, anion_rows):
        """Draw hexagonally packed layers. anion_rows[j] lists which of the eight sites in layer j hold anions."""
        net = []
        for j, x in enumerate(xs):
            offset = 0.5 * pitch if j % 2 else 0.0
            for k in range(rows):
                ion(ax, x, 0.1 + radius + offset * 0.9 + k * pitch * 0.94, k not in anion_rows[j])
            assert rows - len(anion_rows[j]) == cations_per_layer[j]
            net.append(cations_per_layer[j] - len(anion_rows[j]))
        return net

    for ax in axes[0]:
        ax.set(xlim=(-1.15, 5.0), ylim=(-0.1, height + 0.75), aspect='equal')
        ax.axis('off')

    # (a) dilute electrolyte: few ions, much solvent, a smooth excess of counter-ions
    ax = axes[0, 0]
    electrode(ax, 4)
    rng = np.random.default_rng(41)
    gx, gy = np.meshgrid(np.arange(0.2, 4.9, 0.33), np.arange(0.2, height, 0.33))
    gx = gx + 0.08 * rng.standard_normal(gx.shape); gy = gy + 0.08 * rng.standard_normal(gy.shape)
    ax.scatter(gx, gy, s=5, color=GRID, zorder=0)
    cations = [(0.34, 5.35), (0.34, 2.25), (1.05, 3.85), (1.45, 0.95), (2.2, 5.55), (2.55, 2.7), (3.75, 4.3), (4.3, 1.3)]
    anions = [(2.9, 0.8), (3.3, 5.75), (4.2, 2.9), (4.55, 5.2)]
    for x, y in cations:
        ax.add_patch(Circle((x, y), 0.34, facecolor=BG, edgecolor=GRID, lw=1.0))
        ion(ax, x, y, True, r=0.2)
    for x, y in anions:
        ax.add_patch(Circle((x, y), 0.34, facecolor=BG, edgecolor=GRID, lw=1.0))
        ion(ax, x, y, False, r=0.2)
    assert len(cations) - len(anions) == 4
    ax.set_title('Dilute electrolyte', fontsize=12.5)

    # (b) ionic liquid at small voltage: the first layer over-screens, the next over-corrects
    low = packed(axes[0, 1], [7, 2, 5, 4, 4, 4, 4],
                 [[3], [0, 2, 3, 5, 6, 7], [1, 4, 6], [0, 2, 4, 6], [1, 3, 5, 7], [0, 2, 4, 6], [1, 3, 5, 7]])
    electrode(axes[0, 1], 4)
    axes[0, 1].set_title('Ionic liquid, small voltage:\noverscreening', fontsize=12.5)
    assert low == [6, -4, 2, 0, 0, 0, 0] and sum(low) == 4

    # (c) ionic liquid at large voltage: one layer cannot hold enough charge, so counter-ions crowd
    high = packed(axes[0, 2], [8, 7, 2, 5, 4, 4, 4],
                  [[], [4], [0, 2, 3, 5, 6, 7], [1, 4, 6], [0, 2, 4, 6], [1, 3, 5, 7], [0, 2, 4, 6]])
    electrode(axes[0, 2], 12)
    axes[0, 2].set_title('Ionic liquid, large voltage:\ncrowding', fontsize=12.5)
    assert high == [8, 6, -4, 2, 0, 0, 0] and sum(high) == 12

    # lower row: what each picture means for the charge
    ax = axes[1, 0]
    z = np.linspace(0, 5, 200)
    ax.fill_between(z, 4 * np.exp(-z / 1.3), color=ORANGE, alpha=0.55, lw=0)
    ax.plot(z, 4 * np.exp(-z / 1.3), color=ORANGE, lw=2)
    ax.set(xlim=(-1.15, 5.0), ylim=(-0.4, 5.6), xlabel='distance from the gold', ylabel='excess charge',
           xticks=[], yticks=[0])
    ax.text(4.9, 4.9, 'fades smoothly over\nthe Debye length', color=MUTED, fontsize=10, ha='right', va='top')
    for ax, net, level, line_label in [
            (axes[1, 1], low, 4, 'the gold holds 4; the first layer holds 6'),
            (axes[1, 2], high, 8, 'a full layer holds 8; the gold holds 12')]:
        ax.bar(xs, net, width=0.5, color=[ORANGE if v > 0 else BLUE for v in net])
        ax.axhline(0, color=MUTED, lw=1.0)
        ax.axhline(level, color=FG, lw=1.2, ls=(0, (4, 3)))
        ax.text(4.9, max(level, max(net)) + 0.5, line_label, color=FG, fontsize=10, ha='right', va='bottom')
        ax.set(xlim=(-1.15, 5.0), ylim=(-6.5, 11.5), xlabel='layer of ions, counted from the gold',
               xticks=xs, xticklabels=[str(n) for n in range(1, 8)], yticks=[-4, 0, 4, 8])
    axes[1, 1].set_ylabel('net charge\nper layer')
    for ax in axes[1]:
        ax.tick_params(labelsize=10)
        ax.xaxis.label.set_size(10.5); ax.yaxis.label.set_size(10.5)
    save(fig, 'm04-ion-layering', 'The double layer in a dilute electrolyte and in an ionic liquid',
         'Schematic, three cases side by side, each with a negatively charged gold surface on the left. Dilute '
         'electrolyte: a few solvated ions among many solvent molecules, with an excess of positive ions that '
         'fades smoothly with distance. Ionic liquid at small voltage: ions are packed with no solvent; the '
         'first layer holds six net positive charges against four on the gold, the second layer is net '
         'negative by four and the third net positive by two, an oscillation called overscreening. Ionic '
         'liquid at large voltage: twelve charges on the gold exceed the eight that one full layer can hold, '
         'so positive ions fill the first layer and most of the second before the oscillation starts; this is '
         'crowding. Drawn after the theory of Bazant, Storey and Kornyshev (2011); ion counts are illustrative.')


# ------------------------------------------------------------------ Module 04: two terminals or three
def electrode_layouts():
    fig, axes = figure(2, 2, size=(10.5, 7.6), gridspec_kw={'height_ratios': [1.5, 1]})
    for ax in axes[0]:
        ax.set(xlim=(0.6, 9.4), ylim=(0, 7.2), aspect='equal'); ax.axis('off')
        ax.add_patch(Rectangle((1.6, 0.25), 6.8, 6.7, facecolor=SUBSTRATE, edgecolor=GRID, lw=1.2))

    # interdigitated chip
    ax = axes[0, 0]
    ax.add_patch(Circle((5, 4.3), 2.35, facecolor=TEAL, alpha=0.16, edgecolor='none'))
    ax.add_patch(Circle((5, 4.3), 2.35, facecolor='none', edgecolor=TEAL, lw=1.3))
    ax.add_patch(Rectangle((3.25, 2.95), 0.2, 2.7, facecolor=ORANGE))
    ax.add_patch(Rectangle((6.55, 2.95), 0.2, 2.7, facecolor=BLUE))
    for k in range(11):
        y = 3.0 + 0.25 * k
        if k % 2 == 0:
            ax.add_patch(Rectangle((3.45, y), 2.85, 0.12, facecolor=ORANGE))
        else:
            ax.add_patch(Rectangle((3.7, y), 2.85, 0.12, facecolor=BLUE))
    for x, color, label in [(3.25, ORANGE, 'comb 1'), (6.55, BLUE, 'comb 2')]:
        ax.add_patch(Rectangle((x, 1.4), 0.2, 1.6, facecolor=color))
        ax.add_patch(Rectangle((x - 0.4, 0.55), 1.0, 0.85, facecolor=color))
        ax.text(x + 0.1, 0.97, label, color=BG, fontsize=9.5, ha='center', va='center', fontweight='bold')
    ax.text(5, 6.25, 'film', color=TEAL, fontsize=11, ha='center', va='center')
    ax.set_title('Two terminals: interdigitated chip', fontsize=13)

    # three-electrode chip
    ax = axes[0, 1]
    ax.add_patch(Circle((5, 4.3), 2.45, facecolor=TEAL, alpha=0.16, edgecolor='none'))
    ax.add_patch(Circle((5, 4.3), 2.45, facecolor='none', edgecolor=TEAL, lw=1.3))
    ax.add_patch(Circle((5, 4.3), 1.0, facecolor=ORANGE))
    ax.add_patch(Wedge((5, 4.3), 2.0, -58, 208, width=0.45, facecolor=BLUE))
    ax.add_patch(Wedge((5, 4.3), 2.0, 222, 256, width=0.45, facecolor=SILVER))
    ax.text(5, 4.3, 'working\n(gold)', color=BG, fontsize=10, ha='center', va='center', fontweight='bold')
    ax.text(5, 6.07, 'counter', color=BG, fontsize=10, ha='center', va='center', fontweight='bold')
    for x, top, color, label in [(4.0, 2.72, SILVER, 'ref'), (5.0, 3.35, ORANGE, 'work'), (6.0, 2.78, BLUE, 'ctr')]:
        ax.add_patch(Rectangle((x - 0.07, 1.4), 0.14, top - 1.4, facecolor=color))
        ax.add_patch(Rectangle((x - 0.42, 0.55), 0.84, 0.85, facecolor=color))
        ax.text(x, 0.97, label, color=BG, fontsize=9.5, ha='center', va='center', fontweight='bold')
    ax.annotate('quasi-reference\n(silver)', xy=(3.95, 2.75), xytext=(1.75, 1.95), color=SILVER, fontsize=10,
                ha='left', va='center', arrowprops=dict(arrowstyle='-', color=SILVER, lw=1.0))
    ax.set_title('Three electrodes: disc, counter, reference', fontsize=13)

    # potential along the current path
    for ax in axes[1]:
        ax.set(xlim=(0, 10), ylim=(0, 5.4)); ax.axis('off')
        ax.add_patch(Rectangle((2.6, 0.55), 4.8, 4.5, facecolor=TEAL, alpha=0.10, edgecolor='none'))
        ax.text(5.0, 0.25, 'film', color=TEAL, fontsize=10.5, ha='center', va='center')
    path_x = [0.7, 2.6, 2.6, 7.4, 7.4, 9.3]
    ax = axes[1, 0]
    ax.plot(path_x, [4.5, 4.5, 3.3, 2.6, 1.2, 1.2], color=FG, lw=2.2)
    ax.text(1.65, 0.25, 'comb 1', color=ORANGE, fontsize=10.5, ha='center', va='center')
    ax.text(8.35, 0.25, 'comb 2', color=BLUE, fontsize=10.5, ha='center', va='center')
    double_arrow(ax, (2.25, 3.3), (2.25, 4.5), color=ORANGE)
    ax.text(2.1, 3.9, r'$\Delta\phi_1$', color=ORANGE, fontsize=12, ha='right', va='center')
    ax.text(5.0, 3.28, r'$iR_\mathrm{film}$', color=TEAL, fontsize=12, ha='center', va='center')
    double_arrow(ax, (7.75, 1.2), (7.75, 2.6), color=BLUE)
    ax.text(7.9, 1.9, r'$\Delta\phi_2$', color=BLUE, fontsize=12, ha='left', va='center')
    ax.text(5.0, 1.35, 'the instrument sets the sum;\nthe split is unknown', color=MUTED, fontsize=10.5,
            ha='center', va='center')
    ax.set_title('Potential along the current path', fontsize=12, pad=4)

    ax = axes[1, 1]
    ax.plot(path_x[:4], [4.5, 4.5, 3.3, 2.6], color=FG, lw=2.2)
    for y_end, style in [(1.0, '-'), (1.7, (0, (4, 3)))]:
        ax.plot([7.4, 7.4, 9.3], [2.6, y_end, y_end], color=FG if style == '-' else MUTED, lw=2.2 if style == '-' else 1.6,
                ls=style)
    ax.text(1.65, 0.25, 'working', color=ORANGE, fontsize=10.5, ha='center', va='center')
    ax.text(8.35, 0.25, 'counter', color=BLUE, fontsize=10.5, ha='center', va='center')
    ax.plot([3.5], [3.17], 'o', color=SILVER, ms=8)
    ax.plot([3.5, 3.5], [3.17, 0.75], color=SILVER, lw=1.2, ls=(0, (2, 2)))
    ax.text(3.72, 0.72, 'reference senses the film\nhere; a quasi-reference\nadds a drifting offset', color=SILVER,
            fontsize=10, ha='left', va='bottom')
    double_arrow(ax, (2.25, 3.3), (2.25, 4.5), color=ORANGE)
    ax.text(2.1, 3.9, 'held', color=ORANGE, fontsize=11, ha='right', va='center')
    ax.text(8.35, 1.35, 'floats', color=BLUE, fontsize=11, ha='center', va='center')
    ax.text(5.6, 4.35, 'the instrument holds the working\ninterface; the counter goes\nwhere the current needs it',
            color=MUTED, fontsize=10.5, ha='center', va='center')
    ax.set_title('Potential along the current path', fontsize=12, pad=4)
    save(fig, 'm04-electrode-layouts', 'Two-terminal interdigitated chip against a three-electrode chip',
         'Four panels. Top left: plan view of an interdigitated chip, two interleaved gold combs 1 and 2 under '
         'a round film, each comb wired to one contact pad. Top right: plan view of a three-electrode chip, a '
         'gold working disc surrounded by a counter arc and a short silver quasi-reference arc, each wired to '
         'its own pad. Bottom left: potential along the current path of the two-terminal chip falls in three '
         'parts, a step at comb 1, a slope across the film and a step at comb 2; the instrument sets only the '
         'sum. Bottom right: with three electrodes the reference senses the film beside the working electrode, '
         'so the step at the working interface is held, while the counter electrode floats to whatever '
         'potential passes the current.')


# ------------------------------------------------------------------ Module 04: cell constant
def ellipk(k):
    """Complete elliptic integral of the first kind, modulus k, by the arithmetic-geometric mean."""
    a, b = 1.0, np.sqrt(1.0 - np.asarray(k, float) ** 2)
    for _ in range(40):
        a, b = (a + b) / 2, np.sqrt(a * b)
    return np.pi / (2 * a)


def cell_constant_factor(ratio):
    """K_cell (N - 1) L for an interdigitated electrode with N > 2 fingers; ratio = w / (w + s).
    Olthuis, Streekstra & Bergveld 1995, equation 11."""
    k = np.cos(np.pi / 2 * np.asarray(ratio, float))
    return 2 * ellipk(k) / ellipk(np.sqrt(1 - k ** 2))


def cell_constant():
    assert abs(ellipk(0.0) - np.pi / 2) < 1e-12 and abs(ellipk(0.5) - 1.685750) < 1e-6
    assert abs(cell_constant_factor(0.5) - 2.0) < 1e-9
    predicted = cell_constant_factor(0.5) / ((50 - 1) * 4.3e-3)        # datasheet example: 50 fingers, 4.3 mm
    shortfall = 1 - K_CELL / predicted
    assert abs(predicted - 9.49) < 0.01 and abs(shortfall - 0.14) < 0.005
    assert abs(57.7 * 0.1413 - K_CELL) < 0.01 and abs(K_CELL / KAPPA - 8.97) < 0.01
    assert abs(K_CELL / 1.55 - 5.26) < 0.01                             # [EMIM][BF4], 15.5 mS/cm
    assert abs(np.exp(-np.pi) - 0.043) < 0.001                          # field left one pitch above the fingers

    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.6), gridspec_kw={'width_ratios': [1.2, 1]})
    ax.set(xlim=(0.6, 9.9), ylim=(0, 8.3)); ax.axis('off')
    centres = 2.2 + 1.0 * np.arange(6)
    half = 0.225
    # plan view
    ax.add_patch(Rectangle((1.6, 7.2), 6.2, 0.25, facecolor=ORANGE))
    ax.add_patch(Rectangle((1.6, 3.75), 6.2, 0.25, facecolor=BLUE))
    for k, x in enumerate(centres):
        if k % 2 == 0:
            ax.add_patch(Rectangle((x - half, 4.35), 2 * half, 2.85, facecolor=ORANGE))
        else:
            ax.add_patch(Rectangle((x - half, 4.0), 2 * half, 2.85, facecolor=BLUE))
    double_arrow(ax, (8.3, 4.35), (8.3, 6.85))
    ax.text(8.5, 5.6, 'L', color=FG, fontsize=13, fontstyle='italic', ha='left', va='center')
    ax.text(4.7, 7.75, 'plan view: N fingers in all (six drawn)', color=MUTED, fontsize=10.5, ha='center', va='center')
    # cross-section, aligned with the plan view
    ax.add_patch(Rectangle((1.6, 0.35), 6.2, 0.45, facecolor=SUBSTRATE, edgecolor=GRID, lw=1.0))
    ax.add_patch(Rectangle((1.6, 0.8), 6.2, 1.75, facecolor=TEAL, alpha=0.14, edgecolor='none'))
    for k, x in enumerate(centres):
        ax.add_patch(Rectangle((x - half, 0.8), 2 * half, 0.16, facecolor=ORANGE if k % 2 == 0 else BLUE))
    theta = np.linspace(0, np.pi, 60)
    for x in centres[:-1]:
        for a in (0.33, 0.5, 0.67):
            ax.plot(x + 0.5 + a * np.cos(theta), 0.96 + 1.15 * a * np.sin(theta), color=MUTED, lw=0.9)
    ax.text(4.7, 2.85, 'cross-section: current paths in the liquid', color=MUTED, fontsize=10.5, ha='center', va='center')
    double_arrow(ax, (centres[0] - half, 3.3), (centres[0] + half, 3.3))
    ax.text(centres[0], 3.42, 'w', color=FG, fontsize=12, fontstyle='italic', ha='center', va='bottom')
    double_arrow(ax, (centres[1] + half, 3.3), (centres[2] - half, 3.3))
    ax.text(centres[1] + 0.5, 3.42, 's', color=FG, fontsize=12, fontstyle='italic', ha='center', va='bottom')
    double_arrow(ax, (centres[3], 3.3), (centres[4], 3.3))
    ax.text(centres[3] + 0.5, 3.42, 'pitch w + s', color=FG, fontsize=10.5, ha='center', va='bottom')
    double_arrow(ax, (8.3, 0.96), (8.3, 1.96))
    ax.text(8.5, 1.46, 'one\npitch', color=FG, fontsize=10.5, ha='left', va='center')

    ratio = np.linspace(0.08, 0.92, 200)
    bx.plot(ratio, cell_constant_factor(ratio), color=TEAL)
    bx.plot([0.5], [2.0], 'o', color=FG, ms=8)
    bx.annotate('equal lines and gaps:\n' + r'$K_\mathrm{cell} = 2\,/\,[(N-1)\,L]$', xy=(0.5, 2.0), xytext=(0.47, 3.25),
                color=FG, fontsize=11, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    bx.text(0.11, 1.12, 'wide gaps:\nmore resistance', color=MUTED, fontsize=10.5, ha='left', va='bottom')
    bx.text(0.9, 1.55, 'wide fingers:\nless', color=MUTED, fontsize=10.5, ha='right', va='bottom')
    bx.set(xlabel='finger width ÷ pitch,  w / (w + s)', ylabel=r'$K_\mathrm{cell}\times(N-1)\times L$',
           xlim=(0.05, 0.95), ylim=(0.8, 4.6), title='Only the ratio matters')
    bx.grid(True, alpha=0.4)
    save(fig, 'm04-cell-constant', 'Geometry and cell constant of an interdigitated electrode',
         'Two panels. Left: plan view of two interleaved combs with finger overlap length L, and below it a '
         'cross-section showing finger width w, gap s, pitch w plus s, and current paths that arch through the '
         'liquid from each finger to its neighbours and reach about one pitch above the surface. Right: the '
         'cell constant multiplied by N minus 1 and by L, plotted against the ratio of finger width to pitch, '
         'from the formula of Olthuis, Streekstra and Bergveld (1995). The factor falls from about 4 at a ratio '
         'of 0.1 to about 1 at 0.9 and equals exactly 2 for equal lines and gaps.')
    return predicted, shortfall


# ------------------------------------------------------------------ Module 06: choosing the potential
E_OP = -1.25                   # V, the operating potential chosen in stage B3


def choosing_the_potential():
    rows = read('b3-voltammetry.csv')

    def trace(atmosphere, sweep):
        sel = [r for r in rows if r['atmosphere'] == atmosphere and r['sweep'] == sweep]
        return (np.array([float(r['potential_v']) for r in sel]), np.array([float(r['current_ua']) for r in sel]))

    def smooth(y, n=9):
        return np.convolve(y, np.ones(n) / n, mode='same')

    def at(e, i, potential, half_width=0.02):
        return i[np.abs(e - potential) <= half_width].mean()

    def minus(value, digits=0):
        return f'{value:.{digits}f}'.replace('-', '−')

    # 1 nitrogen: charging current and the acceptance limit
    e_n, i_n = trace('nitrogen', 'cathodic'); e_na, i_na = trace('nitrogen', 'anodic')
    gap = i_na[(e_na > -0.6) & (e_na < 0.1)].mean() - i_n[(e_n > -0.6) & (e_n < 0.1)].mean()
    capacitance = gap / (2 * 0.1)                                   # microfarad, sweep rate 0.1 V/s
    assert abs(gap - 0.25) < 0.02 and abs(capacitance - 1.2) < 0.1, (gap, capacitance)
    assert max(np.abs(i_n[e_n >= -1.6]).max(), np.abs(i_na[e_na >= -1.6]).max()) < 1.0
    # 2 dry air: plateau and half-wave potential
    e_d, i_d = trace('dry_air', 'cathodic'); e_da, i_da = trace('dry_air', 'anodic')
    plateau_dry = i_d[(e_d < -1.4) & (e_d > -1.6)].mean()
    half_dry = e_d[np.where(smooth(i_d) <= plateau_dry / 2)[0][0]]
    predicted = F * AREA * D_O2 * C_AIR / 27e-6 * 1e6
    assert abs(predicted - 26.9) < 0.1 and abs(plateau_dry + predicted) < 0.5 and abs(half_dry + 1.00) < 0.01
    # 3 humid air: half-wave potential, plateau (flattest 100 mV) and the point 1 uA below it
    e_h, i_h = trace('humid_air', 'cathodic'); e_ha, i_ha = trace('humid_air', 'anodic')
    s_h = smooth(i_h, 21)
    slope = np.abs(np.gradient(s_h, e_h))
    starts = [j for j in range(e_h.size - 20) if e_h[j] < -1.0 and e_h[j + 19] > -1.7]
    j0 = min(starts, key=lambda j: slope[j:j + 20].mean())
    plateau_humid = i_h[j0:j0 + 20].mean()
    half_humid = e_h[np.where(s_h <= plateau_humid / 2)[0][0]]
    water = e_h[np.where((s_h <= plateau_humid - 1.0) & (e_h < e_h[j0 + 19]))[0][0]]
    assert abs(half_humid + 0.90) < 0.01 and abs(water + 1.42) < 0.02, (half_humid, water)
    upper = min(half_dry, half_humid) - 0.15                        # rule 1: 150 mV beyond both half-waves
    lower = water + 0.15                                            # rule 2: 150 mV short of the water current
    assert lower <= E_OP <= upper, (lower, upper)
    assert abs(upper + 1.15) < 0.01 and abs(lower + 1.27) < 0.02
    dry_at, humid_at = at(e_d, i_d, E_OP), at(e_h, i_h, E_OP)
    assert abs(humid_at / dry_at - 1.5) < 0.05, (dry_at, humid_at)
    print(f'choosing the potential: C = {capacitance:.2f} uF, E1/2 dry {half_dry:.2f} V, humid {half_humid:.2f} V, '
          f'water {water:.3f} V, allowed {lower:.3f} to {upper:.2f} V, at E_op dry {dry_at:.1f} uA humid {humid_at:.1f} uA')

    fig, axes = figure(3, 1, size=(10.5, 8.6), sharex=True, gridspec_kw={'height_ratios': [1, 1.35, 1.35]})
    for ax in axes:
        ax.axvspan(lower, upper, color=PURPLE, alpha=0.16, lw=0)
        ax.axvline(E_OP, color=PURPLE, lw=1.6, ls=(0, (5, 3)))
        ax.grid(True, alpha=0.35)
        ax.set_ylabel('current (µA)')
    ax = axes[0]
    for e, i in ((e_n, i_n), (e_na, i_na)):
        ax.plot(e, i, color=GRID, lw=1.0)
        ax.plot(e[10:-10], smooth(i, 21)[10:-10], color=FG, lw=1.8)
    for y in (-1, 1):
        ax.axhline(y, color=RED, lw=1.2, ls=(0, (4, 3)))
    ax.text(0.22, 1.1, 'pass: inside ±1 µA down to −1.6 V', color=RED, fontsize=10, ha='right', va='bottom')
    ax.text(-0.25, -1.75, f'gap between the two sweeps = 2Cv,\nso C ≈ {capacitance:.1f} µF', color=FG, fontsize=10.5,
            ha='center', va='center')
    ax.annotate('small step: oxygen\nleft after the purge', xy=(-1.03, -0.27), xytext=(-0.9, -1.75), color=FG,
                fontsize=10.5, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.set(ylim=(-2.4, 1.8), title='1  Nitrogen blank: the liquid and the charging current alone')
    ax = axes[1]
    ax.plot(e_d, i_d, color=TEAL, lw=1.5); ax.plot(e_da, i_da, color=TEAL, lw=1.5)
    ax.plot([half_dry], [plateau_dry / 2], 'o', color=FG, ms=7, zorder=5)
    ax.annotate(f'half-wave potential\n{minus(half_dry, 2)} V', xy=(half_dry, plateau_dry / 2), xytext=(-0.62, -17), color=FG,
                fontsize=10.5, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.text(-1.82, plateau_dry + 2.0, f'plateau {minus(plateau_dry)} µA\n(predicted {minus(-predicted)})', color=TEAL,
            fontsize=10.5, ha='left', va='bottom')
    ax.annotate('superoxide oxidised\non the way back', xy=(-0.80, 5.2), xytext=(-0.33, 5.0), color=TEAL,
                fontsize=10.5, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=TEAL, lw=1.0))
    double_arrow(ax, (half_dry, -31.5), (upper, -31.5), color=PURPLE)
    ax.text(upper + 0.075, -33.0, 'rule 1: 150 mV', color=PURPLE, fontsize=10, ha='center', va='top')
    ax.set(ylim=(-38, 10), title='2  Dry air: the oxygen wave')
    ax = axes[2]
    ax.plot(e_h, i_h, color=ORANGE, lw=1.5); ax.plot(e_ha, i_ha, color=ORANGE, lw=1.5)
    ax.plot([half_humid], [plateau_humid / 2], 'o', color=FG, ms=7, zorder=5)
    ax.annotate(f'half-wave potential\n{minus(half_humid, 2)} V', xy=(half_humid, plateau_humid / 2), xytext=(-0.5, -30),
                color=FG, fontsize=10.5, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.plot([water], [plateau_humid - 1.0], 'o', color=FG, ms=7, zorder=5)
    ax.annotate(f'1 µA below the plateau:\nwater is being reduced\n({minus(water, 2)} V)', xy=(water, plateau_humid - 1.0),
                xytext=(-1.63, -17), color=FG, fontsize=10.5, ha='center', va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    double_arrow(ax, (water, -66), (lower, -66), color=PURPLE)
    ax.text(water + 0.005, -70, 'rule 2: 150 mV', color=PURPLE, fontsize=10, ha='center', va='top')
    ax.text(-0.02, -62, f'at the operating potential:\n{minus(humid_at)} µA humid, {minus(dry_at)} µA dry', color=ORANGE,
            fontsize=10.5, ha='right', va='center')
    ax.text(E_OP + 0.02, 2.5, 'B3 operating potential', color=PURPLE, fontsize=10, ha='left', va='center')
    ax.set(ylim=(-85, 8), xlim=(-1.85, 0.25), xlabel='potential against a silver quasi-reference (V)',
           title='3  Humid air: a larger wave and an earlier limit')
    for ax in axes:
        ax.title.set_fontsize(12.5)
    save(fig, 'm06-choosing-the-potential', 'Three blank voltammograms and the two rules for the operating potential',
         'Three stacked synthetic cyclic voltammograms from the stage B3 dataset, sharing one potential axis '
         'from 0.2 to minus 1.8 volts against a silver quasi-reference. Top, nitrogen: the two sweep '
         'directions lie about 0.25 microamperes apart, which gives a capacitance near 1.2 microfarads, and '
         'stay inside plus or minus 1 microampere. Middle, dry air: an oxygen wave with half-wave potential '
         'minus 1.00 volt and a plateau of minus 27 microamperes, with a small return peak. Bottom, humid '
         'air: the half-wave potential moves to minus 0.90 volt, the plateau grows to about minus 40 '
         'microamperes, and the trace falls 1 microampere below that plateau at about minus 1.43 volts as water '
         'starts to be reduced. A shaded band from about minus 1.28 to minus 1.15 volts marks potentials that '
         'are at least 150 millivolts beyond both half-wave potentials and at least 150 millivolts short of '
         'the water current; the operating potential of minus 1.25 volts lies inside it.')
    return dict(capacitance=capacitance, half_dry=half_dry, half_humid=half_humid, water=water, lower=lower,
                upper=upper, dry_at=dry_at, humid_at=humid_at)


# ------------------------------------------------------------------ Module 06: transient and sweep in a thin film
def step_current(t, thickness, terms=4000):
    """Current (A) after a step to the plateau: film at c*, top face held at c*, electrode at zero."""
    n = np.arange(1, terms + 1)[None, :]
    series = np.exp(-n ** 2 * np.pi ** 2 * D_O2 * np.asarray(t, float)[:, None] / thickness ** 2).sum(axis=1)
    return F * AREA * D_O2 * C_AIR / thickness * (1 + 2 * series)


def gas_step_fraction(t, thickness, terms=200):
    """Fraction of the final current after the gas above the film steps, electrode held on the plateau."""
    n = np.arange(1, terms + 1)[None, :]
    series = ((-1.0) ** n * np.exp(-n ** 2 * np.pi ** 2 * D_O2 * np.asarray(t, float)[:, None] / thickness ** 2)).sum(axis=1)
    return 1 + 2 * series


def forward_sweep(thickness, nodes, rate=0.1, start=0.35, stop=-0.6):
    """Explicit finite-difference voltammogram of a reversible one-electron reduction in a film whose top face
    is held at the gas-equilibrium concentration. The product cannot leave the film. Returns E - E0' and amps."""
    dz = thickness / nodes
    dt = 0.4 * dz ** 2 / D_O2
    steps = int((start - stop) / rate / dt)
    ox = np.full(nodes + 1, C_AIR); red = np.zeros(nodes + 1)
    potential = start - rate * dt * np.arange(steps)
    current = np.empty(steps)
    lam_o, lam_r = D_O2 * dt / dz ** 2, D_SUPEROXIDE * dt / dz ** 2
    for k in range(steps):
        ox[1:-1] += lam_o * (ox[2:] - 2 * ox[1:-1] + ox[:-2])
        red[1:-1] += lam_r * (red[2:] - 2 * red[1:-1] + red[:-2])
        red[-1] = red[-2]                                           # product stays in the film
        theta = np.exp(F * potential[k] / (R * T))                  # Nernst: ox / red at the electrode
        red[0] = (D_O2 * ox[1] + D_SUPEROXIDE * red[1]) / (D_SUPEROXIDE + D_O2 * theta)
        ox[0] = theta * red[0]
        current[k] = -F * AREA * D_O2 * (ox[1] - ox[0]) / dz
    return potential, current


def transient_and_sweep():
    thin, thick = 27e-6, 135e-6
    i_ss = {L: F * AREA * D_O2 * C_AIR / L for L in (thin, thick)}
    assert abs(i_ss[thin] * 1e6 - 26.9) < 0.1 and abs(i_ss[thick] * 1e6 - 5.38) < 0.02
    cottrell = lambda t: F * AREA * C_AIR * np.sqrt(D_O2 / (np.pi * t))
    t_cross = {L: L ** 2 / (np.pi * D_O2) for L in (thin, thick)}
    assert abs(t_cross[thin] - 0.318) < 0.002 and abs(t_cross[thick] - 7.95) < 0.02
    assert abs(cottrell(t_cross[thin]) / i_ss[thin] - 1) < 1e-9
    assert abs(step_current([0.01], thin)[0] / cottrell(0.01) - 1) < 0.01          # early: Cottrell
    assert abs(step_current([3.0], thin)[0] / i_ss[thin] - 1) < 1e-6               # late: plateau
    assert abs(step_current([1.0], thin)[0] / i_ss[thin] - 1) < 2e-4               # within 0.02 % after 1 s
    # response to a gas step at fixed potential: 90 % at 0.30 L2/D
    tt = np.linspace(0.01, 1.0, 20000)
    t90 = tt[np.where(gas_step_fraction(tt, thin) >= 0.9)[0][0]]
    assert abs(t90 / (thin ** 2 / D_O2) - 0.3035) < 0.002 and abs(t90 - 0.30) < 0.01, t90
    assert abs(1.03 / 0.3035 - 3.4) < 0.01
    # sweep: plateau in the thin film, peak in the thick one
    e_thin, i_thin = forward_sweep(thin, 60)
    e_thick, i_thick = forward_sweep(thick, 300)
    randles = 0.4463 * F * AREA * C_AIR * np.sqrt(F * 0.1 * D_O2 / (R * T))
    assert abs(randles * 1e6 - 23.7) < 0.1, randles
    assert abs(0.4463 * F * np.sqrt(F / (R * T)) / 2.69e5 - 1) < 0.002             # textbook coefficient
    peak_thin, peak_thick = -i_thin.min(), -i_thick.min()
    overshoot = peak_thin / i_ss[thin] - 1
    assert 0.02 < overshoot < 0.04, overshoot                                       # a plateau to within 3 %
    assert abs(-i_thin[-1] / i_ss[thin] - 1) < 0.01
    assert abs(peak_thick / randles - 1) < 0.04, peak_thick / randles              # semi-infinite peak
    assert -i_thick[-1] < 0.6 * peak_thick                                          # and it decays afterwards
    relax = {L: L ** 2 / (np.pi ** 2 * D_O2) for L in (thin, thick)}
    assert abs(relax[thin] - 0.10) < 0.005 and abs(relax[thick] - 2.5) < 0.05 and abs(R * T / (F * 0.1) - 0.257) < 0.001
    print(f'transient: i_ss {i_ss[thin] * 1e6:.1f} / {i_ss[thick] * 1e6:.2f} uA, crossover {t_cross[thin]:.3f} / '
          f'{t_cross[thick]:.2f} s, gas-step t90 {t90:.3f} s, sweep maxima {peak_thin * 1e6:.1f} / {peak_thick * 1e6:.1f} uA, '
          f'Randles-Sevcik {randles * 1e6:.1f} uA, end of thick sweep {-i_thick[-1] * 1e6:.1f} uA')

    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2))
    t = np.logspace(-3, 2, 400)
    ax.loglog(t, cottrell(t) * 1e6, color=MUTED, lw=1.6, ls=(0, (5, 3)), label='Cottrell, a film of endless depth')
    for L, color in [(thin, TEAL), (thick, ORANGE)]:
        ax.loglog(t, step_current(t, L) * 1e6, color=color, label=f'{L * 1e6:.0f} µm film: levels at {i_ss[L] * 1e6:.1f} µA')
        ax.loglog([t_cross[L]], [i_ss[L] * 1e6], 'o', color=FG, ms=7, zorder=5)
    ax.annotate('diffusion layer\nreaches the film surface\nat $L^2/\\pi D$', xy=(t_cross[thick], i_ss[thick] * 1e6),
                xytext=(0.55, 1.9), color=FG, fontsize=10.5, ha='center', va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.text(0.0045, 130, 'slope −½', color=MUTED, fontsize=10.5, ha='left', va='center')
    ax.set(xlabel='time after the potential step (s)', ylabel='current (µA)', xlim=(1e-3, 1e2), ylim=(1, 1000),
           title='Step: decay, then a plateau')
    ax.grid(True, which='both', alpha=0.3); ax.legend(loc='upper right', fontsize=10)
    bx.plot(e_thin, i_thin * 1e6, color=TEAL, label='27 µm film: plateau')
    bx.plot(e_thick, i_thick * 1e6, color=ORANGE, label='135 µm film: peak, then decay')
    bx.axhline(-randles * 1e6, color=MUTED, lw=1.3, ls=(0, (5, 3)))
    bx.text(0.33, -randles * 1e6 + 0.5, 'Randles–Ševčík peak', color=MUTED, fontsize=10, ha='right', va='bottom')
    bx.annotate('', xy=(-0.5, -18.0), xytext=(-0.2, -18.0), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.3))
    bx.text(-0.35, -17.2, 'sweep', color=MUTED, fontsize=10, ha='center', va='bottom')
    bx.set(xlabel='potential minus formal potential (V)', ylabel='current (µA)',
           xlim=(-0.62, 0.36), ylim=(-31, 8), title='Sweep at 0.1 V/s: plateau or peak')
    bx.grid(True, alpha=0.35); bx.legend(loc='upper left', fontsize=10)
    save(fig, 'm06-step-and-sweep', 'Current after a potential step and during a sweep, for a thin and a thick film',
         'Two panels of calculated curves for oxygen from air in films of 27 and 135 micrometres on a 12.6 '
         'square millimetre electrode. Left, logarithmic axes: after a potential step the current first '
         'follows the Cottrell decay with slope minus one half, then levels at 26.9 microamperes after about '
         '0.3 seconds in the thin film and at 5.4 microamperes after about 8 seconds in the thick film. '
         'Right: forward sweep at 0.1 volt per second for a reversible one-electron reduction. The thin film '
         'gives a wave that rises to a plateau at 26.9 microamperes; the thick film gives a peak near the '
         'Randles-Sevcik value of 23.7 microamperes that then decays. Model inputs: diffusion coefficients of '
         'oxygen and superoxide from Buzzeo et al. (2003) and the solubility assumed in stage B3.')
    return dict(t_cross=t_cross, t90=t90, randles=randles, peak_thick=peak_thick)


# ------------------------------------------------------------------ Module 06: impedance and identifiability
def series_cpe(f, r_series=R_SERIES, q=Q_CPE, alpha=ALPHA, leak=None):
    w = 2 * np.pi * np.asarray(f, float)
    y = q * (1j * w) ** alpha
    if leak is not None:
        y = y + 1.0 / leak
    return r_series + 1.0 / y


def fit_series_cpe(f, z, alphas=np.arange(0.60, 1.0001, 0.002)):
    """Weighted least squares for Z = R + B (j w)^-alpha: R and B in closed form for each alpha, alpha by search.

    A grid scan finds the neighbourhood and a golden-section search finishes the job. The grid alone is not
    enough: when the band stops well below the corner, R and alpha are strongly correlated, and a step of
    0.002 in alpha moves R by ohms.
    """
    w = 2 * np.pi * f
    wt = 1.0 / np.abs(z) ** 2
    s0, t0 = wt.sum(), (wt * z.real).sum()

    def solve(al):
        basis = (1j * w[None, :]) ** (-np.atleast_1d(al)[:, None])
        s1, s2 = (wt * basis.real).sum(axis=1), (wt * np.abs(basis) ** 2).sum(axis=1)
        t1 = (wt * (z[None, :] * basis.conj()).real).sum(axis=1)
        det = s0 * s2 - s1 ** 2
        r_fit, b_fit = (t0 * s2 - t1 * s1) / det, (s0 * t1 - s1 * t0) / det
        err = (wt * np.abs(r_fit[:, None] + b_fit[:, None] * basis - z[None, :]) ** 2).sum(axis=1)
        return r_fit, b_fit, err

    err = solve(alphas)[2]
    k = int(err.argmin())
    lo, hi = alphas[max(k - 1, 0)], alphas[min(k + 1, len(alphas) - 1)]
    g = (np.sqrt(5) - 1) / 2
    c, d = hi - g * (hi - lo), lo + g * (hi - lo)
    ec, ed = solve(c)[2][0], solve(d)[2][0]
    for _ in range(40):
        if ec < ed:
            hi, d, ed = d, c, ec
            c = hi - g * (hi - lo); ec = solve(c)[2][0]
        else:
            lo, c, ec = c, d, ed
            d = lo + g * (hi - lo); ed = solve(d)[2][0]
    alpha = (lo + hi) / 2
    r_fit, b_fit, _ = solve(alpha)
    return r_fit[0], 1.0 / b_fit[0], alpha


def impedance_band():
    rows = [r for r in read('b2-impedance.csv') if r['film'] == 'film_1']
    f = np.array([float(r['frequency_hz']) for r in rows])
    z = np.array([float(r['z_real_ohm']) + 1j * float(r['z_imag_ohm']) for r in rows])
    r_fit, q_fit, a_fit = fit_series_cpe(f, z)
    assert abs(r_fit - R_SERIES) < 0.5 and abs(a_fit - ALPHA) < 0.01, (r_fit, q_fit, a_fit)
    # numbers quoted on the page
    cpe = lambda freq: 1.0 / (Q_CPE * (2 * np.pi * freq) ** ALPHA)
    assert abs(R_SERIES - 11.07) < 0.01
    assert abs(cpe(1.0) / 1e3 - 425) < 2 and abs(cpe(1e5) - 13.4) < 0.1 and abs(cpe(1e4) - 106) < 1
    assert abs(abs(series_cpe(1e5)) - 18.7) < 0.2                   # what you would read off at 100 kHz
    corner = (1.0 / (Q_CPE * R_SERIES)) ** (1 / ALPHA) / (2 * np.pi)
    assert abs(corner / 1e3 - 124) < 2, corner
    assert abs(np.degrees(np.angle(series_cpe(1.0))) + 81.0) < 0.1
    leak = 40e6                                                     # ohm; shifts Z at 1 Hz by about 1 %
    change = abs(series_cpe(1.0, leak=leak) / series_cpe(1.0) - 1)
    assert abs(change - 0.0106) < 0.0005 and abs(cpe(1.0) / leak - change) < 0.0005, change
    assert abs(1 / 0.01 - 100) < 1e-9                               # one cycle at 0.01 Hz lasts 100 s
    # Monte Carlo: how well is the series resistance pinned down when the band stops lower?
    rng = np.random.default_rng(64)
    tops, spread = [1e3, 1e4, 1e5, 1e6], {}
    for top in tops:
        ff = np.logspace(np.log10(top), 0, int(round(8 * np.log10(top))) + 1)
        zz = series_cpe(ff)
        fits = []
        for _ in range(300):
            noisy = zz * (1 + 0.01 * rng.standard_normal(ff.size)) + 0.02 * rng.standard_normal(ff.size)
            fits.append(fit_series_cpe(ff, noisy)[0])
        spread[top] = np.percentile(fits, [5, 50, 95])
    half_width = {top: (s[2] - s[0]) / 2 for top, s in spread.items()}
    print('series resistance, 5/50/95 percentiles by top frequency:',
          {int(k): np.round(v, 2).tolist() for k, v in spread.items()})
    assert abs(half_width[1e5] - 0.10) < 0.03 and abs(half_width[1e4] - 0.27) < 0.06, half_width
    assert abs(half_width[1e3] - 2.85) < 0.4, half_width            # a quarter of the 11.1 ohm being sought

    fig, axes = figure(2, 2, size=(10.5, 8.0))
    wide = np.logspace(-3, 7, 500)
    ideal, leaky = series_cpe(wide), series_cpe(wide, leak=leak)
    # Nyquist, high-frequency end, equal axes
    ax = axes[0, 0]
    hi = np.logspace(4.2, 9, 200)
    ax.plot(series_cpe(hi).real, -series_cpe(hi).imag, color=MUTED, lw=1.5, ls=(0, (5, 3)))
    band = np.logspace(0, 5, 300)
    ax.plot(series_cpe(band).real, -series_cpe(band).imag, color=TEAL)
    ax.plot(z.real, -z.imag, 'o', color=FG, ms=5.5, zorder=5)
    ax.plot([R_SERIES], [0], 'o', color=ORANGE, ms=8, zorder=6, clip_on=False)
    ax.annotate(f'$R_s$ = {R_SERIES:.1f} Ω: an\nextrapolation, never\na measured point', xy=(R_SERIES, 0.3),
                xytext=(30, 9), color=ORANGE, fontsize=10.5, ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.0))
    ax.annotate('100 kHz: last point', xy=(z.real[f.argmax()], -z.imag[f.argmax()]), xytext=(27, 22), color=FG,
                fontsize=10.5, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.text(27, 50, f'straight line at {ALPHA * 90:.0f}°\nto the real axis', color=TEAL, fontsize=10.5, ha='left', va='center')
    ax.set(xlim=(0, 62), ylim=(0, 62), aspect='equal', xlabel="Z′ (Ω)", ylabel="−Z″ (Ω)",
           title='Nyquist view, high-frequency end')
    ax.grid(True, alpha=0.35)
    # Bode magnitude and phase with the measured band shaded
    for ax, ideal_y, leaky_y, data_y in [(axes[0, 1], np.abs(ideal), np.abs(leaky), np.abs(z)),
                                         (axes[1, 0], np.degrees(np.angle(ideal)), np.degrees(np.angle(leaky)),
                                          np.degrees(np.angle(z)))]:
        ax.axvspan(1, 1e5, color=TEAL, alpha=0.10, lw=0)
        ax.plot(wide, ideal_y, color=TEAL, label='series resistance + constant-phase element')
        ax.plot(wide, leaky_y, color=RED, lw=1.6, ls=(0, (5, 3)), label=f'the same with a {leak / 1e6:.0f} MΩ leak')
        ax.plot(f, data_y, 'o', color=FG, ms=4.5, zorder=5, label='spectrum of the good film (stage B2)')
        ax.set_xscale('log'); ax.set(xlim=(1e-3, 1e7), xlabel='frequency (Hz)')
        ax.set_xticks([1e-3, 1e-1, 1e1, 1e3, 1e5, 1e7])
        ax.grid(True, which='major', alpha=0.35)
    ax = axes[0, 1]
    ax.set_yscale('log'); ax.set(ylabel='|Z| (Ω)', ylim=(5, 3e8), title='Bode magnitude')
    ax.text(30, 13, 'measured band', color=TEAL, fontsize=10.5, ha='center', va='center')
    ax.annotate(f'plateau at $R_s$ only\nabove {corner / 1e3:.0f} kHz', xy=(3e6, 12), xytext=(1.5e6, 3e3), color=FG,
                fontsize=10.5, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.legend(loc='upper right', fontsize=9.5)
    ax = axes[1, 0]
    ax.set(ylabel='phase (degrees)', ylim=(-95, 5), title='Bode phase')
    ax.annotate('the leak shows\nonly down here', xy=(4e-3, -45), xytext=(0.5, -30), color=RED, fontsize=10.5,
                ha='center', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.0))
    # spread of the fitted series resistance
    ax = axes[1, 1]
    xs = np.arange(len(tops))
    med = np.array([spread[top][1] for top in tops])
    lo = np.array([spread[top][0] for top in tops]); hi_ = np.array([spread[top][2] for top in tops])
    ax.axhline(R_SERIES, color=TEAL, lw=1.6)
    ax.errorbar(xs, med, yerr=[med - lo, hi_ - med], fmt='o', color=FG, ecolor=FG, elinewidth=1.8, capsize=6, ms=7)
    for x, top in zip(xs, tops):
        ax.text(x, hi_[x] + 1.2, f'±{half_width[top]:.2f} Ω' if half_width[top] < 1 else f'±{half_width[top]:.1f} Ω',
                color=FG, fontsize=10.5, ha='center', va='bottom')
    ax.text(3.4, R_SERIES - 1.3, 'true value', color=TEAL, fontsize=10.5, ha='right', va='top')
    ax.set(xticks=xs, xticklabels=['1 kHz', '10 kHz', '100 kHz', '1 MHz'], xlim=(-0.5, 3.5),
           xlabel='top of the measured band (bottom fixed at 1 Hz)', ylabel='fitted $R_s$ (Ω)',
           ylim=(min(lo.min() - 3, 0), hi_.max() + 6), title='What the band lets you fit')
    ax.grid(True, axis='y', alpha=0.35)
    for ax in axes.ravel():
        ax.title.set_fontsize(13)
    save(fig, 'm06-impedance-band', 'What a measured frequency band can and cannot determine',
         'Four panels for a series resistance of 11.1 ohms and a constant-phase element with exponent 0.90, '
         'the model fitted in stage B2, with the synthetic spectrum of the good film from that stage. Top '
         'left, Nyquist view of the high-frequency end: the points lie on a straight line at 81 degrees to the '
         'real axis and stop at 100 kilohertz, short of the 11.1 ohm intercept, which is reached only by '
         'extrapolation. Top right, magnitude from 1 millihertz to 10 megahertz with the measured band from 1 '
         'hertz to 100 kilohertz shaded: the resistive plateau lies above about 124 kilohertz, outside the '
         'band. Bottom left, phase: a model with a 40 megohm leak across the interface coincides with the '
         'leak-free model inside the band and departs only below 1 hertz. Bottom right: the series resistance '
         'fitted to 300 noisy synthetic spectra is tight when the band reaches 1 megahertz or 100 kilohertz, '
         'about three times wider when it stops at 10 kilohertz, and about thirty times wider, a quarter of the value, when it stops at 1 kilohertz.')
    return dict(corner=corner, leak=leak, spread=spread, half_width=half_width)


if __name__ == '__main__':
    ion_layering()
    electrode_layouts()
    cell_constant()
    choosing_the_potential()
    transient_and_sweep()
    impedance_band()
