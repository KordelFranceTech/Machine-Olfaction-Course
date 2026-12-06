"""Figures for the breath inlet, sampler, base unit, free volume, alignment and API map.

Run from the repository root:

    python3 tools/figures/coverage.py
"""
from style import (plt, np, figure, diagram, box, arrow, save as save_figure, OUT, BG, FG, MUTED, GRID,
                   TEAL, ORANGE, BLUE, PURPLE, RED, Rectangle, Circle, Polygon, FancyBboxPatch)
from matplotlib.patches import Ellipse

GREEN = '#a6e36e'


def save(fig, slug, title, description):
    save_figure(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().splitlines()) + '\n')


def line(ax, xs, ys, color=MUTED, lw=2.0, ls='-'):
    ax.plot(xs, ys, color=color, lw=lw, ls=ls, solid_capstyle='round')


# --------------------------------------------------------------------------- Module 07
def breath_inlet():
    fig, ax = diagram('A side-stream breath inlet', size=(11.8, 6.0), xlim=(0, 13), ylim=(0, 6.6))
    top, bot = 5.0, 4.0
    # wide main tube
    line(ax, [0.9, 8.3], [top, top], color=FG, lw=2.4)
    line(ax, [0.9, 5.25], [bot, bot], color=FG, lw=2.4)
    line(ax, [5.75, 8.3], [bot, bot], color=FG, lw=2.4)
    arrow(ax, (0.05, 4.5), (0.85, 4.5), color=ORANGE, lw=2.4)
    ax.text(0.05, 6.0, 'Exhaled breath, about 50 mL/s', color=ORANGE, fontsize=11, va='center', ha='left')
    # mouthpiece
    ax.add_patch(Rectangle((0.9, bot), 1.25, top - bot, facecolor='#16323a', edgecolor=TEAL, lw=1.6))
    ax.text(1.52, 4.5, 'Mouthpiece\nsingle-use', ha='center', va='center', fontsize=10, color=FG)
    ax.add_patch(Rectangle((1.05, 5.08), 0.95, 0.32, facecolor=BG, edgecolor=PURPLE, lw=1.4))
    ax.text(1.52, 5.24, 'code / NFC', ha='center', va='center', fontsize=8.6, color=PURPLE)
    # one-way valve (flap)
    line(ax, [2.7, 2.7], [bot, 4.38], color=TEAL, lw=2.2)
    line(ax, [2.7, 3.05], [top, 4.45], color=TEAL, lw=2.6)
    ax.text(2.85, 3.62, 'One-way\nvalve', ha='center', va='center', fontsize=10, color=TEAL)
    # droplet trap: offset perforated discs
    for i, x in enumerate([3.75, 4.0, 4.25]):
        if i % 2 == 0:
            line(ax, [x, x], [bot, 4.62], color=BLUE, lw=2.2)
        else:
            line(ax, [x, x], [4.38, top], color=BLUE, lw=2.2)
    ax.text(4.0, 3.62, 'Droplet\ntrap', ha='center', va='center', fontsize=10, color=BLUE)
    # pressure tap
    line(ax, [4.85, 4.85], [top, 5.55], color=PURPLE, lw=1.8)
    box(ax, 4.1, 5.55, 1.5, 0.55, 'Pressure sensor', color=PURPLE, fontsize=9.6)
    # vent
    arrow(ax, (8.35, 4.5), (9.5, 4.5), color=MUTED, lw=2.2)
    ax.text(9.6, 4.5, 'Vent: about 97 %\nof the breath', color=MUTED, fontsize=10.5, va='center', ha='left')
    ax.text(6.9, 4.5, 'wide bore, low resistance', color=MUTED, fontsize=10, va='center', ha='center',
            style='italic')
    # side stream
    line(ax, [5.25, 5.25, 6.12], [bot, 2.05, 2.05], color=TEAL, lw=2.2)
    line(ax, [5.75, 5.75, 6.12], [bot, 2.55, 2.55], color=TEAL, lw=2.2)
    arrow(ax, (5.5, 3.9), (5.5, 2.75), color=TEAL, lw=1.4)
    ax.text(5.05, 3.05, 'Side stream\n100 mL/min', color=TEAL, fontsize=10.5, va='center', ha='right')
    names = ['Filter\nabout 1 µm', 'Dryer\nor bypass', 'Flow cell\nand film', 'Flow meter\nand pump']
    x = 6.15
    for i, name in enumerate(names):
        box(ax, x, 1.75, 1.45, 1.1, name, color=TEAL, fontsize=10)
        if i < len(names) - 1:
            arrow(ax, (x + 1.48, 2.3), (x + 1.7 - 0.03, 2.3), color=TEAL, lw=1.6)
        x += 1.7
    ax.text(6.5, 0.75, 'The person sets the flow in the wide tube. The pump sets the flow at the film.',
            ha='center', va='center', fontsize=11.5, color=FG)
    ax.text(6.5, 0.28, 'Validated with a breath simulator, never a person.', ha='center', va='center',
            fontsize=10.5, color=MUTED)
    save(fig, 'm07-breath-inlet', 'A side-stream breath inlet',
         'Side view. Exhaled breath at about 50 millilitres per second enters a wide single-use mouthpiece carrying '
         'a printed code or NFC tag, then passes a one-way valve, a droplet trap of offset perforated discs and a '
         'pressure tap before venting. A side-stream port draws 100 millilitres per minute, about 3 percent, '
         'through a filter of about one micrometre, a dryer or bypass, the flow cell with its film, and a flow '
         'meter and pump. The person sets the flow in the wide tube; the pump sets the flow at the film.')


