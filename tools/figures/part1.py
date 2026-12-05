"""Figures for Part 1 (Modules 01-03) and build stages B0 and B1.

    python3 tools/figures/part1.py

Module figures are drawn from the equations on the pages and from published values named in each
description. Stage figures are drawn from the synthetic datasets in docs/assets/data/build/.
"""
import csv
import numpy as np
from style import (figure, diagram, box, arrow, save, DATA, Rectangle, Circle,
                   BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED)

BUILD = DATA / 'build'
F, R, T, P_STD, N_A, K_B = 96485.33212, 8.314462618, 298.15, 101325.0, 6.02214076e23, 1.380649e-23
RT = R * T
SILVER = '#cfd8dc'

# Reference-build numbers used throughout (see docs/the-device.md and stage B3)
AREA = 12.6e-6            # m2, working disc 4 mm across
WELL = 37e-6              # m2
D_O2 = 7.3e-10            # m2/s, oxygen in [EMIM][NTf2] (Buzzeo et al. 2003)
S_O2 = 3.9                # mol/m3 under 1 atm of oxygen (as tabulated by Tanner et al. 2014)
FILM = 1e-9 / WELL        # m, 1 uL on 37 mm2


def read(name):
    with (BUILD / name).open() as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith('#')))


def pct(value, digits=0, sign=False):
    """Format a fraction as a percentage with a space before the sign and a true minus."""
    scaled = round(value * 100, digits) + 0.0          # adding 0.0 turns a negative zero into zero
    text = f'{scaled:{"+" if sign else ""}.{digits}f} %'
    return text.replace('-', '−')


def antoine_kpa(a, b, c, kelvin):
    """NIST WebBook form: log10(p / bar) = A - B / (T + C)."""
    return 100.0 * 10 ** (a - b / (kelvin + c))


# ================================================================ Module 01
def m01_concentration_scales():
    c_ppm = 1e-6 * P_STD / RT
    assert abs(c_ppm * 1e6 - 40.87) < 0.01 and abs(1e-6 * P_STD - 0.1013) < 1e-4
    assert abs(c_ppm * 1e-3 * N_A / 1e16 - 2.46) < 0.01
    assert abs(0.21 * P_STD / RT - 8.58) < 0.01
    assert abs(c_ppm * 46.07e-3 * 1e6 - 1.88) < 0.01                       # mg/m3 of ethanol at 1 ppm
    assert abs(1 - 84.0 / 101.325 - 0.17) < 0.005                          # same fraction at 84 kPa
    assert abs(2.00 / (1 - 0.04) - 2.08) < 0.005                           # wet to dry basis
    c_cold = 0.05 * 95e3 / (R * 303.15)
    assert abs(c_cold - 1.88) < 0.01 and abs(1 - c_cold / (0.05 * P_STD / RT) - 0.078) < 0.002
    water34 = antoine_kpa(5.20389, 1733.926, -39.485, 307.15)
    dew = 1733.926 / (5.20389 - np.log10(0.9 * water34 / 100)) + 39.485 - 273.15
    assert abs(0.9 * water34 - 4.79) < 0.01 and abs(dew - 32.1) < 0.1
    water25 = antoine_kpa(5.40221, 1838.675, -31.737, 298.15)
    water31 = antoine_kpa(5.20389, 1733.926, -39.485, 304.15)
    water35 = antoine_kpa(5.20389, 1733.926, -39.485, 308.15)
    ethanol25 = antoine_kpa(5.24677, 1598.673, -46.424, 298.15)
    acetone25 = antoine_kpa(4.42448, 1312.253, -32.445, 298.15)
    assert abs(water25 - 3.17) < 0.01 and abs(ethanol25 - 7.87) < 0.02 and abs(acetone25 - 30.6) < 0.1
    room = 0.5 * water25 / 101.325
    breath_lo, breath_hi = 0.42 * water31 / 101.325, 0.91 * water35 / 101.325
    assert abs(room - 0.0156) < 2e-4 and abs(breath_lo - 0.0186) < 2e-4 and abs(breath_hi - 0.0505) < 3e-4
    items = [  # label, low, high, colour
        ('oxygen in dry air, 21 %', 0.21, 0.21, TEAL),
        (f'acetone-saturated headspace at 25 °C, {pct(acetone25 / 101.325)}', acetone25 / 101.325, acetone25 / 101.325, PURPLE),
        (f'ethanol-saturated headspace at 25 °C, {ethanol25 / 101.325 * 100:.1f} %', ethanol25 / 101.325, ethanol25 / 101.325, PURPLE),
        ('carbon dioxide in simulated breath, 4–6 %', 0.04, 0.06, ORANGE),
        (f'water vapour in simulated breath, {breath_lo * 100:.1f}–{breath_hi * 100:.1f} %', breath_lo, breath_hi, BLUE),
        (f'water vapour in room air (50 % RH, 25 °C), {room * 100:.1f} %', room, room, BLUE),
    ]
    fig, ax = figure(size=(10.5, 6.2))
    for row, (label, lo, hi, color) in enumerate(items):
        y = len(items) - row
        if hi > lo:
            ax.plot([lo, hi], [y, y], color=color, lw=9, solid_capstyle='butt')
        else:
            ax.plot(lo, y, 'o', color=color, ms=11)
        ax.text(lo / 1.6, y, label, ha='right', va='center', color=color, fontsize=11.5)
    for x, label in [(1e-9, '1 ppb'), (1e-6, '1 ppm')]:
        ax.axvline(x, color=MUTED, lw=1.3, ls=(0, (5, 3)))
    ax.text(1.35e-6, 6.55, '1 ppm = 0.101 Pa\n= 40.9 µmol/m³\n= 2.5 × 10¹⁶ molecules\nin every litre', color=MUTED,
            fontsize=10.5, ha='left', va='top')
    ax.text(1.35e-9, 6.55, '1 ppb: a thousand\ntimes fewer, still\n2.5 × 10¹³ per litre', color=MUTED, fontsize=10.5,
            ha='left', va='top')
    ax.set_xscale('log')
    ax.set(xlim=(5e-10, 1.6), ylim=(0.3, len(items) + 0.7), yticks=[],
           title='One composition, three scales (25 °C, 101.3 kPa)')
    ticks = [1e-9, 1e-8, 1e-7, 1e-6, 1e-5, 1e-4, 1e-3, 1e-2, 1e-1, 1]
    ax.set_xticks(ticks, labels=['1 ppb', '10 ppb', '100 ppb', '1 ppm', '10 ppm', '100 ppm', '0.1 %', '1 %', '10 %', '100 %'])
    ax.set_xticks([], minor=True)
    ax.set_xlabel('amount fraction x (by volume)')
    ax.grid(True, axis='x', alpha=0.35)
    for spine in ('left', 'right', 'top'):
        ax.spines[spine].set_visible(False)
    pax = ax.secondary_xaxis(-0.17, functions=(lambda x: x * P_STD, lambda p: p / P_STD))
    pax.set_xlabel('partial pressure p = xP (Pa)')
    cax = ax.secondary_xaxis(-0.36, functions=(lambda x: x * P_STD / RT, lambda c: c * RT / P_STD))
    cax.set_xlabel('amount concentration c = xP/RT (mol/m³)')
    for extra in (pax, cax):
        extra.tick_params(colors=MUTED)
        extra.tick_params(which='minor', length=0)
        extra.spines['bottom'].set_color(GRID)
    save(fig, 'm01-concentration-scales', 'Amount fraction, partial pressure and concentration on aligned scales',
         'A logarithmic axis of amount fraction from 1 part per billion to 100 percent, with two further axes '
         'locked to it: partial pressure at 101.3 kilopascals and amount concentration at 25 degrees Celsius. '
         'One part per million equals 0.101 pascals, 40.9 micromoles per cubic metre and 2.5 times ten to the '
         'sixteenth molecules per litre. The gases used in the build sit at the percent level: oxygen in dry air '
         '21 percent; acetone-saturated headspace 30 percent and ethanol-saturated headspace 7.8 percent at 25 '
         'degrees (vapour pressures from NIST WebBook Antoine parameters); carbon dioxide in simulated breath 4 '
         'to 6 percent; water vapour in simulated breath 1.9 to 5.1 percent; water vapour in room air at 50 '
         'percent relative humidity 1.6 percent.')


