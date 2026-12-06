"""Figures that break up long text on the build pages, the ODK track and Module 09.

Run from the repository root:

    python3 tools/figures/visuals_build.py            # everything
    python3 tools/figures/visuals_build.py b0 odk     # only functions whose name contains a word given

Every chart is computed from the numbers and formulas on the page it sits on; the comment above each
function names the page. Data that are simulated are seeded and labelled synthetic in the figure.
"""
import sys

from style import (plt, np, figure, diagram, box, arrow, save as save_figure, OUT, BG, FG, MUTED, GRID,
                   TEAL, ORANGE, BLUE, PURPLE, RED, Rectangle, Circle, FancyBboxPatch)
from spot import spot, save_spot

SMALL = 11


def save(fig, slug, title, description):
    save_figure(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().splitlines()) + '\n')


def frame(ax, x, y, w, h, color=GRID, ls='--', lw=1.4):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.15', facecolor='none',
                                edgecolor=color, lw=lw, ls=ls))


# ---------------------------------------------------------------- build/b0-model-and-parts.md
def b0_model_graph():
    """The response model of stage B0 as a calculation graph, with the page's reference inputs."""
    F, n, area, D, S, x, P, volume, well = 96485.0, 1, 12.6e-6, 7.3e-10, 3.9, 0.21, 101325.0, 1.0e-9, 37e-6
    L = volume / well
    c_film = S * x * P / 101325.0
    i_ss, t = n * F * area * D * c_film / L, L ** 2 / D
    assert round(i_ss * 1e6) == 27 and round(t, 1) == 1.0 and round(L * 1e6) == 27

    fig, ax = diagram('The stage B0 model: eight inputs, two predictions', size=(11, 5.7), xlim=(0, 13.2), ylim=(0, 6.5))
    chips = [('V', 'Film volume\n1.0 µL', 0.15, 1.75), ('W', 'Well area\n37 mm²', 2.05, 1.6),
             ('D', 'Diffusion, D\n7.3 × 10⁻¹⁰ m²/s', 4.15, 2.35), ('n', 'Electrons, n\n1', 6.65, 1.65),
             ('A', 'Electrode, A\n12.6 mm²', 8.45, 1.75), ('S', 'Solubility, S\n3.9 mol/m³', 10.55, 2.5)]
    centre = {}
    for key, text, x0, w in chips:
        box(ax, x0, 5.3, w, 0.95, text, color=BLUE, fontsize=SMALL)
        centre[key] = x0 + w / 2
    box(ax, 10.55, 4.05, 1.15, 0.95, 'x\n0.21', color=BLUE, fontsize=SMALL)
    box(ax, 11.85, 4.05, 1.2, 0.95, 'P\n101.3 kPa', color=BLUE, fontsize=SMALL)

    box(ax, 0.15, 2.95, 3.5, 1.1, f'Film thickness\nL = V ÷ well area = {L * 1e6:.0f} µm', color=PURPLE, fontsize=SMALL)
    box(ax, 4.15, 2.95, 2.25, 1.1, f'Diffusion time\nt ≈ L² ÷ D = {t:.1f} s', color=ORANGE, fontsize=12, lw=2.4)
    box(ax, 9.6, 2.2, 3.45, 1.1, f'Oxygen in the film\nc = S x P ÷ P° = {c_film:.2f} mol/m³', color=PURPLE, fontsize=SMALL)
    box(ax, 4.6, 0.35, 5.6, 1.15, f'Steady current\ni = n F A D c ÷ L = {i_ss * 1e6:.0f} µA', color=TEAL, fontsize=12.5, lw=2.4)

    for key in ('V', 'W'):
        arrow(ax, (centre[key], 5.27), (centre[key], 4.08), color=PURPLE, lw=1.5)
    arrow(ax, (3.68, 3.5), (4.12, 3.5), color=ORANGE, lw=1.7)
    arrow(ax, (4.9, 5.27), (4.9, 4.08), color=ORANGE, lw=1.7)
    arrow(ax, (2.6, 2.92), (5.0, 1.53), color=TEAL, lw=1.7)
    arrow(ax, (6.38, 5.27), (6.95, 1.53), color=TEAL, lw=1.5)
    arrow(ax, (centre['n'], 5.27), (7.6, 1.53), color=TEAL, lw=1.5)
    arrow(ax, (centre['A'], 5.27), (8.3, 1.53), color=TEAL, lw=1.5)
    arrow(ax, (centre['S'], 5.27), (centre['S'], 5.03), color=PURPLE, lw=1.5)
    for xc in (11.12, 12.45):
        arrow(ax, (xc, 4.02), (xc, 3.33), color=PURPLE, lw=1.5)
    arrow(ax, (10.2, 2.17), (9.3, 1.53), color=TEAL, lw=1.7)
    ax.text(0.15, 0.95, 'F = 96,485 C/mol\nP° = 101.325 kPa', color=MUTED, fontsize=SMALL, va='center', linespacing=1.4)
    ax.text(0.15, 1.95, 'Blue: an input with a source and a range', color=BLUE, fontsize=SMALL, va='center')
    save(fig, 'b0-model-graph', 'The stage B0 response model as a calculation graph',
         'Eight inputs in blue feed two predictions. Film volume 1.0 microlitre over a well area of 37 square '
         f'millimetres gives a film thickness of {L * 1e6:.0f} micrometres. Thickness squared over the diffusion '
         f'coefficient, 7.3 times ten to the minus ten square metres per second, gives a diffusion time of {t:.1f} '
         'second. Solubility 3.9 moles per cubic metre, oxygen fraction 0.21 and pressure 101.3 kilopascals give '
         f'{c_film:.2f} moles per cubic metre of oxygen at the top of the film. One electron per molecule, the '
         'Faraday constant, an electrode area of 12.6 square millimetres, the diffusion coefficient and that '
         f'concentration, divided by the thickness, give a steady current of {i_ss * 1e6:.0f} microamperes.')