def branch_balance():
    fig, axes = figure(1, 2, size=(11.5, 4.9))
    ax = axes[0]
    e = np.linspace(-20, 20, 200)
    ax.plot(e, (1 + e / 100) ** 4, color=TEAL, label='Round bore: flow ∝ d⁴')
    ax.plot(e, (1 + e / 100) ** 3, color=ORANGE, label='Slot: flow ∝ h³')
    ax.axhline(1, color=GRID, lw=1.2)
    ax.plot([10], [1.1 ** 4], 'o', color=TEAL, ms=8)
    ax.annotate('+10 % bore\n1.46 × the flow', (10, 1.1 ** 4), (-18.5, 1.6), color=FG, fontsize=10.5,
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.set(xlabel='Error in bore or slot height (%)', ylabel='Flow relative to a nominal branch',
           title='Parallel branches magnify small errors')
    ax.grid(True, lw=0.6)
    ax.legend(loc='upper left')

    ax = axes[1]
    v = np.linspace(0, 5, 100)
    for q, c in [(50, ORANGE), (100, TEAL), (200, BLUE)]:
        ax.plot(v, v / q * 60, color=c, label=f'{q} mL/min')
    ax.plot([0.94], [0.94 / 100 * 60], 'o', color=TEAL, ms=8)
    ax.annotate('2 mm × 0.30 m line\n0.94 mL, 0.57 s', (0.94, 0.565), (2.5, 0.06), color=FG, fontsize=10.5,
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.set(xlabel='Sampling-line volume (mL)', ylabel='Delay to the film (s)',
           title='The price of a side stream is delay', ylim=(0, 6.2))
    ax.grid(True, lw=0.6)
    ax.legend(title='Side-stream flow', loc='upper left')
    save(fig, 'm07-branch-balance', 'Branch flow imbalance and sampling-line delay',
         'Left: flow in one parallel branch relative to a nominal branch against its dimensional error. A round '
         'bore follows the fourth power, so ten percent extra bore gives 1.46 times the flow; a slot follows the '
         'cube of its height. Right: delay to the film equals sampling-line volume over side-stream flow, '
         'for 50, 100 and 200 millilitres per minute; a 2 millimetre by 0.30 metre line holds 0.94 millilitres '
         'and adds 0.57 seconds at 100 millilitres per minute. Calculated from laminar-flow formulas.')


# --------------------------------------------------------------------------- Module 09
def sampler_anatomy():
    fig, ax = diagram('Anatomy of a two-port sampler', size=(11.8, 6.3), xlim=(0, 13), ylim=(0, 7.0))
    # bag body
    ax.add_patch(Ellipse((6.5, 5.0), 6.4, 2.3, facecolor='#13262d', edgecolor=FG, lw=2.2))
    ax.add_patch(Ellipse((6.5, 5.0), 6.0, 1.95, facecolor='none', edgecolor=GRID, lw=1.2, ls='--'))
    ax.text(6.5, 6.42, 'Two polymer sheets welded at the edge: the bag collapses as gas leaves',
            ha='center', va='center', fontsize=10.8, color=MUTED)
    # ports
    for x0, x1, name, col in [(1.2, 3.35, 'INLET', TEAL), (9.65, 11.8, 'OUTLET', ORANGE)]:
        ax.add_patch(Rectangle((x0, 4.82), x1 - x0, 0.36, facecolor=BG, edgecolor=col, lw=1.8))
        xm = (x0 + x1) / 2
        ax.add_patch(Polygon([[xm - 0.22, 4.72], [xm - 0.22, 5.28], [xm + 0.22, 5.0]], closed=True,
                             facecolor=col, edgecolor=col))
        line(ax, [xm + 0.24, xm + 0.24], [4.72, 5.28], color=col, lw=2.2)
        ax.text(xm, 5.62, name, ha='center', va='center', fontsize=10.5, color=col, fontweight='bold')
        ax.text(xm, 4.42, 'one-way valve', ha='center', va='center', fontsize=9.6, color=col)
    ax.add_patch(Rectangle((0.82, 4.7), 0.38, 0.6, facecolor=RED, edgecolor=RED))
    ax.add_patch(Rectangle((11.8, 4.7), 0.38, 0.6, facecolor=RED, edgecolor=RED))
    ax.text(1.0, 3.98, 'cap', ha='center', fontsize=9.6, color=RED)
    ax.text(11.98, 3.98, 'cap', ha='center', fontsize=9.6, color=RED)
    # direction mark and label
    arrow(ax, (4.3, 5.45), (5.9, 5.45), color=FG, lw=2.2)
    ax.text(5.1, 5.72, 'FLOW', ha='center', fontsize=9.5, color=FG)
    ax.add_patch(Rectangle((6.3, 4.35), 2.5, 0.95, facecolor=BG, edgecolor=PURPLE, lw=1.5))
    ax.text(7.2, 4.83, 'Sample ID\nfill time', ha='center', va='center', fontsize=9.4, color=FG)
    for i in range(4):
        for j in range(4):
            if (i * 3 + j * 5 + i * j) % 3:
                ax.add_patch(Rectangle((8.12 + i * 0.14, 4.52 + j * 0.14), 0.12, 0.12, facecolor=PURPLE,
                                       edgecolor='none'))
    # delivery options
    ax.text(0.3, 3.3, 'PUMPED DRAW  ·  metered flow; the build uses this', color=TEAL, fontsize=11,
            fontweight='bold', va='center')
    xs = [0.3, 2.75, 5.2, 7.65]
    names = ['Bag, inlet capped', 'Flow cell', 'Flow meter', 'Pump']
    for i, (x, n) in enumerate(zip(xs, names)):
        box(ax, x, 2.2, 2.1, 0.75, n, color=TEAL, fontsize=10.2)
        if i < 3:
            arrow(ax, (x + 2.13, 2.575), (x + 2.42, 2.575), color=TEAL, lw=1.5)
    ax.text(10.0, 2.575, 'flow set by the pump', color=MUTED, fontsize=10, va='center')
    ax.text(0.3, 1.55, 'PRESSED  ·  pressure = force ÷ contact area', color=ORANGE, fontsize=11,
            fontweight='bold', va='center')
    names = ['Plate on bag', 'Restrictor', 'Flow cell', 'Flow meter']
    for i, (x, n) in enumerate(zip(xs, names)):
        box(ax, x, 0.45, 2.1, 0.75, n, color=ORANGE, fontsize=10.2)
        if i < 3:
            arrow(ax, (x + 2.13, 0.825), (x + 2.42, 0.825), color=ORANGE, lw=1.5)
    ax.text(10.0, 0.825, 'flow falls as the\nbag flattens: log it', color=MUTED, fontsize=10, va='center')
    save(fig, 'm09-sampler-anatomy', 'Anatomy of a two-port gas sampler and two ways to deliver its sample',
         'A compliant bag made of two polymer sheets welded at the edge collapses as gas leaves. Its inlet and '
         'outlet each carry a one-way valve and a cap; an arrow marks flow direction and a label carries the '
         'sample identifier, fill time and a machine-readable code. Below, two delivery methods. Pumped draw: bag '
         'with inlet capped, flow cell, flow meter, pump, with flow set by the pump. Pressed: a plate on the bag, '
         'a restrictor, flow cell and flow meter; pressure equals force over contact area and flow falls as the '
         'bag flattens, so it must be logged.')


# --------------------------------------------------------------------------- Module 10
def base_unit():
    fig, ax = diagram('The base unit around the measuring circuit', size=(11.8, 6.4), xlim=(0, 13), ylim=(0, 7.2))
    ax.add_patch(FancyBboxPatch((0.25, 0.35), 12.5, 6.1, boxstyle='round,pad=0.02,rounding_size=0.25',
                                facecolor='none', edgecolor=GRID, lw=1.6, ls='--'))
    ax.text(0.5, 6.18, 'Shielded, vented enclosure', color=MUTED, fontsize=10.5, va='center')
    w, h = 3.5, 1.25
    xs = [0.65, 4.75, 8.85]
    top = [('Operator interface\nlight · sound · vibration\ndisplay · app', ORANGE),
           ('Auxiliary sensors\ntemperature · humidity\npressure · motion · particles', BLUE),
           ('Position and time\nsatellite fix · surveyed point\nrobot pose · clock', BLUE)]
    mid = [('Front end, cartridge, heater\ncurrent and impedance', TEAL),
           ('Microcontroller\ntimer · records · flags\nacquisition and decision states', FG),
           ('Radio\nBluetooth · Wi-Fi\ncellular · mesh', PURPLE)]
    bottom = [('Power\ncell · USB · vehicle · solar\naverage and peak budget', ORANGE),
              ('Storage and security\nflash first · encrypted\nsigned firmware', PURPLE),
              ('Self-check and tamper evidence\ndummy cell · supply · clock\nlid switch · signed log', RED)]
    for row, y in [(top, 4.75), (mid, 2.95), (bottom, 0.75)]:
        for (text, col), x in zip(row, xs):
            box(ax, x, y, w, h, text, color=col, fontsize=9.9, lw=2.2 if 'Microcontroller' in text else 1.7)
    cx = xs[1] + w / 2
    arrow(ax, (xs[0] + w + 0.03, 3.575), (xs[1] - 0.03, 3.575), color=TEAL, lw=1.8)
    arrow(ax, (xs[1] + w + 0.03, 3.575), (xs[2] - 0.03, 3.575), color=PURPLE, lw=1.8)
    arrow(ax, (cx, 4.72), (cx, 4.23), color=BLUE, lw=1.6)
    arrow(ax, (cx, 2.92), (cx, 2.03), color=PURPLE, lw=1.6)
    arrow(ax, (xs[0] + w - 0.4, 4.72), (xs[1] + 0.35, 4.23), color=ORANGE, lw=1.4, style='<|-')
    arrow(ax, (xs[2] + 0.4, 4.72), (xs[1] + w - 0.35, 4.23), color=BLUE, lw=1.4)
    arrow(ax, (xs[0] + w - 0.4, 2.03), (xs[1] + 0.35, 2.92), color=ORANGE, lw=1.4)
    arrow(ax, (xs[2] + 0.4, 2.03), (xs[1] + w - 0.35, 2.92), color=RED, lw=1.4)
    save(fig, 'm10-base-unit', 'Blocks of a base unit around the measuring circuit',
         'Nine blocks inside a shielded, vented enclosure. The front end with cartridge and heater feeds a '
         'microcontroller that keeps the timer, records, flags and the acquisition and decision state machines, '
         'which feeds a radio: Bluetooth, Wi-Fi, cellular or mesh. Around the microcontroller: an operator '
         'interface with light, sound, vibration, display and app; auxiliary sensors for temperature, humidity, '
         'pressure, motion and particles; position and time; power from a cell, USB, a vehicle or solar; '
         'storage and security with flash first, encryption and signed firmware; and self-check with tamper '
         'evidence using a dummy cell, supply and clock checks, a lid switch and a signed log.')


def power_budget():
    fig, axes = figure(1, 2, size=(11.5, 4.9))
    ax = axes[0]
    configs = ['BLE', 'BLE,\nno heater', 'Wi-Fi', 'BLE +\nsatellite fix']
    loads = {'Microcontroller and front end': ([5, 5, 5, 5], MUTED),
             'Pump, 20 % duty': ([6, 6, 6, 6], TEAL),
             'Heater, 5 % duty': ([3.4, 0, 3.4, 3.4], ORANGE),
             'Radio, 5 % duty': ([0.4, 0.4, 6.0, 0.4], PURPLE),
             'Satellite receiver, continuous': ([0, 0, 0, 25], RED)}
    base = np.zeros(4)
    for name, (vals, col) in loads.items():
        ax.bar(configs, vals, bottom=base, color=col, label=name, width=0.62, edgecolor=BG)
        base += np.array(vals)
    for i, t in enumerate(base):
        ax.text(i, t + 0.8, f'{t:.1f} mA', ha='center', fontsize=10.5, color=FG)
    ax.set(ylabel='Average current (mA)', title='Where the charge goes', ylim=(0, 47))
    ax.grid(True, axis='y', lw=0.6)
    ax.legend(loc='upper left', fontsize=9.3)
    totals = base.copy()

    ax = axes[1]
    i_avg = np.linspace(8, 45, 200)
    for cap, c in [(500, ORANGE), (1000, TEAL), (2000, BLUE)]:
        ax.plot(i_avg, cap / i_avg, color=c, label=f'{cap:,} mAh')
    for t, name in zip(totals, ['BLE', 'no heater', 'Wi-Fi', 'satellite']):
        ax.plot([t], [1000 / t], 'o', color=TEAL, ms=7)
        ax.annotate(name, (t, 1000 / t), (t + 0.8, 1000 / t + 6), fontsize=9.8, color=FG)
    ax.set(xlabel='Average current (mA)', ylabel='Battery life (h)', title='Life is capacity over average current',
           ylim=(0, 260))
    ax.grid(True, lw=0.6)
    ax.legend(title='Cell capacity', loc='upper right')
    save(fig, 'm10-power-budget', 'Average-current budget and battery life for a base unit',
         'Left: stacked average current for four configurations. With Bluetooth Low Energy the unit averages '
         '14.8 milliamps: 5 for the microcontroller and front end, 6 for a pump at 20 percent duty, 3.4 for a '
         'heater at 5 percent duty and 0.4 for the radio. Without the heater it is 11.4; with Wi-Fi 20.4; with a '
         'continuous satellite receiver 39.8. Right: battery life in hours equals capacity over average current '
         'for 500, 1,000 and 2,000 milliamp-hour cells, with the four configurations marked on the 1,000 curve. '
         'Illustrative currents, not measurements.')


# --------------------------------------------------------------------------- Module 04
def _pack(rng, n, xlim, ylim, r, keep_out=()):
    pts = []
    tries = 0
    while len(pts) < n and tries < 20000:
        tries += 1
        p = np.array([rng.uniform(*xlim), rng.uniform(*ylim)])
        if all(np.hypot(*(p - q)) > 2 * r + 0.03 for q in pts) and \
                all(np.hypot(*(p - np.array(c))) > r + rr for c, rr in keep_out):
            pts.append(p)
    return pts


def free_volume():
    fig, ax = diagram('Where a dissolved vapour sits', size=(11.8, 6.6), xlim=(0, 13), ylim=(0, 7.0))
    ax.set_aspect('equal')
    rng = np.random.default_rng(7)
    r = 0.26
    # bulk
    ax.text(3.1, 6.45, 'In the bulk liquid', ha='center', fontsize=12, color=FG, fontweight='bold')
    ax.add_patch(Rectangle((0.5, 2.55), 5.2, 3.6, facecolor='#0f1d23', edgecolor=GRID, lw=1.2))
    hole = (3.1, 4.4)
    pts = _pack(rng, 38, (0.5 + r, 5.7 - r), (2.55 + r, 6.15 - r), r, keep_out=[(hole, 0.36)])
    for i, p in enumerate(pts):
        ax.add_patch(Circle(p, r, facecolor=ORANGE if i % 2 else BLUE, edgecolor=BG, lw=0.8, alpha=0.9))
    ax.add_patch(Circle(hole, 0.34, facecolor='none', edgecolor=FG, lw=1.4, ls='--'))
    ax.add_patch(Circle(hole, 0.15, facecolor=GREEN, edgecolor=BG))
    ax.annotate('cavity holding\na dissolved molecule', hole, (0.75, 1.95), fontsize=10.2, color=FG, va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    # interface
    ax.text(9.7, 6.45, 'At a charged gold surface', ha='center', fontsize=12, color=FG, fontweight='bold')
    ax.add_patch(Rectangle((7.1, 2.55), 5.2, 3.6, facecolor='#0f1d23', edgecolor=GRID, lw=1.2))
    ax.add_patch(Rectangle((7.1, 2.25), 5.2, 0.3, facecolor='#d9a441', edgecolor='none'))
    ax.text(12.42, 2.4, 'gold', fontsize=10, color='#d9a441', va='center')
    cav = (9.72, 3.37)
    for row, (y, col) in enumerate([(2.84, BLUE), (3.42, ORANGE), (4.0, BLUE)]):
        for k in range(9):
            x = 7.42 + k * 0.57 + (0.28 if row == 1 else 0)
            if x > 12.05:
                continue
            if row == 1 and abs(x - cav[0]) < 0.2:
                continue
            ax.add_patch(Circle((x, y), r, facecolor=col, edgecolor=BG, lw=0.8, alpha=0.9))
    upper = _pack(rng, 16, (7.1 + r, 12.3 - r), (4.55 + r, 6.15 - r), r)
    for i, p in enumerate(upper):
        ax.add_patch(Circle(p, r, facecolor=ORANGE if i % 2 else BLUE, edgecolor=BG, lw=0.8, alpha=0.9))
    ax.add_patch(Circle((cav[0], 3.42), 0.15, facecolor=GREEN, edgecolor=BG))
    ax.annotate('', (cav[0], 2.58), (cav[0], 3.24), arrowprops=dict(arrowstyle='-|>', color=GREEN, lw=1.8))
    ax.text(12.42, 3.42, 'ordered\nlayers', fontsize=10, color=MUTED, va='center')
    ax.text(12.42, 5.35, 'bulk', fontsize=10, color=MUTED, va='center')
    ax.add_patch(Circle((7.55, 1.95), 0.13, facecolor=BLUE, edgecolor='none'))
    ax.text(7.78, 1.95, 'anion', fontsize=10, color=FG, va='center')
    ax.add_patch(Circle((8.85, 1.95), 0.13, facecolor=ORANGE, edgecolor='none'))
    ax.text(9.08, 1.95, 'cation', fontsize=10, color=FG, va='center')
    ax.add_patch(Circle((10.25, 1.95), 0.11, facecolor=GREEN, edgecolor='none'))
    ax.text(10.46, 1.95, 'target molecule', fontsize=10, color=FG, va='center')
    # four steps
    steps = ['1 · Potential orders\nthe ion layers', '2 · Cavities favour\nsome molecules',
             '3 · Diffusion carries\nthe molecule to gold', '4 · Current or capacitance\nmoves off baseline']
    x = 0.5
    for i, s in enumerate(steps):
        box(ax, x, 0.35, 2.8, 1.05, s, color=TEAL, fontsize=10.2)
        if i < 3:
            arrow(ax, (x + 2.83, 0.875), (x + 3.17, 0.875), color=TEAL, lw=1.6)
        x += 3.2
    save(fig, 'm04-free-volume', 'Free volume in an ionic liquid and a four-step working model of sensing',
         'Schematic, not to scale. Left: anions and cations in the bulk liquid with gaps between them; one gap '
         'is a cavity holding a dissolved target molecule. Right: at a charged gold surface the ions form '
         'ordered alternating layers below disordered bulk; a target molecule sits in a gap within the layers '
         'and an arrow shows it reaching the gold. Below, a four-step working model: the potential orders the '
         'ion layers; the cavities favour some molecules; diffusion carries the molecule to the gold; the '
         'current or capacitance moves off its baseline.')


# --------------------------------------------------------------------------- Module 18
def two_readers():
    fig, ax = diagram('Two readers of one molecule', size=(11.8, 6.4), xlim=(0, 13), ylim=(0, 7.2))
    box(ax, 5.0, 6.05, 3.0, 0.8, 'One molecule in air', color=FG, fontsize=12, lw=2.2)
    # human side
    ax.text(2.2, 5.55, 'A PERSON', color=PURPLE, fontsize=11.5, fontweight='bold', ha='center')
    human = ['About 400 receptor types', 'Memory and language', 'Words · intensity · pleasantness\n“citrus, fresh”']
    ys = [4.4, 3.25, 1.9]
    hs = [0.8, 0.8, 1.0]
    for t, y, h in zip(human, ys, hs):
        box(ax, 0.4, y, 3.6, h, t, color=PURPLE, fontsize=10.4)
    arrow(ax, (2.2, 4.37), (2.2, 4.08), color=PURPLE, lw=1.6)
    arrow(ax, (2.2, 3.22), (2.2, 2.93), color=PURPLE, lw=1.6)
    arrow(ax, (5.0, 6.3), (2.6, 5.25), color=PURPLE, lw=1.6)
    # machine side
    ax.text(9.9, 5.55, 'A MACHINE', color=TEAL, fontsize=11.5, fontweight='bold', ha='center')
    cells = [('Chemical interaction', 'resistance · current\ncapacitance', TEAL),
             ('Kinetics', 'rise time · onset time\nresponse to modulation', BLUE),
             ('Vibration', 'resonator frequency shift\ninfrared and Raman spectra', ORANGE),
             ('Optical', 'colour change of dyes\nabsorbed wavelengths', RED)]
    pos = [(7.0, 3.65), (10.0, 3.65), (7.0, 1.9), (10.0, 1.9)]
    for (name, out, col), (x, y) in zip(cells, pos):
        box(ax, x, y, 2.8, 1.55, '', color=col)
        ax.text(x + 1.4, y + 1.2, name, ha='center', va='center', fontsize=10.6, color=col, fontweight='bold')
        ax.text(x + 1.4, y + 0.58, out, ha='center', va='center', fontsize=9.6, color=FG)
    arrow(ax, (8.0, 6.3), (9.6, 5.25), color=TEAL, lw=1.6)
    # alignment
    box(ax, 3.2, 0.3, 6.6, 0.95, 'ALIGNMENT  ·  a learned map between the two,\nscored on held-out stimuli against a panel ceiling',
        color=GREEN, fontsize=10.6, lw=2.0)
    arrow(ax, (2.2, 1.87), (3.9, 1.28), color=GREEN, lw=1.6)
    arrow(ax, (9.9, 1.87), (9.1, 1.28), color=GREEN, lw=1.6)
    ax.text(5.5, 3.6, 'no shared\naxes', ha='center', va='center', fontsize=11, color=MUTED, style='italic')
    save(fig, 'm18-two-readers', 'How a person and a machine read the same molecule',
         'One molecule in air is read two ways. A person: binding across about 400 receptor types, then memory '
         'and language, giving words, intensity and pleasantness, for example citrus and fresh. A machine: four '
         'families of transducer. Chemical interaction gives resistance, current or capacitance. Kinetics gives '
         'rise time, onset time and response to modulation. Vibration gives a resonator frequency shift or '
         'infrared and Raman spectra. Optical gives the colour change of dyes or absorbed wavelengths. The two '
         'readings share no axes. Alignment is a learned map between them, scored on held-out stimuli against '
         'a panel ceiling.')


# --------------------------------------------------------------------------- ODK page
def api_map():
    fig, ax = diagram('From a kit to an application: which API does what', size=(11.8, 6.2),
                      xlim=(0, 13), ylim=(0, 7.0))
    box(ax, 0.3, 2.9, 1.9, 1.2, 'Scentience\nODK', color=GREEN, fontsize=12, lw=2.2)
    ax.text(3.95, 6.45, 'GET READINGS', color=TEAL, fontsize=10.8, fontweight='bold', ha='center')
    get = ['Mobile app\nrecord · export · edge OVLM', 'Bluetooth API\nread a kit from your program',
           'Sockets API\nPython · C++ · web · Rust', 'UAV Sockets API\ncommands · state · video']
    for i, t in enumerate(get):
        y = 5.0 - i * 1.45
        box(ax, 2.75, y, 2.4, 1.1, t, color=TEAL, fontsize=9.4)
        arrow(ax, (2.22, 3.5), (2.72, y + 0.55), color=TEAL, lw=1.2)
    ax.text(7.25, 6.45, 'ADD MEANING', color=PURPLE, fontsize=10.8, fontweight='bold', ha='center')
    mean = ['Local embeddings\nColipModel · 512 or 2,048 values', 'Hosted models\nOVLClient · molecule · sensor · ground',
            'Simulation\nplume and navigation · Isaac Sim', 'ScentNet\nopen multimodal dataset']
    for i, t in enumerate(mean):
        y = 5.0 - i * 1.45
        box(ax, 5.7, y, 3.1, 1.1, t, color=PURPLE, fontsize=9.4)
    for i in range(4):
        y = 5.0 - i * 1.45 + 0.55
        arrow(ax, (5.17, y), (5.67, y), color=MUTED, lw=1.2)
    ax.text(11.05, 6.45, 'BUILD', color=ORANGE, fontsize=10.8, fontweight='bold', ha='center')
    box(ax, 9.45, 1.75, 3.2, 3.5, 'Your application\n\nlogger and dashboard\nalert with validity\nrobot or drone search\nheld-out evaluation',
        color=ORANGE, fontsize=10.4, lw=2.2)
    for i in range(4):
        y = 5.0 - i * 1.45 + 0.55
        arrow(ax, (8.82, y), (9.42, 3.5 + (1.5 - i) * 0.5), color=ORANGE, lw=1.2)
    ax.text(6.5, 0.22, 'Entry points are documented at scentience.github.io/docs-api. Model output is a prediction to evaluate.',
            ha='center', va='center', fontsize=10, color=MUTED)
    save(fig, 'odk-api-map', 'Map of the Scentience developer interfaces and models',
         'The Scentience ODK feeds four ways to get readings: the mobile app for recording, export and the edge '
         'OVLM; the Bluetooth API for reading a kit from your own program; the Sockets API with Python, C++, web '
         'and Rust clients; and the UAV Sockets API for commands, state and video. Four resources add meaning: '
         'local embeddings through ColipModel with 512 or 2,048 values; hosted models through OVLClient for '
         'molecules, sensor windows and image grounding; simulation with plume and navigation environments and '
         'Isaac Sim; and ScentNet, an open multimodal dataset. All feed your application: a logger and dashboard, '
         'an alert with validity, a robot or drone search, and a held-out evaluation.')


# --------------------------------------------------------------------------- Module 05
def spin_coating():
    fig, axes = figure(1, 2, size=(11.5, 4.9))
    eta, rho, D = 0.0325, 1520.0, 7.3e-10
    ax = axes[0]
    t = np.linspace(2, 120, 300)
    for rpm, c in [(1000, ORANGE), (3000, TEAL), (6000, BLUE)]:
        w = rpm * 2 * np.pi / 60
        ax.plot(t, np.sqrt(3 * eta / (4 * rho * w ** 2 * t)) * 1e6, color=c, label=f'{rpm:,} rpm')
    w = 3000 * 2 * np.pi / 60
    h60 = np.sqrt(3 * eta / (4 * rho * w ** 2 * 60)) * 1e6
    ax.plot([60], [h60], 'o', color=TEAL, ms=8)
    ax.annotate(f'{h60:.1f} µm', (60, h60), (68, h60 * 2.2), color=FG, fontsize=10.5,
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.axhline(27, color=MUTED, lw=1.3, ls='--')
    ax.text(118, 24, '1 µL drop-cast film, 27 µm', color=MUTED, fontsize=10, ha='right', va='top')
    ax.set(yscale='log', xlabel='Spin time (s)', ylabel='Film thickness (µm)',
           title='Spinning thins a film to micrometres', ylim=(0.5, 200))
    ax.grid(True, which='both', lw=0.5)
    ax.legend(loc='upper right')

    ax = axes[1]
    L = np.logspace(-0.3, 2.3, 200)
    ax.plot(L, (L * 1e-6) ** 2 / D, color=TEAL)
    for thick, name, c, dx in [(h60, 'spin-coated', BLUE, 1.25), (27, '1 µL drop-cast', TEAL, 1.25),
                               (135, '5 µL drop-cast', ORANGE, 0.05)]:
        tt = (thick * 1e-6) ** 2 / D
        ax.plot([thick], [tt], 'o', color=c, ms=8)
        label = f'{name}\n{tt * 1e3:.1f} ms' if tt < 0.1 else f'{name}\n{tt:.0f} s'
        if dx > 1:
            ax.text(thick * 1.35, tt * 0.55, label, color=FG, fontsize=10, ha='left', va='top')
        else:
            ax.text(thick * 0.75, tt * 1.5, label, color=FG, fontsize=10, ha='right', va='bottom')
    ax.set(xscale='log', yscale='log', xlabel='Film thickness (µm)', ylabel='Diffusion time L²/D (s)',
           title='Thickness sets the wait, squared')
    ax.grid(True, which='both', lw=0.5)
    save(fig, 'm05-spin-coating', 'Spin-coated film thickness and the diffusion time it implies',
         'Left: thickness of a non-volatile ionic-liquid film against spin time at 1,000, 3,000 and 6,000 '
         'revolutions per minute, from the Emslie, Bonner and Peck relation with a viscosity of 32.5 millipascal '
         'seconds and a density of 1,520 kilograms per cubic metre. At 3,000 revolutions per minute for 60 '
         'seconds the film is 1.6 micrometres, against 27 micrometres for a one-microlitre drop-cast film. '
         'Right: diffusion time, thickness squared over a diffusion coefficient of 7.3e-10 square metres per '
         'second, on logarithmic axes: about 4 milliseconds spin-coated, 1 second for the one-microlitre film '
         'and 25 seconds for a five-microlitre film. Calculated, not measured.')


# --------------------------------------------------------------------------- Module 12 and stage B5
def breath_validity():
    rng = np.random.default_rng(11)
    t = np.arange(0, 10.01, 0.05)

    def breath(level, duration, wobble=0.02):
        up = 1 / (1 + np.exp(-(t - 0.8) / 0.12))
        down = 1 / (1 + np.exp((t - 0.8 - duration) / 0.15))
        return level * up * down * (1 + wobble * rng.standard_normal(t.size)).clip(0.8, 1.2)

    traces = [('valid', breath(50, 7.0), TEAL), ('too short', breath(51, 3.2), ORANGE),
              ('too weak', breath(33, 7.0), RED)]
    fig, axes = figure(1, 2, size=(11.5, 4.9))
    ax = axes[0]
    ax.axhspan(45, 55, color=TEAL, alpha=0.13, lw=0)
    ax.text(9.9, 56.5, 'accepted band: 50 mL/s ± 10 %', color=TEAL, fontsize=10, ha='right')
    for name, q, c in traces:
        ax.plot(t, q, color=c, label=name)
    ax.set(xlabel='Time (s)', ylabel='Exhaled flow from the pressure sensor (mL/s)',
           title='Three exhalations, one rule', ylim=(0, 66), xlim=(0, 10))
    ax.grid(True, lw=0.6)
    ax.legend(loc='lower center', ncol=3)

    ax = axes[1]
    ax.axhline(150, color=MUTED, lw=1.3, ls='--')
    ax.text(9.9, 142, 'airway dead space, about 150 mL', color=MUTED, fontsize=10, va='top', ha='right')
    for name, q, c in traces:
        v = np.cumsum(q) * 0.05
        ax.plot(t, v, color=c)
        inband = (q > 45) & (q < 55)
        ax.text(9.9, v[-1] + 8, f'{name}: {v[-1]:.0f} mL, {inband.sum() * 0.05:.1f} s in band', color=c,
                fontsize=10, ha='right', va='bottom')
    ax.set(xlabel='Time (s)', ylabel='Exhaled volume (mL)', title='Volume is the integral of flow',
           xlim=(0, 10), ylim=(0, 420))
    ax.grid(True, lw=0.6)
    save(fig, 'm12-breath-validity', 'Synthetic exhalation records judged by a flow-and-duration rule',
         'Synthetic data from a breath simulator model. Left: exhaled flow against time for three exhalations '
         'with the accepted band of 50 millilitres per second plus or minus ten percent shaded. The valid '
         'exhalation holds the band for about seven seconds; one is too short at about three seconds; one is '
         'too weak at about 33 millilitres per second. Right: exhaled volume, the integral of flow, with the '
         'airway dead space of about 150 millilitres marked; each trace is labelled with its final volume and '
         'its time inside the band. Only the valid exhalation meets a rule of six seconds in band.')


# --------------------------------------------------------------------------- ODK page
def application_steps():
    fig, ax = diagram('From a kit to an application in four steps', size=(11.8, 4.6), xlim=(0, 13), ylim=(0, 5.2))
    steps = [('1 · RECORD', 'O0–O2', 'App or SDK\nbaseline and one\nsupervised change', GREEN),
             ('2 · MODEL', 'O3–O4', 'Threshold or classifier\nscored on a session\nit has not seen', TEAL),
             ('3 · PROGRAM', 'O5', 'Bluetooth or Sockets API\nlogger, stream handler,\nstale-data check', PURPLE),
             ('4 · DEPLOY AND DEFEND', 'O6–O7', 'Robot or fixed node\nmodels for meaning\nbaseline comparison', ORANGE)]
    x = 0.35
    for i, (name, stage, body, col) in enumerate(steps):
        box(ax, x, 1.3, 2.75, 2.9, '', color=col, lw=2.0)
        ax.text(x + 1.375, 3.78, name, ha='center', va='center', fontsize=11, color=col, fontweight='bold')
        ax.text(x + 1.375, 3.28, stage, ha='center', va='center', fontsize=10.5, color=MUTED)
        ax.text(x + 1.375, 2.2, body, ha='center', va='center', fontsize=10.2, color=FG, linespacing=1.3)
        if i < 3:
            arrow(ax, (x + 2.8, 2.75), (x + 3.2, 2.75), color=MUTED, lw=1.8)
        x += 3.2
    ax.text(6.5, 0.6, 'Each step ends in evidence you keep: the export, the held-out score, the replayable log, the comparison.',
            ha='center', va='center', fontsize=10.8, color=FG)
    save(fig, 'odk-application-steps', 'Four steps from an ODK to an application',
         'Four steps. Record, at stages O0 to O2: use the app or SDK to capture a baseline and one supervised '
         'change. Model, at O3 to O4: a threshold or classifier scored on a session it has not seen. Program, at '
         'O5: the Bluetooth or Sockets API with a logger, a stream handler and a stale-data check. Deploy and '
         'defend, at O6 to O7: a robot or fixed node, models for meaning, and a baseline comparison. Each step '
         'ends in evidence you keep: the export, the held-out score, the replayable log and the comparison.')


if __name__ == '__main__':
    breath_inlet()
    branch_balance()
    sampler_anatomy()
    base_unit()
    power_budget()
    free_volume()
    two_readers()
    api_map()
    spin_coating()
    breath_validity()
    application_steps()