def m01_measurement_chain():
    fig, ax = diagram('Where each number lives', size=(10.5, 5.6), xlim=(0, 10.5), ylim=(0, 6))
    w, h, y = 1.62, 1.05, 3.05
    xs = [0.2, 2.32, 4.44, 6.56, 8.68]
    boxes = [('Source', MUTED, 'release rate,\nusually unknown'),
             ('Air at\nthe inlet', TEAL, 'x: amount fraction,\naveraged over 10 s'),
             ('Gas above\nthe film', BLUE, r'$c_g = x^\prime P/RT$'),
             ('Gold under\nthe film', ORANGE, r'$i = nFADKc_g/L$'),
             ('Reported\nvalue', PURPLE, r'$\hat{x} \pm u$')]
    for x, (text, color, quantity) in zip(xs, boxes):
        box(ax, x, y, w, h, text, color, fontsize=11.5, lw=2.6 if color == TEAL else 1.7)
        ax.text(x + w / 2, y - 0.2, quantity, ha='center', va='top', color=color, fontsize=10.5)
    changes = ['wind, dilution,\nintermittency', 'filter, dryer,\ntube walls', 'partition,\ndiffusion,\nreaction', 'calibration\nmodel']
    for x0, x1, text in zip(xs[:-1], xs[1:], changes):
        arrow(ax, (x0 + w + 0.05, y + h / 2), (x1 - 0.05, y + h / 2), color=MUTED)
        ax.text((x0 + w + x1) / 2, y + h + 0.22, text, ha='center', va='bottom', color=MUTED, fontsize=10)
    ax.text(xs[1] + w / 2, 5.55, 'the measurand is defined here', ha='center', va='center', color=TEAL, fontsize=11.5,
            fontweight='bold')
    arrow(ax, (xs[1] + w / 2, 5.38), (xs[1] + w / 2, y + h + 0.06), color=TEAL, lw=1.5)
    spans = [(xs[0] + w / 2, xs[1] + w / 2, 'plume\nModules 16, 17', MUTED),
             (xs[1] + w / 2, xs[2] + w / 2, 'sampling path\nModules 07–09', BLUE),
             (xs[2] + w / 2, xs[3] + w / 2, 'sensing element\nModules 02–06', ORANGE),
             (xs[3] + w / 2, xs[4] + w / 2, 'calibration, inference\nModules 11–15', PURPLE)]
    for x0, x1, text, color in spans:
        ax.plot([x0 + 0.12, x0 + 0.12, x1 - 0.12, x1 - 0.12], [1.62, 1.45, 1.45, 1.62], color=color, lw=1.5)
        ax.text((x0 + x1) / 2, 1.3, text, ha='center', va='top', color=color, fontsize=10.5)
    ax.text(5.25, 0.22, 'Every arrow can change the number. A calibration ties the last box back to the second.',
            ha='center', va='center', color=FG, fontsize=11)
    save(fig, 'm01-measurement-chain', 'From source to reported value: where each quantity is defined',
         'Block diagram of five stages. Source: a release rate that is usually unknown. Air at the inlet: the '
         'amount fraction averaged over ten seconds, marked as the place where the measurand is defined. Gas '
         'above the film: a concentration, after the filter, dryer and tube walls. Gold under the film: a '
         'current, after partition, diffusion and reaction. Reported value: an estimate with its uncertainty, '
         'after a calibration model. Brackets assign the links to the plume modules, the sampling-path modules, '
         'the sensing-element modules and the calibration and inference modules.')


def m01_technology_ranges():
    rows = [  # label, colour, response time (s) low-high, power (W) low-high or None
        ('Electrochemical cell,\ncommercial', BLUE, (10, 60), (1e-6, 1e-4)),
        ('Reference build:\nthin ionic-liquid film', TEAL, (1, 7), (1e-5, 1e-4)),
        ('Metal oxide', ORANGE, (1, 60), (1.5e-2, 0.8)),
        ('Photoionisation', PURPLE, (0.05, 3), (5e-2, 0.5)),
        ('Optical absorption\n(infrared)', BLUE, (5, 60), (3e-3, 0.5)),
        ('Mass-sensitive\n(quartz, surface wave)', BLUE, (1, 60), (1e-3, 5e-2)),
        ('Biological\n(insect antenna)', RED, (0.01, 0.1), None),
    ]
    film_time = (FILM ** 2 / 1e-9, FILM ** 2 / 1e-10)
    assert 0.7 < film_time[0] < 0.75 and 7.2 < film_time[1] < 7.4            # "roughly 1 to 7 s"
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.8), sharey=True, gridspec_kw={'width_ratios': [1.15, 1]})
    n = len(rows)
    for k, (label, color, (t0, t1), power) in enumerate(rows):
        y = n - k
        lw = 13 if color == TEAL else 10
        ax.plot([t0, t1], [y, y], color=color, lw=lw, solid_capstyle='butt')
        if power:
            bx.plot(power, [y, y], color=color, lw=lw, solid_capstyle='butt')
    y_mox = n - 2
    ax.annotate('', xy=(0.02, y_mox), xytext=(1, y_mox), arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.6, ls=(0, (3, 2))))
    ax.text(0.021, y_mox + 0.3, 'fast heater control\nand processing', color=ORANGE, fontsize=9.5, ha='left', va='bottom')
    bx.text(3e-5, 1, 'element draws nothing;\namplifier only', color=RED, fontsize=10, ha='center', va='center')
    ax.set_xscale('log'); bx.set_xscale('log')
    ax.set(xlim=(3e-3, 300), ylim=(0.4, n + 0.6), xlabel='response time (s)', title='Speed')
    ax.set_yticks(range(n, 0, -1), labels=[r[0] for r in rows], fontsize=10.5)
    for tick, row in zip(ax.get_yticklabels(), rows):
        tick.set_color(TEAL if row[1] == TEAL else FG)
        tick.set_fontweight('bold' if row[1] == TEAL else 'normal')
    ax.set_xticks([1e-2, 1e-1, 1, 10, 100], labels=['10 ms', '0.1 s', '1 s', '10 s', '100 s'])
    bx.set(xlim=(3e-7, 3), xlabel='power of the sensing element', title='Power')
    bx.set_xticks([1e-6, 1e-4, 1e-2, 1], labels=['1 µW', '100 µW', '10 mW', '1 W'])
    for a in (ax, bx):
        a.grid(True, axis='x', alpha=0.35)
        a.tick_params(axis='y', length=0)
    save(fig, 'm01-technology-ranges', 'Indicative response time and power of six gas-sensor families',
         'Two panels of horizontal range bars on logarithmic axes; the ranges are indicative values for packaged '
         'parts in each class, taken from vendor datasheets and the reviews cited in the module, not '
         'measurements. Response time: commercial electrochemical cells 10 to 60 seconds; the reference build, a '
         'thin ionic-liquid film, 1 to 7 seconds; metal-oxide sensors 1 to 60 seconds as packaged, with a dashed '
         'arrow to tens of milliseconds under fast heater control and signal processing; photoionisation 0.05 to '
         '3 seconds; infrared absorption 5 to 60 seconds; mass-sensitive resonators 1 to 60 seconds; an insect '
         'antenna 10 to 100 milliseconds. Power of the sensing element: electrochemical cells microwatts to 100 '
         'microwatts; metal oxide 15 to 800 milliwatts; photoionisation 50 to 500 milliwatts; infrared 3 to 500 '
         'milliwatts; resonators 1 to 50 milliwatts; the antenna itself draws nothing.')


# ================================================================ Module 02
def m02_nernst_and_references():
    slope1 = RT / F * np.log(10) * 1e3
    assert abs(slope1 - 59.16) < 0.01 and abs(RT / F * np.log(100) - 0.1183) < 1e-4
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2), gridspec_kw={'width_ratios': [1, 1.15]})
    ratio = np.logspace(-3, 3, 100)
    ax.semilogx(ratio, RT / F * np.log(ratio) * 1e3, color=TEAL, label=f'n = 1: {slope1:.1f} mV per decade')
    ax.semilogx(ratio, RT / (2 * F) * np.log(ratio) * 1e3, color=ORANGE, label=f'n = 2: {slope1 / 2:.1f} mV per decade')
    ax.plot(100, 118.3, 'o', color=FG, ms=7)
    ax.annotate('ratio 100:\n+118 mV', xy=(100, 118.3), xytext=(3.5, 150), color=FG, fontsize=10.5, va='center',
                arrowprops=dict(arrowstyle='-', color=FG, lw=1.0))
    ax.axhline(0, color=GRID, lw=1.2); ax.axvline(1, color=GRID, lw=1.2)
    ax.set(xlabel=r'activity ratio $a_\mathrm{Ox}/a_\mathrm{Red}$', ylabel=r'$E_\mathrm{eq} - E^\circ$ (mV)',
           ylim=(-200, 200), title='Nernst: a logarithmic ruler')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower right', fontsize=10.5)

    refs = [('standard hydrogen\nelectrode', 0.0, MUTED), ('silver/silver chloride\n(saturated KCl)', 0.197, BLUE),
            ('saturated\ncalomel', 0.241, PURPLE)]
    electrode = 0.500
    assert abs(electrode - 0.197 - 0.303) < 1e-9 and abs(electrode - 0.241 - 0.259) < 1e-9
    bx.axvline(electrode, color=ORANGE, lw=2.6)
    bx.text(electrode + 0.012, 3.95, 'your\nelectrode', color=ORANGE, fontsize=11, ha='left', va='center')
    for k, (label, pos, color) in enumerate(refs):
        y = 3 - k
        bx.plot([pos, pos], [y - 0.32, y + 0.32], color=color, lw=2.6)
        bx.annotate('', xy=(electrode, y), xytext=(pos, y), arrowprops=dict(arrowstyle='<|-|>', color=color, lw=1.5))
        bx.text((pos + electrode) / 2, y + 0.1, f'{electrode - pos:+.3f} V', color=color, fontsize=11.5, ha='center', va='bottom')
        bx.text(pos - 0.012, y, label, color=color, fontsize=10, ha='right', va='center')
    bx.add_patch(Rectangle((-0.12, 0.05), 0.58, 0.5, facecolor=SILVER, alpha=0.18, edgecolor=SILVER, lw=1.0, hatch='///'))
    bx.text(0.17, 0.3, 'silver wire in the film: position not fixed', color=SILVER, fontsize=10, ha='center', va='center')
    bx.set(xlim=(-0.33, 0.62), ylim=(-0.1, 4.4), yticks=[], xlabel='potential on the hydrogen scale (V)',
           title='One electrode, three numbers')
    bx.grid(True, axis='x', alpha=0.35)
    for spine in ('left', 'right', 'top'):
        bx.spines[spine].set_visible(False)
    save(fig, 'm02-nernst-and-references', 'The Nernst slope, and one potential read against three references',
         'Two panels. Left: equilibrium potential relative to the standard potential against the activity ratio '
         'of oxidised to reduced form on a logarithmic axis at 25 degrees Celsius. The line for one electron '
         'rises 59.2 millivolts per decade and the line for two electrons 29.6; a ratio of 100 gives plus 118 '
         'millivolts for one electron. Right: an electrode that sits at 0.500 volts on the hydrogen scale reads '
         '0.500 volts against the standard hydrogen electrode, 0.303 volts against silver/silver chloride in '
         'saturated potassium chloride, and 0.259 volts against the saturated calomel electrode (reference '
         'positions 0.197 and 0.241 volts at 25 degrees, textbook values). A hatched band marks a bare silver '
         'wire in the film, whose position on the scale is not fixed.')