# ---------------------------------------------------------------- build/b4-cartridge-and-contacts.md
def b4_four_checks():
    """What each test piece of stage B4 isolates, with the pass limits of the page's acceptance table."""
    fig, ax = diagram('Stage B4: four checks, one fault each', size=(11, 6.0), xlim=(0, 13.7), ylim=(0, 7.0))
    panels = [('SHORTING CARTRIDGE', 'pads joined by a link', 'Isolates the contacts',
               'Loop resistance at each\nof twenty insertions', 'Pass: every reading\nwithin 0.5 Ω of the first', ORANGE),
              ('BLANK CARTRIDGE', 'bare chip, no film', 'Isolates the insulation',
               '1.00 V between adjacent\npins, read after 60 s', 'Pass: below 1 nA,\nso above 1 GΩ', PURPLE),
              ('FILM CARTRIDGE', 'the film from stage B2', 'Checks the film',
               'Impedance fit repeated\nafter twenty insertions', 'Pass: within 15 %\nof 9.0 Ω', TEAL),
              ('CAPPED CELL', 'syringe, gauge, outlet cap', 'Isolates the gasket seal',
               'Push to 2 kPa, record 90 s,\nat insertions 1 and 20', 'Pass: falls under 5 %\nbetween 5 s and 65 s', BLUE)]
    w = 3.25
    for k, (head, sub, isolates, method, passes, color) in enumerate(panels):
        x0 = 0.1 + k * (w + 0.15)
        xm = x0 + w / 2
        frame(ax, x0, 0.15, w, 6.7, ls='-')
        ax.text(xm, 6.5, head, color=color, fontsize=11.5, fontweight='bold', ha='center', va='center')
        ax.text(xm, 6.1, sub, color=MUTED, fontsize=SMALL, ha='center', va='center')
        ax.text(xm, 2.95, isolates, color=FG, fontsize=11.5, fontweight='bold', ha='center', va='center')
        ax.text(xm, 2.1, method, color=FG, fontsize=SMALL, ha='center', va='center', linespacing=1.35)
        ax.text(xm, 0.85, passes, color=color, fontsize=SMALL, ha='center', va='center', linespacing=1.35)
        xl, xr, top, mid, bot = x0 + 0.6, x0 + w - 0.6, 5.45, 4.6, 3.75
        if k < 3:                                                           # a loop: cartridge above, base below
            ax.plot([x0 + 0.2, x0 + w - 0.2], [mid, mid], color=GRID, lw=1.2, ls=(0, (4, 3)))
            ax.text(xm, mid + 0.22, 'cartridge', color=MUTED, fontsize=SMALL, ha='center', va='center')
            ax.text(xm, mid - 0.22, 'base', color=MUTED, fontsize=SMALL, ha='center', va='center')
            for xs in (xl, xr):
                ax.plot([xs, xs], [bot, top], color=FG, lw=1.8)
                ax.add_patch(Circle((xs, mid), 0.11, facecolor=ORANGE if k == 0 else BG, edgecolor=ORANGE if k == 0 else FG,
                                    lw=1.6, zorder=3))
            ax.plot([xl, xm - 0.33], [bot, bot], color=FG, lw=1.8)
            ax.plot([xm + 0.33, xr], [bot, bot], color=FG, lw=1.8)
            ax.add_patch(Circle((xm, bot), 0.33, facecolor=BG, edgecolor=FG, lw=1.6))
            ax.text(xm, bot, ['Ω', 'nA', 'Z'][k], color=FG, fontsize=SMALL, ha='center', va='center')
            if k == 0:
                ax.plot([xl, xr], [top, top], color=FG, lw=1.8)
                ax.text(xm, top + 0.2, 'link', color=MUTED, fontsize=SMALL, ha='center', va='center')
            elif k == 1:
                ax.plot([xl, xm - 0.55], [top, top], color=FG, lw=1.8)
                ax.plot([xm + 0.55, xr], [top, top], color=FG, lw=1.8)
                ax.plot([xm - 0.55, xm + 0.55], [top, top], color=PURPLE, lw=1.8, ls=(0, (2, 2)))
                ax.text(xm, top + 0.2, 'surface path', color=PURPLE, fontsize=SMALL, ha='center', va='center')
            else:
                ax.plot([xl, xm - 0.55], [top, top], color=FG, lw=1.8)
                ax.plot([xm + 0.55, xr], [top, top], color=FG, lw=1.8)
                ax.add_patch(Rectangle((xm - 0.55, top - 0.17), 1.1, 0.34, facecolor=BG, edgecolor=TEAL, lw=1.8))
                ax.text(xm, top + 0.36, 'film', color=TEAL, fontsize=SMALL, ha='center', va='center')
        else:                                                               # a straight line: syringe, cell, cap
            y = 4.75
            box(ax, x0 + 0.2, y - 0.5, 1.15, 1.0, '60 mL\nsyringe\ngauge', color=BLUE, fontsize=SMALL)
            box(ax, x0 + 1.7, y - 0.5, 0.95, 1.0, 'cell', color=FG, fontsize=SMALL)
            ax.plot([x0 + 1.38, x0 + 1.67], [y, y], color=BLUE, lw=2.2)
            ax.plot([x0 + 2.68, x0 + 2.92], [y, y], color=BLUE, lw=2.2)
            ax.add_patch(Rectangle((x0 + 2.92, y - 0.25), 0.14, 0.5, facecolor=RED, edgecolor=RED))
            ax.text(x0 + 2.72, y + 0.55, 'cap', color=RED, fontsize=SMALL, ha='center', va='center')
    save(fig, 'b4-four-checks', 'The four checks of stage B4 and the fault each one isolates',
         'Four panels. Shorting cartridge: its pads are joined by a link, so a resistance reading through the two '
         'pin contacts measures the contacts alone; pass if every reading over twenty insertions is within 0.5 ohm '
         'of the first. Blank cartridge: a bare chip with no film, so 1.00 volt between adjacent pins, read after '
         '60 seconds, measures the insulation alone; pass below 1 nanoampere, which is above 1 gigaohm. Film '
         'cartridge: the film from stage B2, with its impedance fit repeated after twenty insertions; pass within '
         '15 percent of 9.0 ohms. Capped cell: a 60 millilitre syringe and gauge at the inlet with the outlet '
         'capped, pushed to 2 kilopascals and recorded for 90 seconds at insertions 1 and 20; pass if the pressure '
         'falls by less than 5 percent between 5 and 65 seconds.')