def _film_cell(ax, x0, width, electrodes, labels):
    ax.add_patch(Rectangle((x0, 0.95), width, 0.45, facecolor='#1b2a32', edgecolor=GRID, lw=1.2))
    ax.add_patch(Rectangle((x0 + 0.15, 1.4), width - 0.3, 0.85, facecolor=TEAL, alpha=0.20, edgecolor=TEAL, lw=1.4))
    for (xa, xb, color) in electrodes:
        ax.add_patch(Rectangle((xa, 1.4), xb - xa, 0.17, facecolor=color, edgecolor='none'))
    for (x, text, color) in labels:
        ax.text(x, 0.78, text, ha='center', va='top', color=color, fontsize=10.5)


def m02_three_electrode_cell():
    fig, ax = diagram('Who controls which potential', size=(10.5, 5.8), xlim=(0, 10.5), ylim=(0, 6.2))
    # ---- left: three electrodes
    ax.text(2.55, 5.75, 'Three electrodes: one interface under control', ha='center', color=FG, fontsize=12, fontweight='bold')
    _film_cell(ax, 0.35, 4.4, [(0.8, 1.4, SILVER), (2.05, 3.05, ORANGE), (3.7, 4.3, BLUE)],
               [(1.1, 'reference\n(silver)', SILVER), (2.55, 'working\n(gold)', ORANGE), (4.0, 'counter', BLUE)])
    ax.text(1.82, 1.95, 'ionic-liquid\nfilm', ha='center', va='center', color=TEAL, fontsize=10.5)
    box(ax, 0.8, 4.25, 3.5, 0.95, 'potentiostat\nholds E, measures i', FG, fontsize=11)
    for x, color in [(1.1, SILVER), (2.55, ORANGE), (4.0, BLUE)]:
        ax.plot([x, x], [1.57, 4.23], color=color, lw=1.8)
    ax.annotate('', xy=(2.45, 3.15), xytext=(1.2, 3.15), arrowprops=dict(arrowstyle='<|-|>', color=SILVER, lw=1.4))
    ax.text(1.82, 3.27, 'E', color=SILVER, fontsize=12.5, ha='center', va='bottom', fontstyle='italic')
    ax.text(1.82, 2.98, 'no current', color=SILVER, fontsize=9.5, ha='center', va='top')
    ax.annotate('', xy=(3.9, 3.15), xytext=(2.65, 3.15), arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.4))
    ax.text(3.28, 3.27, 'i', color=BLUE, fontsize=12.5, ha='center', va='bottom', fontstyle='italic')
    ax.text(3.28, 2.98, 'all the current', color=BLUE, fontsize=9.5, ha='center', va='top')
    # ---- right: two terminals
    ax.plot([5.25, 5.25], [0.3, 5.9], color=GRID, lw=1.0, ls=(0, (4, 4)))
    ax.text(7.95, 5.75, 'Two terminals: the voltage is shared', ha='center', color=FG, fontsize=12, fontweight='bold')
    fingers = [(6.2 + 0.45 * k, 6.2 + 0.45 * k + 0.25, ORANGE if k % 2 == 0 else BLUE) for k in range(8)]
    _film_cell(ax, 5.75, 4.4, fingers, [(6.75, 'comb 1', ORANGE), (9.15, 'comb 2', BLUE)])
    ax.text(7.95, 1.95, 'ionic-liquid film', ha='center', va='center', color=TEAL, fontsize=10.5)
    box(ax, 6.2, 4.25, 3.5, 0.95, 'voltage source\nand ammeter', FG, fontsize=11)
    ax.plot([6.75, 6.75], [1.57, 4.23], color=ORANGE, lw=1.8)
    ax.plot([9.15, 9.15], [1.57, 4.23], color=BLUE, lw=1.8)
    ax.text(7.95, 3.4, r'$V = \Delta\phi_1 + iR_\mathrm{film} + \Delta\phi_2$', ha='center', va='center', color=FG, fontsize=13)
    ax.text(7.95, 2.78, 'neither interface sits\nat a known potential', ha='center', va='center', color=MUTED, fontsize=10.5)
    save(fig, 'm02-three-electrode-cell', 'A three-electrode cell compared with a two-terminal interdigitated chip',
         'Two schematic cross-sections of electrodes under an ionic-liquid film. Left: a three-electrode chip. '
         'The potentiostat holds the potential E between the gold working electrode and a silver reference, '
         'through which no current flows, and passes all the current i between the working electrode and a '
         'counter electrode. Right: a two-terminal interdigitated chip. A voltage source is connected to two '
         'interleaved combs, so the applied voltage V is the sum of the potential drop at the first interface, '
         'the ohmic drop in the film and the drop at the second interface, and neither interface sits at a '
         'known potential.')


def wave(eta, k0_over_m, alpha=0.5):
    """Steady-state reduction wave: fraction of the limiting current at potential eta = E - E0' (V).
    One electron, equal mass-transfer coefficients, Butler-Volmer kinetics with standard rate constant k0."""
    f = F / RT
    kinetic = 0.0 if np.isinf(k0_over_m) else np.exp(alpha * f * eta) / k0_over_m
    return 1.0 / (1.0 + np.exp(f * eta) + kinetic)


def m02_kinetics_to_plateau():
    f = F / RT
    bv = lambda eta: np.exp(0.5 * f * eta) - np.exp(-0.5 * f * eta)       # noqa: E731
    assert abs(bv(0.010) - 0.392) < 0.001 and abs(f * 0.010 - 0.389) < 0.001
    assert abs(bv(0.100) - 6.86) < 0.01 and abs(f * 0.100 - 3.89) < 0.01
    # further worked numbers on the Module 02 page
    assert abs(bv(0.010) * AREA * 1e6 - 4.9) < 0.05                          # uA on the 12.6 mm2 disc
    assert abs(RT / F / (1.0 * AREA) - 2039) < 5                             # charge-transfer resistance, ohm
    assert abs(10 ** (1 / 59.16) - 1.04) < 0.001                             # 4 % per millivolt
    assert abs(F * 1.0 / 1e3 - 96.5) < 0.05                                  # kJ/mol per volt
    f60 = 1 / (1 + np.exp(-0.060 * f))
    assert abs(f60 - 0.912) < 0.001 and abs(f * f60 * (1 - f60) - 3.1) < 0.05
    u10, u39 = f * 0.010 / 2, f * 0.0394 / 2
    assert abs(np.sinh(u10) / u10 - 1.006) < 0.001 and abs(np.sinh(u39) / u39 - 1.10) < 0.003
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2))
    eta = np.linspace(-0.15, 0.15, 400)
    ax.plot(eta * 1e3, bv(eta), color=TEAL, label='Butler–Volmer')
    ax.plot(eta * 1e3, f * eta, color=MUTED, lw=1.6, ls=(0, (5, 3)), label='linear, small η')
    ax.plot(eta[eta > 0.04] * 1e3, np.exp(0.5 * f * eta[eta > 0.04]), color=ORANGE, lw=1.6, ls=(0, (1, 2)), label='one exponential (Tafel)')
    ax.plot(eta[eta < -0.04] * 1e3, -np.exp(-0.5 * f * eta[eta < -0.04]), color=ORANGE, lw=1.6, ls=(0, (1, 2)))
    ax.plot([100], [bv(0.1)], 'o', color=FG, ms=7)
    ax.annotate('100 mV: 6.9 exact,\n3.9 by the linear rule', xy=(100, bv(0.1)), xytext=(-5, 13), color=FG, fontsize=10.5,
                ha='center', arrowprops=dict(arrowstyle='-', color=FG, lw=1.0))
    ax.axhline(0, color=GRID, lw=1.2); ax.axvline(0, color=GRID, lw=1.2)
    ax.set(xlabel='overpotential η (mV)', ylabel=r'current density, $j/j_0$', ylim=(-20, 20), xlim=(-150, 150),
           title='Near equilibrium: kinetics')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower right', fontsize=10)

    e = np.linspace(0.2, -0.6, 801)
    results = {}
    for ratio, color, label in [(np.inf, TEAL, 'fast electron transfer'), (0.1, BLUE, r'$k^0 = 0.1\,D/L$'),
                                (0.01, ORANGE, r'$k^0 = 0.01\,D/L$')]:
        y = wave(e, ratio)
        e_half = np.interp(0.5, y, e)                                  # y rises as e falls
        beyond = wave(e_half - 0.150, ratio)
        results[ratio] = (e_half, beyond)
        bx.plot(e * 1e3, y, color=color, label=label)
        bx.plot(e_half * 1e3, 0.5, 'o', color=color, ms=7)
        bx.plot((e_half - 0.150) * 1e3, beyond, 's', color=color, ms=7)
    assert abs(results[np.inf][0]) < 1e-3 and abs(results[np.inf][1] - 0.997) < 0.001
    assert abs(results[0.01][0] + 0.2366) < 0.002 and abs(results[0.01][1] - 0.949) < 0.003
    drift_half = f * 0.25 * 0.010
    drift_plateau = f * results[np.inf][1] * (1 - results[np.inf][1]) * 0.010
    assert abs(drift_half - 0.097) < 0.001 and abs(drift_plateau - 0.0011) < 0.0002
    bx.text(-150, 1.045, '99.7 %', color=TEAL, fontsize=10.5, ha='center', va='bottom')
    bx.text((results[0.01][0] - 0.150) * 1e3, 0.90, '95 %', color=ORANGE, fontsize=10.5, ha='center', va='top')
    bx.text(188, 0.95, 'circles: half-wave\nsquares: 150 mV\nbeyond it', color=MUTED, fontsize=9.5, ha='left', va='top')
    bx.axhline(1.0, color=GRID, lw=1.2)
    bx.set(xlabel=r"$E - E^{\circ\prime}$ (mV); more reducing to the right", ylabel=r'current, $i/i_\mathrm{ss}$',
           xlim=(200, -600), ylim=(-0.04, 1.14), title='Far from it: a plateau set by transport')
    bx.grid(True, alpha=0.35); bx.legend(loc='lower right', fontsize=10)
    save(fig, 'm02-kinetics-to-plateau', 'Butler–Volmer kinetics near equilibrium and the transport-limited plateau',
         'Two panels. Left: current density divided by the exchange current density against overpotential from '
         'minus 150 to plus 150 millivolts for a one-electron reaction with transfer coefficients of one half. '
         'The Butler–Volmer curve follows the linear rule only near zero; at 100 millivolts it gives 6.9 where '
         'the linear rule gives 3.9, and a single exponential describes it beyond about 50 millivolts. Right: '
         'steady-state reduction waves, current as a fraction of the transport-limited current against '
         'potential, for fast electron transfer and for standard rate constants of 0.1 and 0.01 times the '
         'mass-transfer coefficient D over L. Slower kinetics move the half-wave potential 119 and 237 '
         'millivolts more negative but leave the plateau height unchanged. At 150 millivolts beyond the '
         'half-wave the fast wave has reached 99.7 percent of the plateau and the slow waves 95 percent.')
    return results


# ================================================================ Module 03
def m03_transport_path():
    k_o2 = S_O2 / P_STD * RT
    t_film = FILM ** 2 / D_O2
    t_gas = (1e-3) ** 2 / 2.0e-5
    t_cell = 5e-6 / (100e-6 / 60)
    assert abs(k_o2 - 0.095) < 0.001 and abs(t_film - 1.0) < 0.01 and abs(t_gas - 0.05) < 1e-9 and abs(t_cell - 3.0) < 1e-9
    # further worked numbers on the Module 03 page
    c_gas = 0.21 * P_STD / RT
    i_ss = F * AREA * D_O2 * k_o2 * c_gas / FILM
    assert abs(S_O2 / P_STD - 3.85e-5) < 1e-7 and abs(k_o2 * c_gas - 0.82) < 0.005
    assert abs(i_ss * 1e6 - 26.9) < 0.1 and abs(i_ss * 1e6 / 21 - 1.3) < 0.03
    assert abs(np.log(10) * t_cell - 6.9) < 0.01 and 2.0e-5 / D_O2 > 1e4 and 36 < 1e-3 / FILM < 40
    assert abs(FILM / (D_O2 * k_o2) - 3.9e5) < 0.05e5 and abs(FILM / (D_O2 * k_o2) / (1e-3 / 2.0e-5) - 8000) < 300
    assert abs(i_ss / F - 2.8e-10) < 0.05e-10 and abs(100e-6 / 60 * c_gas - 1.4e-5) < 0.05e-5
    assert abs(t_film / np.pi - 0.32) < 0.01 and abs((135e-6) ** 2 / (np.pi * D_O2) - 8.0) < 0.1
    assert abs(1.03 * FILM ** 2 / 3e-10 - 2.5) < 0.02 and abs(1 / 3.7 * RT - 670) < 2
    fig, ax = diagram('Oxygen on its way to the electrode (not to scale)', size=(10.5, 5.8), xlim=(0, 10.5), ylim=(0, 6))
    x0, w = 0.3, 5.9
    layers = [(4.0, 1.35, None, 'gas stream', 'carried by the flow: channel flushed in V/Q = 0.1 s', FG),
              (2.75, 1.25, BLUE, 'still gas layer, δ ≈ 1 mm', 'diffusion in gas: δ²/D$_g$ = 0.05 s', BLUE),
              (1.25, 1.5, TEAL, 'film, L = 27 µm', 'diffusion in the liquid: L²/D = 1.0 s', TEAL)]
    for y, h, fill, name, how, color in layers:
        ax.add_patch(Rectangle((x0, y), w, h, facecolor=fill or FG, alpha=0.16 if fill else 0.05, edgecolor='none'))
        ax.text(x0 + 0.15, y + h / 2 + 0.2, name, color=color, fontsize=11.5, ha='left', va='center', fontweight='bold')
        ax.text(x0 + 0.15, y + h / 2 - 0.2, how, color=color, fontsize=10.5, ha='left', va='center')
    arrow(ax, (x0 + 3.9, 5.05), (x0 + 5.7, 5.05), color=FG, lw=1.6)
    ax.plot([x0, x0 + w], [2.75, 2.75], color=TEAL, lw=1.6)
    ax.plot([x0, x0 + w], [4.0, 4.0], color=GRID, lw=1.0, ls=(0, (4, 4)))
    ax.add_patch(Rectangle((x0, 0.85), w, 0.4, facecolor=ORANGE, edgecolor='none'))
    ax.text(x0 + w / 2, 1.05, 'gold electrode: every arriving molecule reacts', color=BG, fontsize=10.5, ha='center', va='center',
            fontweight='bold')
    # concentration profile, to scale horizontally
    px, pw = 7.0, 3.0
    ax.plot([px, px], [1.25, 5.35], color=GRID, lw=1.2)
    ax.plot([px, px + pw + 0.15], [1.25, 1.25], color=GRID, lw=1.2)
    cg = px + pw
    ax.plot([cg, cg], [5.35, 2.75], color=FG, lw=2.6)
    ax.plot([cg, px + k_o2 * pw], [2.75, 2.75], color=FG, lw=1.2, ls=(0, (2, 2)))
    ax.plot([px + k_o2 * pw, px], [2.75, 1.25], color=TEAL, lw=2.6)
    ax.text(cg - 0.1, 4.7, r'$c_g$', color=FG, fontsize=13, ha='right', va='center')
    ax.text(px + k_o2 * pw + 0.18, 2.48, r'$Kc_g$, with $K = 0.095$', color=TEAL, fontsize=11, ha='left', va='center')
    ax.text(px + 0.1, 1.42, '0', color=TEAL, fontsize=11, ha='left', va='bottom')
    ax.text(px + pw / 2 + 0.3, 3.4, 'partition at\nthe surface', color=MUTED, fontsize=10, ha='center', va='center')
    ax.text(px + pw / 2, 0.98, 'oxygen concentration', color=MUTED, fontsize=10.5, ha='center', va='center')
    ax.text(5.25, 0.35, r'Steady flux through the film: $J = DKc_g/L$.  Current: $i_\mathrm{ss} = nFAJ$.', color=FG, fontsize=11.5,
            ha='center', va='center')
    save(fig, 'm03-transport-path', 'Transport of oxygen from the gas stream to the electrode',
         'Schematic, not to scale. Left: four stacked layers. A gas stream carried by the flow, which flushes '
         'the 0.16 millilitre channel at 100 millilitres per minute in 0.1 seconds; a still gas layer about 1 '
         'millimetre thick, crossed by diffusion in 0.05 seconds; an ionic-liquid film 27 micrometres thick, '
         'crossed by diffusion in 1.0 second; and a gold electrode where every arriving molecule reacts. Right: '
         'the oxygen concentration through the same layers. It is constant at the gas value down to the film '
         'surface, drops there to K times the gas value with K equal to 0.095, then falls in a straight line to '
         'zero at the electrode. The steady flux is D K c over L and the current is n F A times the flux.')