# ---------------------------------------------------------------- modules/09-sample-storage-and-modularity.md
def m09_pumped_or_pressed():
    """Flow from a pressed bag, from the section's numbers: the path needs 200 Pa for 100 mL/min."""
    resistance = 200 / 100                                                  # Pa per (mL/min)
    flow = lambda force, area_cm2, r=resistance: force / (area_cm2 * 1e-4) / r
    assert round(flow(5, 50)) == 500 and round(5 / 50e-4) == 1000
    fig, axes = figure(1, 2, size=(11.5, 4.9))
    ax = axes[0]
    force = np.linspace(0, 6, 100)
    for area, color in [(25, ORANGE), (50, TEAL), (100, BLUE)]:
        ax.plot(force, flow(force, area), color=color, label=f'{area} cm²')
    ax.axhline(100, color=FG, lw=1.6, ls=(0, (5, 3)))
    ax.text(5.95, 135, 'pumped draw: 100 mL/min', color=FG, fontsize=SMALL, ha='right')
    ax.plot([5], [500], 'o', color=TEAL, ms=8)
    ax.annotate('5 N on 50 cm²\n1 kPa, 500 mL/min', (5, 500), (1.55, 640), color=FG, fontsize=SMALL,
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.set(xlabel='Force on the plate (N)', ylabel='Flow through the path (mL/min)', title='A light press overdrives the path',
           xlim=(0, 6), ylim=(0, 1250))
    ax.grid(True, lw=0.6)
    ax.legend(title='Contact area', loc='upper left')

    ax = axes[1]
    area = np.linspace(50, 150, 100)
    with_restrictor = 1000 / 100                                            # total Pa per (mL/min) for 100 mL/min at 1 kPa
    ax.plot(area, flow(5, area), color=ORANGE, label='Pressed, 5 N, path alone')
    ax.plot(area, flow(5, area, with_restrictor), color=PURPLE, label='Pressed, 5 N, with a restrictor')
    ax.axhline(100, color=TEAL, lw=2.5, label='Pumped draw')
    ax.set(xlabel='Contact area as the bag flattens (cm²)', ylabel='Flow through the path (mL/min)',
           title='A pressed flow falls as the bag flattens', xlim=(50, 150), ylim=(0, 560))
    ax.grid(True, lw=0.6)
    ax.legend(loc='upper right')
    save(fig, 'm09-pumped-or-pressed', 'Flow from a pressed sampling bag compared with a pumped draw',
         'Two calculated panels for a path that needs 200 pascals for 100 millilitres per minute. Left: flow against '
         'the force on a press plate for contact areas of 25, 50 and 100 square centimetres. Pressure is force over '
         'area, so 5 newtons on 50 square centimetres gives 1 kilopascal and 500 millilitres per minute, five times '
         'the pumped draw of 100. Right: at a constant 5 newtons the flow falls as the contact area grows from 50 to '
         '150 square centimetres, from 500 to 167 millilitres per minute through the path alone, and from 100 to 33 '
         'with a restrictor that brings the total resistance to five times the path. The pumped draw stays at 100.')


# ---------------------------------------------------------------- the-device.md
def device_design_values():
    """Four design values from the page's table: film thickness, its response time, the breath window, the array."""
    well = 37.0                                                             # mm2
    thickness = lambda volume_ul: volume_ul / well * 1000                   # µm
    assert round(thickness(1)) == 27 and round(thickness(5)) == 135
    fig, axes = figure(2, 2, size=(11, 7.0))
    volume = np.linspace(0, 5.4, 100)
    ax = axes[0, 0]
    ax.plot(volume, thickness(volume), color=TEAL)
    for v, dx, dy in [(1, 0.35, -2), (5, -1.75, -3)]:
        ax.plot([v], [thickness(v)], 'o', color=TEAL, ms=8)
        ax.text(v + dx, thickness(v) + dy, f'{v} µL: {thickness(v):.0f} µm', color=FG, fontsize=SMALL, va='top')
    ax.set(xlabel='Film volume (µL)', ylabel='Film thickness (µm)', title='Film: volume ÷ a 37 mm² well', xlim=(0, 5.4), ylim=(0, 160))
    ax.grid(True, lw=0.6)

    ax = axes[0, 1]
    ax.plot(volume, (thickness(volume) / thickness(1)) ** 2, color=ORANGE)
    for v in (1, 2, 3, 4, 5):
        ax.plot([v], [v ** 2], 'o', color=ORANGE, ms=7)
        ax.text(v - 0.12, v ** 2 + 1.2, f'× {v ** 2}', color=FG, fontsize=SMALL, ha='right')
    ax.set(xlabel='Film volume (µL)', ylabel='Response time (× the 1 µL film)', title='Response time follows L²/D',
           xlim=(0, 5.4), ylim=(0, 30))
    ax.grid(True, lw=0.6)

    ax = axes[1, 0]
    ax.add_patch(Rectangle((31, 42), 4, 49, facecolor=BLUE, edgecolor=BLUE, alpha=0.35, lw=0))
    ax.add_patch(Rectangle((31, 42), 4, 49, facecolor='none', edgecolor=BLUE, lw=2))
    ax.text(30.6, 66.5, 'Simulated breath\n4–6 % CO₂\n42–91 % humidity\n31–35 °C', color=FG, fontsize=SMALL, ha='right',
            va='center', linespacing=1.4)
    ax.axhline(0, color=ORANGE, lw=5)
    ax.text(15.6, 6, 'Dry gas', color=ORANGE, fontsize=SMALL, va='bottom')
    ax.set(xlabel='Temperature (°C)', ylabel='Relative humidity (%)', title='Test atmospheres', xlim=(15, 40), ylim=(0, 100))
    ax.grid(True, lw=0.6)

    ax = axes[1, 1]
    ax.set(xlim=(0, 10), ylim=(0, 6), title='Array: four elements')
    ax.axis('off')
    for xc, color in [(1.6, TEAL), (3.6, TEAL), (6.4, ORANGE), (8.4, PURPLE)]:
        ax.add_patch(Circle((xc, 3.6), 0.75, facecolor=color, edgecolor=color, alpha=0.9))
    ax.set_aspect('equal', adjustable='datalim')
    ax.text(2.6, 2.1, 'Redundant pair', color=TEAL, fontsize=12, ha='center', va='center', fontweight='bold')
    ax.text(2.6, 1.4, 'two films the same:\nshows the shared error', color=FG, fontsize=SMALL, ha='center', va='top', linespacing=1.35)
    ax.text(7.4, 2.1, 'Diverse pair', color=ORANGE, fontsize=12, ha='center', va='center', fontweight='bold')
    ax.text(7.4, 1.4, 'two films that differ:\nadds rank', color=FG, fontsize=SMALL, ha='center', va='top', linespacing=1.35)
    save(fig, 'device-design-values', 'Four design values of the reference build',
         'Four panels. Top left, calculated: film thickness equals film volume over the 37 square millimetre well '
         'area, 27 micrometres at 1 microlitre and 135 micrometres at 5 microlitres. Top right, calculated: response '
         'time scales as thickness squared over the diffusion coefficient, so relative to 1 microlitre it is 4, 9, 16 '
         'and 25 times longer at 2, 3, 4 and 5 microlitres. Bottom left: the test atmospheres on axes of temperature '
         'and relative humidity; simulated breath spans 31 to 35 degrees Celsius and 42 to 91 percent relative '
         'humidity with 4 to 6 percent carbon dioxide, and dry gas lies along zero humidity. Bottom right: the '
         'four-element array as four discs, a redundant pair of two identical films and a diverse pair of two '
         'different films.')


# ---------------------------------------------------------------- build/b5-sampling-path.md
def b5_three_routes():
    """The three paths of step 4 and the two ratios of step 5, with the limits of the acceptance table."""
    fig, ax = diagram('Three paths, two recoveries', size=(11, 5.9), xlim=(0, 13.6), ylim=(0, 6.9))
    cols = {'bag': (2.75, 1.5, 'Bag', ORANGE), 'filter': (4.85, 1.6, 'Filter', BLUE), 'dryer': (7.05, 1.6, 'Dryer', PURPLE),
            'cell': (9.25, 1.5, 'Flow cell', TEAL), 'pump': (11.35, 2.1, 'Flow meter\nand pump', MUTED)}
    rows = [(5.75, 'Direct', ['bag', 'cell', 'pump']), (3.75, 'Filter,\ndryer bypassed', ['bag', 'filter', 'cell', 'pump']),
            (1.75, 'Filter\nand dryer', ['bag', 'filter', 'dryer', 'cell', 'pump'])]
    for y, name, used in rows:
        ax.text(0.15, y, name, color=FG, fontsize=12, fontweight='bold', va='center', linespacing=1.3)
        ax.plot([cols['bag'][0] + 1.5, cols['pump'][0]], [y, y], color=MUTED, lw=2.0, zorder=0)
        for key in used:
            x0, w, text, color = cols[key]
            box(ax, x0, y - 0.42, w, 0.84, text, color=color, fontsize=SMALL)
        if 'dryer' not in used and 'filter' in used:
            ax.text(cols['dryer'][0] + 0.8, y + 0.24, 'bypass', color=MUTED, fontsize=SMALL, ha='center', va='center')
        arrow(ax, (cols['cell'][0] + 1.5, y), (cols['pump'][0] - 0.02, y), color=MUTED, lw=2.0)
    ax.text(2.75, 4.75, 'Filter recovery = filter plateau ÷ direct plateau', color=BLUE, fontsize=12, va='center')
    ax.text(13.45, 4.75, 'pass: at least 0.95', color=BLUE, fontsize=SMALL, va='center', ha='right')
    ax.text(2.75, 2.75, 'Dryer recovery = dryer plateau ÷ bypass plateau', color=PURPLE, fontsize=12, va='center')
    ax.text(13.45, 2.75, 'below 0.90: use the bypass', color=PURPLE, fontsize=SMALL, va='center', ha='right')
    ax.text(6.8, 0.72, 'Every run: 20 s of dry air, 120 s of the vapour, 180 s of dry air.', color=FG, fontsize=SMALL,
            ha='center', va='center')
    ax.text(6.8, 0.25, 'Plateau: the mean of the last 20 s of the exposure, less the baseline.', color=MUTED, fontsize=SMALL,
            ha='center', va='center')
    save(fig, 'b5-three-routes', 'The three test paths of stage B5 and the two recoveries they give',
         'Three rows of blocks joined by straight lines, each ending at the flow cell followed by the flow meter and '
         'pump. Direct: the bag feeds the cell. Filter with the dryer bypassed: bag, filter, bypass, cell. Filter and '
         'dryer: bag, filter, dryer, cell. Filter recovery is the filter plateau over the direct plateau and must be at '
         'least 0.95. Dryer recovery is the dryer plateau over the bypass plateau; a vapour below 0.90 is measured on '
         'bypass. Every run is 20 seconds of dry air, 120 seconds of the vapour and 180 seconds of dry air, and the '
         'plateau is the mean of the last 20 seconds of the exposure less the baseline.')


def b5_bracketed_storage():
    """Step 4 of the stored-sample check: fresh reference, stored sample, matched blank, fresh reference. Synthetic."""
    rng = np.random.default_rng(54)
    names = ['Fresh\nreference', 'Stored\nsample', 'Matched\nblank', 'Fresh\nreference']
    colors = [TEAL, ORANGE, MUTED, TEAL]
    cases = [('References agree: read the result', [1.00, 0.88, 0.02, 0.99]),
             ('References disagree: unresolved', [1.00, 0.88, 0.02, 0.85])]
    band = 0.04                                                             # repeatability declared before the test
    fig, axes = figure(1, 2, size=(11.5, 4.9), sharey=True)
    summary = []
    for ax, (title, levels) in zip(axes, cases):
        reads = np.array([level + rng.normal(0, 0.012, 3) for level in levels])
        reads /= reads[0].mean()
        means = reads.mean(axis=1)
        ax.axhspan(1 - band, 1 + band, color=TEAL, alpha=0.18, lw=0)
        ax.bar(range(4), means, width=0.62, color=colors, alpha=0.85)
        for k in range(4):
            ax.plot(k + np.array([-0.14, 0, 0.14]), reads[k], 'o', color=FG, ms=5)
            ax.text(k, means[k] + 0.07, f'{means[k]:.2f}', color=FG, fontsize=SMALL, ha='center')
        agree = abs(means[3] - means[0]) <= band
        note = (f'stored ÷ fresh = {means[1] / means[[0, 3]].mean():.2f}' if agree
                else f'references differ by {abs(means[3] - means[0]):.2f}:\nlook for drift first')
        ax.text(1.5, 1.27, note, color=FG if agree else RED, fontsize=12, ha='center', va='center')
        ax.set(title=title, ylim=(0, 1.42), xticks=range(4))
        ax.set_xticklabels(names, fontsize=SMALL, color=FG)
        ax.grid(True, axis='y', lw=0.6)
        summary.append((agree, means))
    axes[0].set_ylabel('Signal less baseline (first reference = 1)')
    axes[1].text(3.45, 1 + band + 0.012, 'declared repeatability', color=TEAL, fontsize=SMALL, ha='right', va='bottom')
    assert summary[0][0] and not summary[1][0]
    a, b = summary[0][1], summary[1][1]
    save(fig, 'b5-bracketed-storage', 'A stored sample bracketed by fresh references, in two synthetic cases',
         'Synthetic data in two panels. Each shows four runs in order as bars with three readings each: a fresh '
         'reference, the stored sample, a matched blank and a second fresh reference, scaled so the first reference '
         f'is 1. A shaded band marks a declared repeatability of plus or minus {band:.2f}. Left: the references read '
         f'{a[0]:.2f} and {a[3]:.2f}, inside the band, the blank reads {a[2]:.2f}, and the stored sample reads '
         f'{a[1]:.2f}, so stored over fresh is {a[1] / a[[0, 3]].mean():.2f}. Right: the stored sample again reads '
         f'{b[1]:.2f}, but the second reference reads {b[3]:.2f}, outside the band, so the storage result is unresolved '
         'until instrument drift is addressed.')


# ---------------------------------------------------------------- build/b6-base-electronics.md
def b6_record_pipeline():
    """Steps 1 to 3 of stage B6 as a chain, the nine stamped fields, and the storage sum from the parts table."""
    records = 8 * 3600 * 10
    assert records == 288000 and round(records * 32 / 1e6, 1) == 9.2
    fig, ax = diagram('From a timer tick to a stored record', size=(11, 5.9), xlim=(0, 13.6), ylim=(0, 6.9))
    blocks = [(0.35, 1.9, 'Hardware timer\n1 kHz', TEAL), (2.6, 1.55, 'Conversion', TEAL),
              (4.5, 2.05, 'Interrupt:\nresult to buffer', TEAL), (7.25, 2.2, 'Mean of 100:\n10 records a second', FG),
              (10.1, 1.45, 'Storage\nfirst', ORANGE), (11.9, 1.4, 'Radio\ncopy', ORANGE)]
    y = 4.65
    for k, (x0, w, text, color) in enumerate(blocks):
        box(ax, x0, y - 0.45, w, 0.9, text, color=color, fontsize=SMALL)
        if k:
            px, pw = blocks[k - 1][0], blocks[k - 1][1]
            arrow(ax, (px + pw + 0.03, y), (x0 - 0.03, y), color=MUTED, lw=1.7)
    frame(ax, 0.15, 3.95, 6.6, 2.15, color=TEAL)
    ax.text(0.35, 5.78, 'On the timer: a sample never waits', color=TEAL, fontsize=SMALL, va='center')
    frame(ax, 9.9, 3.95, 3.6, 2.15, color=ORANGE)
    ax.text(10.1, 5.78, 'Main loop: may wait', color=ORANGE, fontsize=SMALL, va='center')
    fields = ['sample\ncounter', 'unit\nclock', 'raw\ncode', 'range', 'set\npotential', 'film\ntemperature',
              'supply\nvoltage', 'cartridge\nidentity', 'flag\nbits']
    cell = 13.2 / len(fields)
    for k, text in enumerate(fields):
        ax.add_patch(Rectangle((0.2 + k * cell, 1.45), cell, 1.0, facecolor=BG, edgecolor=PURPLE, lw=1.6))
        ax.text(0.2 + (k + 0.5) * cell, 1.95, text, color=FG, fontsize=SMALL, ha='center', va='center', linespacing=1.25)
    arrow(ax, (8.35, 4.17), (8.35, 3.2), color=PURPLE, lw=1.7)
    ax.text(0.2, 2.85, 'One record of 32 bytes: nine fields stamped on every mean', color=PURPLE, fontsize=12, va='center')
    ax.text(6.8, 0.6, f'8 h × 3,600 s × 10 records a second = {records:,} records × 32 bytes = {records * 32 / 1e6:.1f} MB',
            color=FG, fontsize=12, ha='center', va='center')
    save(fig, 'b6-record-pipeline', 'The path of one sample in the stage B6 base, from timer to storage',
         'A chain of six blocks. A hardware timer at 1 kilohertz starts each conversion and an interrupt puts the '
         'result in a buffer; these three never wait. The mean of each 100 conversions makes ten records a second. '
         'Each record is written to storage first and then copied by radio; these two run in the main loop, which may '
         'wait. Below, one record of 32 bytes as a strip of nine stamped fields: sample counter, unit clock, raw code, '
         'range, set potential, film temperature, supply voltage, cartridge identity and flag bits. Eight hours at '
         f'ten records a second is {records:,} records, or {records * 32 / 1e6:.1f} megabytes.')


def b6_decision_replay():
    """The decision cases of the page's table run on an invented replay stream. Synthetic."""
    rng = np.random.default_rng(66)
    dt, on, off, dwell = 0.1, 60.0, 40.0, 5.0
    t = np.arange(0, 120, dt)
    level = np.full_like(t, 20.0)
    level[(t >= 15) & (t < 18)] = 76                                        # shorter than the dwell
    level[(t >= 35) & (t < 60)] = 80                                        # sustained
    between = (t >= 60) & (t < 78)
    level[between] = 50 + 6 * np.sin(2 * np.pi * (t[between] - 60) / 6)     # between the two thresholds
    level[(t >= 96) & (t < 99)] = 76                                        # a dwell that the gap breaks
    signal = level + rng.normal(0, 1.5, t.size)
    signal[(t >= 99) & (t < 108)] = np.nan                                  # a gap
    state, pending, states = 'READY', 0.0, []
    for value in signal:
        if np.isnan(value):
            state, pending = 'INVALID', 0.0
        elif state in ('READY', 'INVALID'):
            state = 'READY'
            pending = pending + dt if value >= on else 0.0
            if pending >= dwell:
                state, pending = 'EVENT', 0.0
        else:
            pending = pending + dt if value < off else 0.0
            if pending >= dwell:
                state, pending = 'READY', 0.0
        states.append(state)
    states = np.array(states)
    start, end = t[states == 'EVENT'][0], t[states == 'EVENT'][-1] + dt
    assert abs(start - 40) < 0.5 and abs(end - 83) < 0.6 and (states == 'EVENT').sum() == round((end - start) / dt)

    fig, axes = figure(2, 1, size=(11, 5.8), sharex=True, gridspec_kw={'height_ratios': [3.4, 1]})
    ax = axes[0]
    ax.plot(t, signal, color=FG, lw=1.6)
    ax.axhline(on, color=ORANGE, lw=1.6, ls=(0, (5, 3)))
    ax.axhline(off, color=BLUE, lw=1.6, ls=(0, (5, 3)))
    ax.text(119.3, on + 2.5, 'on-threshold', color=ORANGE, fontsize=SMALL, ha='right')
    ax.text(119.3, off - 6.5, 'off-threshold', color=BLUE, fontsize=SMALL, ha='right')
    for x, y, text in [(16.5, 86, '1  too brief'), (38, 93, '2  event after\nthe 5 s dwell'), (69, 66, '3  held'),
                       (88, 8, '4  released after its dwell'), (103.5, 86, '5  gap: invalid,\ndwell broken')]:
        ax.text(x, y, text, color=FG, fontsize=SMALL, ha='center', va='center', linespacing=1.3)
    ax.axvspan(99, 108, color=RED, alpha=0.15, lw=0)
    ax.set(ylabel='Replayed value (arbitrary units)', ylim=(0, 104), xlim=(0, 120), title='A replay stream that exercises the decision cases')
    ax.grid(True, lw=0.6)
    ax = axes[1]
    for name, color in [('READY', BLUE), ('EVENT', ORANGE), ('INVALID', RED)]:
        ax.fill_between(t, 0, 1, where=states == name, color=color, alpha=0.85, lw=0, step='post')
    for x, name in [(20, 'READY'), ((start + end) / 2, 'EVENT'), (91, 'READY'), (103.5, 'INVALID'), (114, 'READY')]:
        ax.text(x, 0.5, name, color=BG, fontsize=SMALL, ha='center', va='center', fontweight='bold')
    ax.set(ylim=(0, 1), yticks=[], xlabel='Unit acquisition time (s)', ylabel='Decision')
    save(fig, 'b6-decision-replay', 'A synthetic replay stream and the decision state it should produce',
         'Synthetic data in two stacked panels sharing a time axis of 120 seconds. Top: an invented replayed value '
         'with an on-threshold at 60 and an off-threshold at 40, and a dwell of 5 seconds. A crossing of 3 seconds at '
         '15 seconds gives no event. A sustained crossing from 35 seconds gives an event after the dwell, at '
         f'{start:.0f} seconds. From 60 to 78 seconds the value moves between the two thresholds and the event '
         f'persists. The value then falls below the off-threshold and the decision returns to ready at {end:.0f} '
         'seconds. A new crossing at 96 seconds is cut by a gap in the data from 99 to 108 seconds: the decision is '
         'invalid at once and no event is raised. Bottom: the decision as a coloured strip, ready, event, ready, '
         'invalid, ready.')


# ---------------------------------------------------------------- odk-track.md
def odk_repeated_trials():
    """O3: five repeated trials aligned on an independently logged stimulus. Synthetic; not a kit recording."""
    rng = np.random.default_rng(303)
    t = np.arange(-30, 150, 0.5)
    delay, rise, fall, on_for = 4.0, 8.0, 22.0, 60.0

    def shape(amplitude):
        up = np.where(t > delay, 1 - np.exp(-(t - delay) / rise), 0.0)
        peak = 1 - np.exp(-(on_for) / rise)
        down = np.where(t > on_for + delay, peak * np.exp(-(t - on_for - delay) / fall), up)
        return amplitude * np.where(t > on_for + delay, down, up)

    baselines = [12.0, 12.3, 12.5, 12.9, 13.1]
    trials = [shape(a) + rng.normal(0, 0.025, t.size) for a in (1.00, 0.95, 1.04, 0.0, 0.97)]
    wander = np.zeros(t.size)                                               # trial 4: disturbed, no stable plateau
    for k in range(1, t.size):
        wander[k] = 0.97 * wander[k - 1] + rng.normal(0, 0.018)
    trials[3] = 0.3 * shape(1.0) + wander - wander[t < 0].mean() + rng.normal(0, 0.025, t.size)
    stable = [0, 1, 2, 4]
    base = (t >= -30) & (t < 0)
    last = (t >= 40) & (t < 60)
    plateau = [tr[last].mean() - tr[base].mean() for tr in trials]
    mean = np.mean([trials[k] for k in stable], axis=0)
    seen = t[(t > 0) & (mean > 0.1 * np.mean([plateau[k] for k in stable]))][0]

    fig, axd = plt.subplot_mosaic([['a', 'b'], ['a', 'c']], figsize=(11.5, 5.4), layout='constrained', width_ratios=[2.2, 1])
    ax = axd['a']
    ax.axvspan(0, on_for, color=ORANGE, alpha=0.13, lw=0)
    ax.axvspan(-30, 0, color=BLUE, alpha=0.10, lw=0)
    for k, trial in enumerate(trials):
        ax.plot(t, trial, color=RED if k == 3 else MUTED, lw=1.3, ls='-', alpha=0.95 if k == 3 else 0.75)
    ax.plot(t, mean, color=TEAL, lw=2.8)
    ax.text(-15, 1.24, 'baseline\nwindow', color=BLUE, fontsize=SMALL, ha='center', va='center')
    ax.text(30, 1.24, 'stimulus on,\nlogged independently', color=ORANGE, fontsize=SMALL, ha='center', va='center')
    ax.text(105, 1.24, 'recovery window', color=FG, fontsize=SMALL, ha='center', va='center')
    ax.annotate(f'first rise {seen:.0f} s after\nthe logged start', (seen, 0.1), (9, -0.25), color=FG, fontsize=SMALL,
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.text(90, 0.72, 'mean of four trials', color=TEAL, fontsize=SMALL)
    ax.text(29, 0.56, 'trial 4:\nno stable response', color=RED, fontsize=SMALL, linespacing=1.3)
    ax.set(xlabel='Time from the logged start of the stimulus (s)', ylabel='Channel output less baseline (kit units)',
           title='Five trials, overlaid', xlim=(-30, 150), ylim=(-0.33, 1.4))
    ax.grid(True, lw=0.6)
    n = np.arange(1, 6)
    ax = axd['b']
    ax.plot(n[stable], np.array(plateau)[stable], 'o', color=TEAL, ms=8)
    ax.plot([4], [plateau[3]], 'o', mfc=BG, mec=RED, mew=2, ms=8)
    ax.set(title='Response', ylim=(0, 1.25), xlim=(0.5, 5.5), xticks=n)
    ax.tick_params(labelbottom=False)
    ax.grid(True, lw=0.6)
    ax = axd['c']
    ax.plot(n, baselines, 'o-', color=ORANGE, ms=7, lw=1.6)
    ax.set(title='Baseline before the trial', xlabel='Trial', xlim=(0.5, 5.5), xticks=n, ylim=(11.6, 13.5))
    ax.grid(True, lw=0.6)
    save(fig, 'odk-repeated-trials', 'Five repeated response-and-recovery trials, overlaid and summarised',
         'Synthetic data, not a kit recording. Left: five trials aligned on the independently logged start of a '
         '60 second stimulus, with a 30 second baseline window before it and a 90 second recovery window after it. '
         f'Four trials rise together, first leaving the baseline about {seen:.0f} seconds after the logged start, '
         'level off near one unit and recover over about a minute; their mean is drawn bold. Trial 4 wanders and has '
         'no stable response; it is kept and marked. Right, top: the response of each trial, with trial 4 as an open '
         f'marker. Right, bottom: the baseline before each trial drifts upward from {baselines[0]} to {baselines[-1]} units.')


def odk_held_out_day():
    """O4: rows shuffled into train and test, against one complete day held out. A concept picture, no scores."""
    rng = np.random.default_rng(404)
    fig, ax = diagram('Hold out a whole day, not a share of the rows', size=(11, 5.6), xlim=(0, 13.6), ylim=(0, 6.6))
    cells, cw, sw = 12, 0.135, 1.8
    for half, (x0, head, color) in enumerate([(0.2, 'Rows shuffled', RED), (7.1, 'A complete day reserved', TEAL)]):
        ax.text(x0, 6.0, head, color=color, fontsize=13, fontweight='bold', va='center')
        for d in range(3):
            y = 4.75 - d * 1.05
            ax.text(x0, y + 0.3, f'Day {d + 1}', color=FG, fontsize=SMALL, va='center')
            for sidx in range(3):
                xs = x0 + 1.0 + sidx * sw
                held = rng.random(cells) < 0.25 if half == 0 else np.full(cells, d == 2)
                if half == 0 and not held.any():
                    held[rng.integers(cells)] = True
                for c in range(cells):
                    ax.add_patch(Rectangle((xs + c * cw, y), cw - 0.02, 0.6, facecolor=ORANGE if held[c] else TEAL,
                                           edgecolor='none'))
        ax.text(x0 + 1.0, 5.52, 'three sessions a day, each a run of rows', color=MUTED, fontsize=SMALL, va='center')
    ax.text(0.2, 1.75, 'Neighbouring rows of one event sit on\nboth sides. The score flatters the model.', color=FG,
            fontsize=SMALL, va='center', linespacing=1.4)
    ax.text(7.1, 1.75, 'Features and settings are chosen on days\n1 and 2 only. Day 3 tests a new session.', color=FG,
            fontsize=SMALL, va='center', linespacing=1.4)
    ax.add_patch(Rectangle((0.2, 0.42), 0.3, 0.3, facecolor=TEAL, edgecolor='none'))
    ax.text(0.65, 0.57, 'used for training', color=FG, fontsize=SMALL, va='center')
    ax.add_patch(Rectangle((3.4, 0.42), 0.3, 0.3, facecolor=ORANGE, edgecolor='none'))
    ax.text(3.85, 0.57, 'held out for the test', color=FG, fontsize=SMALL, va='center')
    ax.text(13.4, 0.57, 'Report nine sessions on three days, not the row count.', color=MUTED, fontsize=SMALL, va='center',
            ha='right')
    save(fig, 'odk-held-out-day', 'Two ways to split recordings from three days: shuffled rows, or one day held out',
         'A concept picture with no scores. Each side shows three days of recordings, three sessions a day, each '
         'session a run of twelve rows. Left, rows shuffled: about a quarter of the rows in every session are marked '
         'as test rows, so neighbouring rows of one event fall on both sides of the split and the score flatters the '
         'model. Right, a complete day reserved: every row of days 1 and 2 is used for training and every row of day '
         '3 is held out, so features and settings are chosen on days 1 and 2 only and day 3 tests a new session. '
         'Report nine sessions on three days, not the row count.')


def fact_fast_odour_patterns():
    """40 Hz (Ackels et al. 2021, mice) and 60 Hz (Dennler et al. 2024, a miniature electronic nose)."""
    fig, ax = spot(axes=True)
    ax.barh([1, 0], [40, 60], height=0.55, color=[TEAL, '#ff9ecf'])
    ax.text(42, 1, '40 Hz', color=FG, fontsize=13, va='center')
    ax.text(62, 0, '60 Hz', color=FG, fontsize=13, va='center')
    ax.set_yticks([1, 0])
    ax.set_yticklabels(['mice', 'electronic\nnose'], fontsize=12.5, color=FG)
    ax.set(xlim=(0, 82), ylim=(-0.55, 1.55), xticks=[0, 20, 40, 60])
    ax.set_xlabel('odour pattern rate (Hz)', fontsize=12)
    ax.tick_params(labelsize=12)
    save_spot(fig, 'fact-fast-odour-patterns', 'Odour patterns followed at 40 hertz by mice and 60 hertz by an electronic nose',
              'Two horizontal bars: mice discriminate odour patterns fluctuating at up to 40 hertz; a miniature '
              'electronic nose encoded patterns switching at up to 60 hertz.')


# ---------------------------------------------------------------- build-ladder.md
def build_pass_marks():
    """One number from each stage's summary on the build-track page."""
    text = (OUT.parents[1] / 'build-ladder.md').read_text()
    for phrase in ('within a factor of two', 'within 2 %', 'within 15 % of prediction', 'nitrogen, dry air and humid air',
                   'twenty times', 'within 0.5 Ω', 'above 1 GΩ', 'with and without bypass', 'eight-hour unattended run',
                   'no missed samples', 'on a different day', 'two identical and two different', 'two calibrated units'):
        assert phrase in text, phrase
    cards = [('B0', '× 2', 'prediction within a\nfactor of two of B3'), ('B1', '2 %', 'known resistor and\ncapacitor recovered'),
             ('B2', '15 %', 'film resistance\nagainst prediction'), ('B3', '3', 'blanks: nitrogen,\ndry air, humid air'),
             ('B4', '20', 'insertions, within\n0.5 Ω, above 1 GΩ'), ('B5', '2', 'paths for each vapour:\ndryer and bypass'),
             ('B6', '8 h', 'unattended, with\nno missed samples'), ('B7', '2', 'days: the limit is\nchecked on the second'),
             ('B8', '4', 'films: two identical,\ntwo different'), ('B9', '2', 'units on one robot,\nin repeated trials')]
    fig, ax = diagram('One number to remember from each stage', size=(11, 5.3), xlim=(0, 13.6), ylim=(0, 6.3))
    w, h = 2.56, 2.75
    for k, (stage, number, note) in enumerate(cards):
        x0, y0 = 0.1 + (k % 5) * (w + 0.15), 3.3 - (k // 5) * (h + 0.25)
        frame(ax, x0, y0, w, h, color=GRID, ls='-')
        ax.text(x0 + 0.2, y0 + h - 0.33, stage, color=ORANGE, fontsize=12, fontweight='bold', va='center')
        ax.text(x0 + w / 2, y0 + 1.62, number, color=TEAL, fontsize=27, fontweight='bold', ha='center', va='center')
        ax.text(x0 + w / 2, y0 + 0.58, note, color=FG, fontsize=SMALL, ha='center', va='center', linespacing=1.3)
    save(fig, 'build-pass-marks', 'One number from the acceptance test of each of the ten build stages',
         'Ten cards in two rows, one for each stage. '
         + ' '.join(f'{stage}: {number.replace("× 2", "times 2")}, {note.replace(chr(10), " ")}.' for stage, number, note in cards))


FIGURES = [b0_model_graph, b4_four_checks, m09_pumped_or_pressed, device_design_values, b5_three_routes,
           b5_bracketed_storage, b6_record_pipeline, b6_decision_replay, odk_repeated_trials, odk_held_out_day,
           fact_fast_odour_patterns, build_pass_marks]

if __name__ == '__main__':
    wanted = sys.argv[1:]
    for draw in FIGURES:
        if not wanted or any(word in draw.__name__ for word in wanted):
            draw()