def consuming_profile(z, tau, terms=200):
    """c/(K c_g) at depth z (fraction of L from the gas side), electrode at z = 1 held at zero."""
    n = np.arange(1, terms + 1)[:, None]
    x = 1 - z[None, :]
    series = (2 * (-1.0) ** n / (n * np.pi)) * np.sin(n * np.pi * x) * np.exp(-n ** 2 * np.pi ** 2 * tau)
    return x[0] + series.sum(axis=0)


def consuming_current(tau, terms=200):
    n = np.arange(1, terms + 1)[:, None]
    return 1 + 2 * ((-1.0) ** n * np.exp(-n ** 2 * np.pi ** 2 * np.asarray(tau)[None, :])).sum(axis=0)


def inert_base(tau, terms=200):
    n = np.arange(terms)[:, None]
    s = ((-1.0) ** n / (2 * n + 1)) * np.exp(-((2 * n + 1) ** 2) * np.pi ** 2 * np.asarray(tau)[None, :] / 4)
    return 1 - 4 / np.pi * s.sum(axis=0)


def m03_film_response():
    tau = np.linspace(1e-4, 2.0, 20000)
    current, base = consuming_current(tau), inert_base(tau)
    t90_current = tau[np.argmax(current >= 0.9)]
    t90_base = tau[np.argmax(base >= 0.9)]
    assert abs(t90_current - np.log(20) / np.pi ** 2) < 1e-3 and abs(t90_current - 0.30) < 0.005
    assert abs(t90_base - 1.03) < 0.005
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2))
    z = np.linspace(0, 1, 300)
    for t, color in [(0.01, MUTED), (0.03, PURPLE), (0.1, BLUE), (0.3, ORANGE)]:
        ax.plot(z, np.clip(consuming_profile(z, t), 0, 1), color=color, label=f't = {t:g} L²/D')
    ax.plot(z, 1 - z, color=TEAL, lw=3, label='steady state')
    ax.set(xlabel='depth below the film surface, as a fraction of L', ylabel=r'concentration, $c/(Kc_g)$', xlim=(0, 1),
           ylim=(0, 1.05), title='Inside the film after a step')
    ax.text(0.985, 0.5, 'electrode', color=ORANGE, fontsize=10.5, rotation=90, ha='right', va='center')
    ax.text(0.015, 0.2, 'gas side', color=MUTED, fontsize=10.5, rotation=90, ha='left', va='center')
    ax.grid(True, alpha=0.35); ax.legend(loc='upper right', fontsize=10, bbox_to_anchor=(0.95, 1.0))

    bx.plot(tau, current, color=TEAL, label='current into a consuming electrode')
    bx.plot(tau, base, color=ORANGE, label='concentration at an inert base')
    bx.axhline(0.9, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    for t90, color in [(t90_current, TEAL), (t90_base, ORANGE)]:
        bx.plot([t90, t90], [0, 0.9], color=color, lw=1.4, ls=(0, (2, 2)))
        bx.text(t90 + 0.03, 0.06, f'{t90:.2f}', color=color, fontsize=11.5, ha='left', va='bottom')
    bx.text(1.97, 0.86, '90 %', color=MUTED, fontsize=10.5, ha='right', va='top')
    bx.set(xlabel='time, in units of L²/D', ylabel='fraction of the final value', xlim=(0, 2), ylim=(0, 1.05),
           title='Two readouts, two clocks')
    bx.grid(True, alpha=0.35); bx.legend(loc='lower right', fontsize=10, bbox_to_anchor=(1.0, 0.2))
    save(fig, 'm03-film-response', 'Concentration profiles in the film and the response of two readouts',
         'Two panels computed from the diffusion equation. Left: concentration in the film, relative to its '
         'surface value, against depth, at times of 0.01, 0.03, 0.1 and 0.3 in units of L squared over D after '
         'the gas concentration steps up, for an electrode that consumes every arriving molecule. The profiles '
         'advance from the gas side and settle onto a straight line from one at the surface to zero at the '
         'electrode. Right: the current into the consuming electrode reaches 90 percent of its final value at '
         '0.30 L squared over D; the concentration at an inert base, which is what an impedance readout follows, '
         'reaches 90 percent at 1.03 L squared over D.')
    return t90_current, t90_base


def m03_partition():
    henry = [  # species, H_s^cp in water at 298.15 K, mol/(m3 Pa), Sander (2023)
        ('oxygen', 1.3e-5), ('carbon dioxide', 3.4e-4), ('acetone', 0.27), ('isopropanol', 1.2), ('ethanol', 1.9)]
    k_water = {name: h * RT for name, h in henry}
    k_il = S_O2 / P_STD * RT
    assert abs(k_water['oxygen'] - 0.032) < 0.001 and abs(k_water['carbon dioxide'] - 0.84) < 0.01
    assert abs(k_water['acetone'] - 670) < 5 and abs(k_water['isopropanol'] - 2975) < 5 and abs(k_water['ethanol'] - 4710) < 5
    assert abs(k_il - 0.0954) < 0.0005
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2), gridspec_kw={'width_ratios': [1.1, 1]})
    names = ['oxygen in [EMIM][NTf$_2$]'] + [f'{n} in water' for n, _ in henry]
    values = [k_il] + [k_water[n] for n, _ in henry]
    colors = [TEAL] + [BLUE] * len(henry)
    ys = np.arange(len(values))[::-1]
    ax.barh(ys, values, color=colors, height=0.62, left=1e-3)
    for y, v, c in zip(ys, values, colors):
        text = f'{v:.3f}' if v < 0.1 else (f'{v:.2f}' if v < 10 else f'{round(v, -1 if v < 1000 else -2):,.0f}')
        ax.text(v * 1.4, y, text, color=c, fontsize=11, va='center', ha='left')
    ax.set_xscale('log')
    ax.set(xlim=(1e-3, 2e5), xlabel=r'partition coefficient $K = c_\mathrm{liquid}/c_\mathrm{gas}$ at 25 °C',
           title='How much the liquid takes')
    ax.set_yticks(ys, labels=names, fontsize=10.5)
    ax.set_axisbelow(True)
    ax.grid(True, axis='x', alpha=0.35); ax.tick_params(axis='y', length=0)

    L, D, delta, d_gas = FILM, 3e-10, 1e-3, 1e-5
    k = np.logspace(-2, 5, 200)
    t_film = L ** 2 / D
    t_supply = k * L * delta / d_gas
    k_cross = d_gas * L / (D * delta)
    assert abs(t_film - 2.43) < 0.01 and abs(k_cross - 900) < 2 and abs(4710 * L * delta / d_gas - 12.7) < 0.1
    bx.loglog(k, np.full_like(k, t_film), color=TEAL, label='diffusion in the film, L²/D')
    bx.loglog(k, t_supply, color=ORANGE, label='supply through the gas, KLδ/D$_g$')
    bx.loglog(k, t_film + t_supply, color=FG, lw=1.6, ls=(0, (5, 3)), label='sum')
    bx.axvline(k_cross, color=GRID, lw=1.2)
    bx.text(k_cross * 0.7, 0.03, 'film-\nlimited', color=TEAL, fontsize=10.5, ha='right', va='center')
    bx.text(k_cross * 1.4, 0.03, 'supply-\nlimited', color=ORANGE, fontsize=10.5, ha='left', va='center')
    bx.set(xlabel='partition coefficient K', ylabel='time to fill the film (s)', xlim=(1e-2, 1e5), ylim=(1e-2, 1e3),
           title='Strong partitioning fills slowly')
    bx.grid(True, which='major', alpha=0.35); bx.legend(loc='upper left', fontsize=9.5)
    save(fig, 'm03-partition', 'Partition coefficients, and how strong partitioning slows the filling of a film',
         'Two panels. Left: dimensionless partition coefficients, liquid concentration over gas concentration, '
         'at 25 degrees Celsius on a logarithmic axis. Oxygen in the ionic liquid [EMIM][NTf2]: 0.095, from a '
         'solubility of 3.9 moles per cubic metre under one atmosphere of oxygen (Buzzeo and co-workers 2003, as '
         'tabulated by Tanner and co-workers 2014). In water, from the Henry constants compiled by Sander '
         '(2023): oxygen 0.032, carbon dioxide 0.84, acetone about 670, isopropanol about 3000, ethanol about '
         '4700. Right: time to fill a 27 micrometre film against partition coefficient, for an assumed liquid '
         'diffusion coefficient of 3e-10 square metres per second, a 1 millimetre still gas layer and a gas '
         'diffusion coefficient of 1e-5 square metres per second. Diffusion in the film takes 2.4 seconds '
         'whatever K is; supply through the gas takes K L delta over D-gas and exceeds it once K is above about '
         '900.')


# ================================================================ Stage B0
def _b0_inputs():
    rows = read('b0-inputs.csv')
    return {r['parameter']: r for r in rows}


def _oxygen_current(p):
    thickness = p['film_volume'] * 1e-9 / (p['well_area'] * 1e-6)
    c_film = p['oxygen_solubility_at_1_atm'] * p['oxygen_fraction'] * p['pressure'] * 1e3 / P_STD
    return p['electrons_per_molecule'] * F * p['electrode_area'] * 1e-6 * p['diffusion_coefficient'] * c_film / thickness


def b0_sensitivity():
    inputs = _b0_inputs()
    nominal = {k: float(v['nominal']) for k, v in inputs.items()}
    i_nom = _oxygen_current(nominal) * 1e6
    assert abs(i_nom - 26.9) < 0.1, i_nom
    names = {'oxygen_solubility_at_1_atm': 'oxygen solubility S', 'diffusion_coefficient': 'diffusion coefficient D',
             'film_volume': 'film volume V', 'electrode_area': 'electrode area A', 'well_area': 'well area',
             'pressure': 'room pressure P'}
    spans = []
    for key, label in names.items():
        lo = _oxygen_current({**nominal, key: float(inputs[key]['low'])}) * 1e6
        hi = _oxygen_current({**nominal, key: float(inputs[key]['high'])}) * 1e6
        spans.append((abs(np.log(hi / lo)), label, min(lo, hi), max(lo, hi)))
    spans.sort(reverse=True)
    share = np.array([s[0] ** 2 for s in spans]); share = share / share.sum()
    assert spans[0][1].startswith('oxygen solubility') and 0.68 < share[0] < 0.76 and 0.22 < share[1] < 0.28, share

    mc = np.array([float(r['current_ua']) for r in read('b0-monte-carlo.csv')])
    lo5, med, hi95 = np.percentile(mc, [5, 50, 95])
    inside = np.mean((mc > i_nom / 2) & (mc < i_nom * 2))
    print(f'B0 figure: nominal {i_nom:.1f} uA, 5-95 % {lo5:.1f}-{hi95:.1f}, inside factor two {inside:.1%}, shares {share.round(3)}')
    assert 13 < lo5 < 14.5 and 50 < hi95 < 56 and 0.89 < inside < 0.93

    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0), gridspec_kw={'width_ratios': [1.1, 1]})
    ys = np.arange(len(spans))[::-1]
    for y, (_, label, lo, hi), frac in zip(ys, spans, share):
        color = ORANGE if frac > 0.5 else (BLUE if frac > 0.1 else MUTED)
        ax.plot([lo, hi], [y, y], color=color, lw=12, solid_capstyle='butt')
        ax.text(hi * 1.06, y, pct(frac) if frac >= 0.005 else '<1 %', color=color, fontsize=10.5, va='center', ha='left')
    ax.axvline(i_nom, color=FG, lw=1.4)
    ax.text(i_nom * 1.04, len(spans) - 0.42, f'nominal {i_nom:.0f} µA', color=FG, fontsize=10.5, ha='left', va='bottom')
    ax.set_xscale('log')
    ax.set(xlim=(10, 80), ylim=(-0.85, len(spans) - 0.05), xlabel='predicted plateau current (µA)',
           title='One input at a time')
    ax.set_xticks([10, 20, 30, 50, 80], labels=['10', '20', '30', '50', '80']); ax.set_xticks([], minor=True)
    ax.set_yticks(ys, labels=[s[1] for s in spans], fontsize=10.5)
    ax.text(78, -0.58, 'labels: share of variance', color=MUTED, fontsize=9.5, ha='right', va='center')
    ax.grid(True, axis='x', alpha=0.35); ax.tick_params(axis='y', length=0)

    bins = np.logspace(np.log10(6), np.log10(120), 46)
    bx.axvspan(i_nom / 2, i_nom * 2, color=TEAL, alpha=0.13)
    bx.hist(mc, bins=bins, color=TEAL, alpha=0.85)
    for x in (lo5, hi95):
        bx.axvline(x, color=FG, lw=1.3, ls=(0, (5, 3)))
    top = bx.get_ylim()[1]
    bx.text(i_nom, top * 0.985, f'within a factor\nof two: {pct(inside)}', color=TEAL, fontsize=10.5, ha='center', va='bottom')
    bx.text(lo5 * 0.95, top * 0.8, f'5 %:\n{lo5:.0f} µA', color=FG, fontsize=10, ha='right', va='center')
    bx.text(hi95 * 1.05, top * 0.8, f'95 %:\n{hi95:.0f} µA', color=FG, fontsize=10, ha='left', va='center')
    bx.set_xscale('log')
    bx.set(xlim=(6, 120), ylim=(0, top * 1.13), xlabel='predicted plateau current (µA)', ylabel='draws out of 2,000',
           title='All inputs at once')
    bx.set_xticks([10, 20, 50, 100], labels=['10', '20', '50', '100']); bx.set_xticks([], minor=True)
    bx.grid(True, axis='x', alpha=0.35)
    save(fig, 'b0-sensitivity', 'Stage B0: sensitivity of the predicted oxygen current to each input, and its overall spread',
         'Two panels of synthetic results from the stage B0 model. Left: the predicted plateau current, nominally '
         f'{i_nom:.0f} microamperes, as each uncertain input is moved across its assumed 95 percent range with the '
         'others held at nominal. Oxygen solubility moves the prediction from about 13 to 54 microamperes and '
         f'carries {share[0] * 100:.0f} percent of the variance; the diffusion coefficient moves it from 18 to 40 and '
         f'carries {share[1] * 100:.0f} percent; film volume, electrode area, well area and pressure together carry about '
         '3 percent. '
         f'Right: histogram of 2,000 Monte Carlo draws. The 5th and 95th percentiles are {lo5:.0f} and {hi95:.0f} '
         f'microamperes, and {inside * 100:.0f} percent of draws fall within a factor of two of the nominal value.')
    return i_nom, lo5, hi95, inside, share


def b0_design_chart():
    inputs = _b0_inputs()
    nominal = {k: float(v['nominal']) for k, v in inputs.items()}
    mc = np.array([float(r['current_ua']) for r in read('b0-monte-carlo.csv')])
    i_nom = _oxygen_current(nominal) * 1e6
    down, up = np.percentile(mc, 5) / i_nom, np.percentile(mc, 95) / i_nom
    vol = np.linspace(0.5, 5.2, 200)
    current = i_nom / vol
    thick = vol * 1e-9 / WELL
    t_diff = thick ** 2 / D_O2
    d_lo, d_hi = float(inputs['diffusion_coefficient']['low']), float(inputs['diffusion_coefficient']['high'])
    marks = np.array([1, 2, 3, 5])
    assert abs(i_nom / 5 - 5.4) < 0.05 and abs((5e-9 / WELL) ** 2 / D_O2 - 25.0) < 0.1 and abs((1e-9 / WELL) ** 2 / D_O2 - 1.0) < 0.01
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0))
    ax.fill_between(vol, current * down, current * up, color=TEAL, alpha=0.2, label='5–95 % of the Monte Carlo draws')
    ax.plot(vol, current, color=TEAL, label='nominal prediction')
    ax.plot(marks, i_nom / marks, 'o', color=FG, ms=7)
    for v in marks:
        label = f'{i_nom / v:.1f} µA' if v > 1 else f'{i_nom:.0f} µA'
        if v == 3:
            ax.text(v - 0.1, i_nom / v / 1.08, label, color=FG, fontsize=10.5, ha='right', va='top')
        else:
            ax.text(v + 0.1, i_nom / v * 1.07, label, color=FG, fontsize=10.5, ha='left', va='bottom')
    for full_scale in (10, 100):
        ax.axhline(full_scale, color=ORANGE, lw=1.3, ls=(0, (5, 3)))
        ax.text(5.15, full_scale * 1.06, f'{full_scale} µA range, full scale', color=ORANGE, fontsize=10, ha='right', va='bottom')
    ax.set_yscale('log')
    ax.set(xlabel='film volume on the 37 mm² well (µL)', ylabel='oxygen plateau current in dry air (µA)', xlim=(0.5, 5.2),
           ylim=(1.5, 220), title='Thinner film, more current')
    ax.set_yticks([2, 5, 10, 20, 50, 100, 200], labels=['2', '5', '10', '20', '50', '100', '200']); ax.set_yticks([], minor=True)
    ax.grid(True, alpha=0.35); ax.legend(loc='lower left', fontsize=10)

    bx.fill_between(vol, thick ** 2 / d_hi, thick ** 2 / d_lo, color=PURPLE, alpha=0.2, label='D within a factor of 1.5')
    bx.plot(vol, t_diff, color=PURPLE, label='L²/D for oxygen')
    bx.plot(marks, (marks * 1e-9 / WELL) ** 2 / D_O2, 'o', color=FG, ms=7)
    for v in marks:
        t = (v * 1e-9 / WELL) ** 2 / D_O2
        label = f'{v / 37.0 * 1e3:.0f} µm: ' + (f'{t:.0f} s' if t >= 10 else f'{t:.1f} s')
        if v == 5:
            bx.text(v - 0.12, t * 1.2, label, color=FG, fontsize=10.5, ha='right', va='bottom')
        else:
            bx.text(v + 0.12, t / 1.12, label, color=FG, fontsize=10.5, ha='left', va='top')
    bx.set_yscale('log')
    bx.set(xlabel='film volume on the 37 mm² well (µL)', ylabel='diffusion time (s)', xlim=(0.5, 5.2), ylim=(0.1, 100),
           title='Thinner film, faster')
    bx.set_yticks([0.1, 1, 10, 100], labels=['0.1', '1', '10', '100'])
    bx.grid(True, which='major', alpha=0.35); bx.legend(loc='lower right', fontsize=10)
    save(fig, 'b0-design-chart', 'Stage B0: predicted oxygen current and diffusion time against film volume',
         'Two panels from the stage B0 model. Left: predicted oxygen plateau current in dry air on a logarithmic '
         f'axis against film volume from 0.5 to 5 microlitres on a 37 square millimetre well: {i_nom:.0f} '
         f'microamperes at 1 microlitre, {i_nom / 2:.1f} at 2, {i_nom / 3:.1f} at 3 and {i_nom / 5:.1f} at 5, with a band '
         'for the 5th to 95th percentile of the Monte Carlo draws, about a factor of two either way. Dashed lines '
         'mark the full scale of 10 and 100 microampere current ranges; the 1 microlitre film needs the 100 '
         'microampere range. Right: the diffusion time L squared over D for oxygen, 1.0 second at 1 microlitre '
         '(27 micrometres) rising to 25 seconds at 5 microlitres (135 micrometres), with a band for a diffusion '
         'coefficient uncertain by a factor of 1.5.')


# ================================================================ Stage B1
R_SERIES, R_PARALLEL, CAP, STEP = 10.0e3, 100.0e3, 1.0e-6, 0.050


def fit_step(t, i, t_min=0.5e-3):
    """Fit i = i_inf + a exp(-t/tau) for t >= t_min by scanning tau; return R_s, R_p, C."""
    sel = t >= t_min
    tt, ii = t[sel], i[sel]
    best = None
    for tau in np.geomspace(1e-3, 60e-3, 1200):
        basis = np.column_stack([np.ones_like(tt), np.exp(-tt / tau)])
        sol, *_ = np.linalg.lstsq(basis, ii, rcond=None)
        err = np.sum((basis @ sol - ii) ** 2)
        if best is None or err < best[0]:
            best = (err, tau, sol[0], sol[1])
    _, tau, i_inf, a = best
    r_s = STEP / (i_inf + a)
    r_p = STEP / i_inf - r_s
    return r_s, r_p, tau * (r_s + r_p) / (r_s * r_p), (tau, i_inf, a)


def fit_dummy_impedance(f, z):
    """Fit Z = R_s + R_p / (1 + j w R_p C) by scanning R_p C and solving for R_s and R_p."""
    w = 2 * np.pi * f
    best = None
    for tp in np.geomspace(0.01, 1.0, 2000):
        basis = np.column_stack([np.ones_like(w, dtype=complex), 1 / (1 + 1j * w * tp)]) / np.abs(z)[:, None]
        target = z / np.abs(z)
        a2 = np.vstack([basis.real, basis.imag]); b2 = np.concatenate([target.real, target.imag])
        sol, *_ = np.linalg.lstsq(a2, b2, rcond=None)
        err = np.sum((a2 @ sol - b2) ** 2)
        if best is None or err < best[0]:
            best = (err, sol[0], sol[1], tp / sol[1])
    return best[1], best[2], best[3], best[0]


def _resistor(ax, x0, x1, y, color=FG):
    xs = np.linspace(x0, x1, 14)
    ys = y + 0.16 * np.array([0, 0, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 0, 0])
    ax.plot(xs, ys, color=color, lw=1.8, solid_joinstyle='miter')


def b1_dummy_cell_step():
    rows = read('b1-step.csv')
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0), gridspec_kw={'width_ratios': [1, 1.25]})
    # ---- circuit
    ax.set(xlim=(-0.7, 10.5), ylim=(0, 7.4)); ax.axis('off')
    ax.set_title('The dummy cell', pad=10)
    y_top, y_bot, y_mid = 5.2, 3.2, 4.2
    ax.plot([0.6, 1.4], [y_mid, y_mid], color=FG, lw=1.8)
    _resistor(ax, 1.4, 3.6, y_mid)
    ax.plot([3.6, 4.4], [y_mid, y_mid], color=FG, lw=1.8)
    ax.plot([4.4, 4.4], [y_bot, y_top], color=FG, lw=1.8)
    ax.plot([4.4, 5.2], [y_top, y_top], color=FG, lw=1.8); _resistor(ax, 5.2, 7.4, y_top); ax.plot([7.4, 8.2], [y_top, y_top], color=FG, lw=1.8)
    ax.plot([4.4, 6.15], [y_bot, y_bot], color=FG, lw=1.8); ax.plot([6.45, 8.2], [y_bot, y_bot], color=FG, lw=1.8)
    ax.plot([6.15, 6.15], [y_bot - 0.42, y_bot + 0.42], color=FG, lw=2.4); ax.plot([6.45, 6.45], [y_bot - 0.42, y_bot + 0.42], color=FG, lw=2.4)
    ax.plot([8.2, 8.2], [y_bot, y_top], color=FG, lw=1.8)
    ax.plot([8.2, 9.4], [y_mid, y_mid], color=FG, lw=1.8)
    for x in (0.6, 9.4):
        ax.add_patch(Circle((x, y_mid), 0.13, facecolor=BG, edgecolor=FG, lw=1.8))
    ax.text(0.6, y_mid - 0.45, 'working', color=ORANGE, fontsize=10.5, ha='center', va='top')
    ax.text(9.4, y_mid - 0.45, 'counter and\nreference', color=BLUE, fontsize=10.5, ha='center', va='top')
    ax.text(2.5, y_mid + 0.45, r'$R_s$ = 10.0 kΩ', color=TEAL, fontsize=11.5, ha='center', va='bottom')
    ax.text(6.3, y_top + 0.45, r'$R_p$ = 100 kΩ', color=TEAL, fontsize=11.5, ha='center', va='bottom')
    ax.text(6.3, y_bot - 0.6, r'$C$ = 1.00 µF', color=TEAL, fontsize=11.5, ha='center', va='top')
    ax.text(5.0, 1.35, 'stands for: film resistance ($R_s$),\na slow leak of charge across the\ninterface ($R_p$), and the charge\nstored there ($C$)',
            color=MUTED, fontsize=10.5, ha='center', va='center')

    # ---- step response
    out = {}
    for case, color, name in [('good', TEAL, 'good'), ('range_too_sensitive', ORANGE, 'range too sensitive'),
                              ('loose_lead', RED, 'loose lead')]:
        sel = [r for r in rows if r['case'] == case]
        t = np.array([float(r['time_ms']) for r in sel]) * 1e-3
        i = np.array([float(r['current_ua']) for r in sel]) * 1e-6
        r_s, r_p, c, (tau, i_inf, a) = fit_step(t, i)
        errs = np.array([r_s / R_SERIES - 1, r_p / R_PARALLEL - 1, c / CAP - 1])
        out[case] = (r_s, r_p, c, errs)
        bx.plot(t * 1e3, i * 1e6, color=color, lw=1.6,
                label=f'{name}: $R_s$ {pct(errs[0], 1, True)}, $R_p$ {pct(errs[1], 1, True)}, $C$ {pct(errs[2], 1, True)}')
        if case == 'good':
            tt = np.linspace(0, 0.06, 300)
            bx.plot(tt * 1e3, (i_inf + a * np.exp(-tt / tau)) * 1e6, color=FG, lw=1.0, ls=(0, (4, 3)))
    print('B1 step fits:', {k: [f'{e:+.3f}' for e in v[3]] for k, v in out.items()})
    assert np.all(np.abs(out['good'][3]) < 0.02), out['good']
    assert np.any(np.abs(out['range_too_sensitive'][3]) > 0.02) and np.any(np.abs(out['loose_lead'][3]) > 0.02)
    naive = STEP / max(float(r['current_ua']) for r in rows if r['case'] == 'range_too_sensitive') / 1e-6
    assert 45e3 < naive < 50e3, naive
    bx.annotate('flat top:\noverload', xy=(8, 1.05), xytext=(20, 2.3), color=ORANGE, fontsize=10.5, ha='center',
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.0))
    bx.set(xlabel='time after the 50 mV step (ms)', ylabel='current (µA)', xlim=(-3, 60), ylim=(-0.2, 5.6),
           title='Step response: fit, then compare')
    bx.grid(True, alpha=0.35); bx.legend(loc='upper right', fontsize=9.5, title='error of the fitted values', title_fontsize=9.5)
    g = out['good']
    save(fig, 'b1-dummy-cell-step', 'Stage B1: the dummy cell and its step response on synthetic data',
         'Two panels. Left: circuit of the dummy cell. From the working lead, a 10.0 kilohm resistor in series '
         'with a 100 kilohm resistor and a 1.00 microfarad capacitor in parallel, returning to the counter and '
         'reference leads joined together. The series resistor stands for the film, the parallel resistor for a '
         'slow leak of charge across the interface, and the capacitor for the charge stored there. Right: '
         'synthetic current after a 50 millivolt step. The good record falls from 5 microamperes toward 0.45 '
         f'with a 9 millisecond time constant; a fit returns {g[0] / 1e3:.2f} kilohms, {g[1] / 1e3:.1f} kilohms and '
         f'{g[2] * 1e6:.3f} microfarads, each within 2 percent. A record on too sensitive a range is flat-topped at '
         '1.05 microamperes and its fit fails. A record with a loose lead shows dropouts and a series '
         'resistance about 15 percent high.')
    return out


def _spectrum(x, fs, seg=250):
    """Averaged amplitude spectral density (unit per root hertz), Hann window, half-overlapping segments."""
    win = np.hanning(seg)
    scale = np.sqrt(2.0 / (fs * np.sum(win ** 2)))
    spectra = [np.abs(np.fft.rfft((x[s:s + seg] - x[s:s + seg].mean()) * win)) ** 2 for s in range(0, x.size - seg + 1, seg // 2)]
    return np.fft.rfftfreq(seg, 1 / fs), scale * np.sqrt(np.mean(spectra, axis=0))


def b1_impedance_and_noise():
    rows = read('b1-impedance.csv')
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0))
    fits = {}
    for case, color, name in [('good', TEAL, 'good'), ('loose_lead', RED, 'loose lead')]:
        sel = [r for r in rows if r['case'] == case]
        f = np.array([float(r['frequency_hz']) for r in sel])
        z = np.array([float(r['z_real_ohm']) + 1j * float(r['z_imag_ohm']) for r in sel])
        r_s, r_p, c, _ = fit_dummy_impedance(f, z)
        errs = np.array([r_s / R_SERIES - 1, r_p / R_PARALLEL - 1, c / CAP - 1])
        fits[case] = (r_s, r_p, c, errs)
        ax.loglog(f, np.abs(z) / 1e3, 'o', color=color, ms=4.5,
                  label=f'{name}: $R_s$ {pct(errs[0], 1, True)}, $R_p$ {pct(errs[1], 1, True)}, $C$ {pct(errs[2], 1, True)}')
        ff = np.logspace(-1, 5, 300)
        ax.loglog(ff, np.abs(r_s + r_p / (1 + 1j * 2 * np.pi * ff * r_p * c)) / 1e3, color=color, lw=1.2)
    short = [r for r in rows if r['case'] == 'shorting_chip']
    r_contact = np.mean([float(r['z_real_ohm']) for r in short])
    print('B1 impedance fits:', {k: [f'{e:+.3f}' for e in v[3]] for k, v in fits.items()}, 'contact', round(r_contact, 3))
    assert np.all(np.abs(fits['good'][3]) < 0.02) and abs(fits['loose_lead'][3][0]) > 0.05 and abs(r_contact - 2.0) < 0.05
    f_c = 1 / (2 * np.pi * R_PARALLEL * CAP)
    assert abs(f_c - 1.59) < 0.01
    ax.text(0.13, 78, r'$R_s + R_p$', color=MUTED, fontsize=11, ha='left', va='top')
    ax.text(8e4, 8.8, r'$R_s$', color=MUTED, fontsize=11, ha='right', va='top')
    ax.axvline(f_c, color=GRID, lw=1.2)
    ax.text(f_c * 1.25, 6.3, r'$1/(2\pi R_pC)$ = 1.6 Hz', color=MUTED, fontsize=10, ha='left', va='bottom')
    ax.set(xlabel='frequency (Hz)', ylabel='|Z| (kΩ)', xlim=(0.1, 1e5), ylim=(6, 300), title='Impedance: two plateaus and a corner')
    ax.set_yticks([10, 20, 50, 100, 200], labels=['10', '20', '50', '100', '200']); ax.set_yticks([], minor=True)
    ax.grid(True, which='major', alpha=0.35); ax.legend(loc='upper right', fontsize=9.5, title='error of the fitted values', title_fontsize=9.5)

    noise = read('b1-noise.csv')
    rms = {}
    for cond, color, name in [('dummy_cell_unshielded', RED, 'dummy cell, open bench'), ('dummy_cell', TEAL, 'dummy cell, shielded'),
                              ('open_input', MUTED, 'cable open')]:
        sel = [r for r in noise if r['condition'] == cond and r['current_range'] == '100uA']
        x = np.array([float(r['current_na']) for r in sel])
        fs = 1 / (float(sel[1]['time_s']) - float(sel[0]['time_s']))
        rms[cond] = x.std(ddof=1)
        freq, asd = _spectrum(x, fs)
        bx.semilogy(freq[1:], asd[1:], color=color, lw=1.6, label=f'{name}: {rms[cond]:.1f} nA rms')
    low = np.array([float(r['current_na']) for r in noise if r['condition'] == 'dummy_cell' and r['current_range'] == '1uA'])
    shielded = np.array([float(r['current_na']) for r in noise if r['condition'] == 'dummy_cell' and r['current_range'] == '100uA'])
    binned = shielded.reshape(-1, 100).mean(axis=1).std(ddof=1)
    johnson = np.sqrt(4 * K_B * T * 250 / (R_SERIES + R_PARALLEL)) * 1e9
    print('B1 noise rms nA:', {k: round(v, 2) for k, v in rms.items()}, '1uA range', round(low.std(ddof=1), 3),
          'binned to 5 Hz', round(binned, 2), 'Johnson nA', round(johnson, 4))
    assert 4.5 < rms['dummy_cell'] < 5.5 and 3.5 < rms['open_input'] < 4.5 and 20 < rms['dummy_cell_unshielded'] < 25
    assert 0.05 < low.std(ddof=1) < 0.07 and abs(johnson - 0.0061) < 0.0002 and 0.2 < binned < 0.9
    lod = 3.3 * rms['dummy_cell'] * 1e-3 / (26.9 / 21)
    assert abs(lod - 0.013) < 0.002, lod
    bx.annotate('mains', xy=(50, 9), xytext=(88, 14), color=RED, fontsize=10.5, ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=RED, lw=1.0))
    bx.set(xlabel='frequency (Hz)', ylabel='current noise (nA per √Hz)', xlim=(0, 250), ylim=(0.08, 60),
           title='Noise on the 100 µA range')
    bx.set_yticks([0.1, 1, 10], labels=['0.1', '1', '10'])
    bx.grid(True, which='major', alpha=0.35); bx.legend(loc='upper right', fontsize=9.5)
    g = fits['good']
    save(fig, 'b1-impedance-and-noise', 'Stage B1: impedance of the dummy cell and the noise floor, on synthetic data',
         'Two panels of synthetic data. Left: impedance magnitude of the dummy cell from 0.1 hertz to 100 '
         'kilohertz on logarithmic axes. It sits at 110 kilohms at low frequency, the sum of the two resistors, '
         'turns over near 1.6 hertz, and settles at the 10 kilohm series resistor above about 100 hertz. A fit to '
         f'the good record returns {g[0] / 1e3:.2f} kilohms, {g[1] / 1e3:.1f} kilohms and {g[2] * 1e6:.3f} microfarads, each '
         'within 2 percent; the record with a loose lead is scattered and its series resistance fits about 15 '
         'percent high. Right: current noise spectra at 0 volts on the 100 microampere range. With the cable '
         f'open the noise is {rms["open_input"]:.1f} nanoamperes rms and flat; with the dummy cell in a shielded box '
         f'{rms["dummy_cell"]:.1f}; on the open bench {rms["dummy_cell_unshielded"]:.0f}, with sharp peaks at the mains '
         'frequency of 50 hertz and at 150 hertz.')
    return fits, rms, r_contact


if __name__ == '__main__':
    m01_concentration_scales()
    m01_measurement_chain()
    m01_technology_ranges()
    m02_nernst_and_references()
    m02_three_electrode_cell()
    m02_kinetics_to_plateau()
    m03_transport_path()
    m03_film_response()
    m03_partition()
    b0_sensitivity()
    b0_design_chart()
    b1_dummy_cell_step()
    b1_impedance_and_noise()
