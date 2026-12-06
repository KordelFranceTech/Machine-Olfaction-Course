"""Figures for Modules 07-09 and build stages B4 and B5: the gas path, water, and the cartridge.

Run from the repository root:

    python3 tools/figures/part3a.py

Module figures plot derivations shown on the pages. Stage figures are drawn from the synthetic
datasets in docs/assets/data/build/ (written by tools/datasets/b4_b5.py).
"""
import csv
import numpy as np
from style import (figure, diagram, box, arrow, save, Rectangle, FancyBboxPatch, Circle, Polygon,
                   DATA, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED)

BUILD = DATA / 'build'
P_ATM, R_GAS = 101325.0, 8.314
RHO_AIR, MU_AIR = 1.18, 1.85e-5            # kg/m3 and Pa s, air near 25 C
Q = 100e-6 / 60                            # m3/s, design flow of 100 mL/min
D_GAS = 1e-5                               # m2/s, order of magnitude for a small molecule in air


def read(name):
    with (BUILD / name).open() as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith('#')))


def p_sat(t_c):
    """Saturation vapour pressure of water in Pa (Magnus form, Alduchov & Eskridge 1996)."""
    return 610.94 * np.exp(17.625 * np.asarray(t_c, float) / (np.asarray(t_c, float) + 243.04))


def dew_point(p_w):
    x = np.log(np.asarray(p_w, float) / 610.94)
    return 243.04 * x / (17.625 - x)


# =============================================================== Module 07
def path_numbers():
    """Every number quoted for the gas path in Module 07, recomputed."""
    d, length = 2e-3, 0.20
    area = np.pi * d ** 2 / 4
    u = Q / area
    tube = dict(u=u, re=RHO_AIR * u * d / MU_AIR, vol=area * length * 1e6, t=area * length / Q,
                dp=128 * MU_AIR * length * Q / (np.pi * d ** 4))
    w, h, lc = 8e-3, 1e-3, 20e-3
    uc = Q / (w * h)
    dh = 2 * w * h / (w + h)
    cell = dict(u=uc, re=RHO_AIR * uc * dh / MU_AIR, vol=w * h * lc * 1e6, t=w * h * lc / Q,
                dp=12 * MU_AIR * lc * Q / (w * h ** 3) / (1 - 0.63 * h / w), cross=h ** 2 / D_GAS)
    filt = dict(vol=0.5, t=0.5e-6 / Q, dp=70e3 * 0.1 / (10 * 3.9))      # example rating: 10 L/min/cm2 at 70 kPa
    dryer = dict(vol=5.0, t=5e-6 / Q)
    assert abs(tube['u'] - 0.531) < 0.001 and abs(tube['re'] - 67.7) < 0.1
    assert abs(tube['vol'] - 0.628) < 0.001 and abs(tube['t'] - 0.377) < 0.001 and abs(tube['dp'] - 15.7) < 0.05
    assert abs(cell['u'] - 0.208) < 0.001 and abs(cell['re'] - 23.6) < 0.1 and abs(cell['vol'] - 0.16) < 1e-6
    assert abs(cell['t'] - 0.096) < 0.001 and abs(cell['dp'] - 1.0) < 0.05 and abs(cell['cross'] - 0.1) < 1e-6
    assert abs(filt['dp'] - 179.5) < 0.5 and abs(filt['t'] - 0.3) < 1e-6 and abs(dryer['t'] - 3.0) < 1e-6
    bypass_vol = tube['vol'] + filt['vol'] + cell['vol']
    assert abs(bypass_vol - 1.29) < 0.01 and abs(bypass_vol * 1e-6 / Q - 0.77) < 0.01
    assert abs((bypass_vol + 5.0) * 1e-6 / Q - 3.77) < 0.01
    assert abs(np.log(10) * 3.0 - 6.91) < 0.01 and abs(1 - np.exp(-1 / 3.0) - 0.283) < 0.001
    assert abs(1 - np.exp(-1 / 0.3) - 0.964) < 0.001
    assert abs(0.01 ** 2 / D_GAS - 10.0) < 1e-9                         # blind pocket 10 mm deep
    p_ethanol = 1e5 * 10 ** (5.24677 - 1598.673 / (298.15 - 46.424))    # Pa, Antoine fit in the NIST WebBook
    c_star = p_ethanol * 46.07 / (R_GAS * 298.15) * 1e6                 # ug/m3
    assert abs(p_ethanol - 7870) < 20 and abs(c_star / 1e8 - 1.46) < 0.02
    return tube, filt, dryer, cell


def gas_path():
    tube, filt, dryer, cell = path_numbers()
    fig, ax = diagram('The gas path of the reference build, sized at 100 mL/min', size=(10.5, 5.6),
                      xlim=(0, 10.5), ylim=(0, 5.6))
    w, xs = 1.45, [0.15, 1.9, 3.65, 5.4, 7.15, 8.9]
    yc = 3.9
    box(ax, xs[0], yc - 0.45, w, 0.9, 'Sample', MUTED, fontsize=11)
    box(ax, xs[1], yc - 0.45, w, 0.9, 'Inlet tube\nPTFE, 2 mm bore', TEAL, fontsize=10.5)
    box(ax, xs[2], yc - 0.45, w, 0.9, 'Particle filter\nabout 1 µm', TEAL, fontsize=10.5)
    box(ax, xs[3], yc + 0.25, w, 0.8, 'Dryer\nsilica gel', PURPLE, fontsize=10.5)
    box(ax, xs[3], yc - 1.05, w, 0.8, 'Bypass', BLUE, fontsize=10.5)
    box(ax, xs[4], yc - 0.45, w, 0.9, 'Flow cell\nstraight channel', ORANGE, fontsize=10.5)
    box(ax, xs[5], yc - 0.45, w, 0.9, 'Flow meter\nand pump', MUTED, fontsize=10.5)
    for a, b in ((0, 1), (1, 2), (4, 5)):
        arrow(ax, (xs[a] + w + 0.04, yc), (xs[b] - 0.04, yc), color=TEAL)
    arrow(ax, (xs[2] + w + 0.04, yc + 0.1), (xs[3] - 0.04, yc + 0.65), color=PURPLE)
    arrow(ax, (xs[2] + w + 0.04, yc - 0.1), (xs[3] - 0.04, yc - 0.65), color=BLUE)
    arrow(ax, (xs[3] + w + 0.04, yc + 0.65), (xs[4] - 0.04, yc + 0.1), color=PURPLE)
    arrow(ax, (xs[3] + w + 0.04, yc - 0.65), (xs[4] - 0.04, yc - 0.1), color=BLUE)
    ax.text(xs[5] + w / 2, yc - 0.62, 'last in line: the sample\nnever passes through\nthe pump', color=MUTED,
            fontsize=10, ha='center', va='top')
    rows = [(2.0, 'volume', [f"{tube['vol']:.2f} mL", f"{filt['vol']:.1f} mL", f"{dryer['vol']:.1f} mL",
                             f"{cell['vol']:.2f} mL"]),
            (1.6, 'transit time', [f"{tube['t']:.2f} s", f"{filt['t']:.1f} s", f"{dryer['t']:.1f} s",
                                   f"{cell['t']:.2f} s"]),
            (1.2, 'pressure drop', [f"{tube['dp']:.0f} Pa", f"about {round(filt['dp'], -1):.0f} Pa", 'measure it',
                                    f"{cell['dp']:.0f} Pa"])]
    for y, label, values in rows:
        ax.text(xs[0] + 0.05, y, label, color=MUTED, fontsize=10.5, ha='left', va='center')
        for x, v in zip(xs[1:5], values):
            ax.text(x + w / 2, y, v, color=FG, fontsize=10.5, ha='center', va='center')
    ax.plot([xs[0], xs[4] + w], [2.3, 2.3], color=GRID, lw=1.0)
    ax.text(xs[0] + 0.05, 0.62, 'On bypass the path holds 1.3 mL and takes 0.8 s. Through the dryer: 6.3 mL and 3.8 s.',
            color=FG, fontsize=10.5, ha='left', va='center')
    ax.text(xs[0] + 0.05, 0.25, 'For comparison, the 27 µm film responds in about 2.5 s. Filter value from an example '
            'datasheet rating.', color=MUTED, fontsize=10.5, ha='left', va='center')
    save(fig, 'm07-gas-path', 'The gas path of the reference build, sized at 100 millilitres per minute',
         'Block diagram of the gas path. Sample, then an inlet tube of PTFE with a 2 millimetre bore (0.63 '
         'millilitres, 0.38 seconds, 16 pascals), a particle filter of about 1 micrometre (0.5 millilitres, 0.3 '
         'seconds, about 180 pascals from an example datasheet rating), then either a silica-gel dryer (5 '
         'millilitres, 3.0 seconds, pressure drop to be measured) or a bypass, then a straight-channel flow cell '
         '(0.16 millilitres, 0.10 seconds, 1 pascal), and last a flow meter and pump, so the sample never passes '
         'through the pump. On bypass the path holds 1.3 millilitres and takes 0.8 seconds; through the dryer, 6.3 '
         'millilitres and 3.8 seconds. The film responds in about 2.5 seconds.')


def mixing_volume():
    t = np.linspace(-2, 20, 2201)
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9), sharey=True)
    step = (t >= 0).astype(float)
    pulse = ((t >= 0) & (t < 1)).astype(float)
    for tau, color, label in [(3.0, TEAL, 'dryer, 5 mL: τ = 3 s'), (0.3, BLUE, 'filter housing, 0.5 mL: τ = 0.3 s')]:
        resp_step = np.where(t >= 0, 1 - np.exp(-np.maximum(t, 0) / tau), 0)
        peak = 1 - np.exp(-1 / tau)
        resp_pulse = np.where(t < 0, 0, np.where(t < 1, 1 - np.exp(-np.maximum(t, 0) / tau),
                                                 peak * np.exp(-(t - 1) / tau)))
        ax.plot(t, resp_step, color=color, label=label)
        bx.plot(t, resp_pulse, color=color, label=f'{label.split(":")[0]}: peak {peak:.0%}')
    ax.plot(t, step, color=ORANGE, lw=1.6, ls=(0, (5, 3)), label='inlet')
    bx.plot(t, pulse, color=ORANGE, lw=1.6, ls=(0, (5, 3)), label='inlet: 1 s pulse')
    t90 = np.log(10) * 3.0
    ax.plot([t90, t90], [0, 0.9], color=MUTED, lw=1.2, ls=(0, (2, 3)))
    ax.plot([-2, t90], [0.9, 0.9], color=MUTED, lw=1.2, ls=(0, (2, 3)))
    ax.text(t90 + 0.4, 0.42, f'90 % after\n{t90:.1f} s', color=MUTED, fontsize=10.5, ha='left', va='center')
    ax.set(xlim=(-2, 20), ylim=(-0.05, 1.12), xlabel='time (s)', ylabel='concentration leaving / entering',
           title='A sustained step arrives late')
    bx.set(xlim=(-2, 20), xlabel='time (s)', title='A short pulse arrives small')
    for a in (ax, bx):
        a.grid(True, alpha=0.35)
    ax.legend(loc='lower right', fontsize=10)
    bx.legend(loc='upper right', fontsize=10)
    save(fig, 'm07-mixing-volume', 'Response of a mixing volume to a step and to a one-second pulse',
         'Two panels computed from the mixing-volume equation at 100 millilitres per minute. Left: after a step '
         'at the inlet, a 5 millilitre dryer with a time constant of 3 seconds reaches 90 percent after 6.9 '
         'seconds, while a 0.5 millilitre filter housing with a time constant of 0.3 seconds follows almost at '
         'once. Right: a one-second pulse leaves the filter housing at 96 percent of its height but leaves the '
         'dryer at only 28 percent, followed by a tail several seconds long.')


def flow_cell():
    tube, filt, dryer, cell = path_numbers()
    fig, ax = diagram('', size=(10.5, 5.8), xlim=(0, 10.5), ylim=(0, 6.0))
    x0, x1, xn = 1.0, 6.6, 7.75                                 # channel ends and the column of notes
    xm = (x0 + x1) / 2
    # ---- upper sketch: the straight-through cell
    ax.text(0.3, 5.75, 'The build: one straight channel, every part of it swept', color=FG, fontsize=13,
            fontweight='bold', ha='left', va='center')
    ax.add_patch(Rectangle((x0, 4.75), x1 - x0, 0.5, facecolor=BG, edgecolor=TEAL, lw=1.7))
    ax.text(xm, 5.0, 'flow lid', color=FG, fontsize=10.5, ha='center', va='center')
    ax.add_patch(Rectangle((x0, 4.15), x1 - x0, 0.6, facecolor=TEAL, alpha=0.13, edgecolor='none'))
    ax.add_patch(Rectangle((x0, 3.55), x1 - x0, 0.6, facecolor=BG, edgecolor=ORANGE, lw=1.7))
    ax.add_patch(Rectangle((xm - 1.2, 4.07), 2.4, 0.08, facecolor=TEAL, edgecolor='none'))
    ax.text(xm, 3.82, 'cartridge with the film in its well', color=FG, fontsize=10.5, ha='center', va='center')
    arrow(ax, (0.2, 4.45), (x0 - 0.05, 4.45), color=TEAL, lw=1.8)
    arrow(ax, (x1 + 0.05, 4.45), (x1 + 0.85, 4.45), color=TEAL, lw=1.8)
    ax.text(0.2, 4.72, 'in', color=TEAL, fontsize=11, ha='left')
    ax.text(x1 + 0.85, 4.72, 'out', color=TEAL, fontsize=11, ha='right')
    for yy in np.linspace(4.22, 4.68, 5):                       # parabolic velocity profile
        length = 1.15 * (1 - ((yy - 4.45) / 0.3) ** 2)
        arrow(ax, (x0 + 0.45, yy), (x0 + 0.45 + length, yy), color=MUTED, lw=1.1)
    arrow(ax, (x1 - 1.0, 4.68), (x1 - 1.0, 4.2), color=PURPLE, lw=1.4, style='<|-|>')
    ax.text(x1 - 0.88, 4.45, '1 mm', color=PURPLE, fontsize=10, ha='left', va='center')
    notes = [f"mean speed {cell['u']:.2f} m/s", f"Reynolds number {cell['re']:.0f}: laminar",
             f"transit {cell['t']:.2f} s", f"across 1 mm by diffusion: {cell['cross']:.1f} s"]
    for k, line in enumerate(notes):
        ax.text(xn, 5.0 - 0.36 * k, line, color=FG, fontsize=10.5, ha='left', va='center')
    # ---- lower sketch: a dead leg
    ax.plot([0.3, 10.2], [3.05, 3.05], color=GRID, lw=1.0)
    ax.text(0.3, 2.7, 'What the build avoids: a blind pocket beside the stream', color=FG, fontsize=13,
            fontweight='bold', ha='left', va='center')
    ax.add_patch(Rectangle((x0, 1.65), x1 - x0, 0.5, facecolor=TEAL, alpha=0.13, edgecolor='none'))
    ax.plot([x0, x1], [2.15, 2.15], color=TEAL, lw=1.7)
    ax.plot([x0, xm - 0.4, xm - 0.4, xm + 0.4, xm + 0.4, x1], [1.65, 1.65, 0.45, 0.45, 1.65, 1.65], color=TEAL, lw=1.7)
    ax.add_patch(Rectangle((xm - 0.4, 0.45), 0.8, 1.2, facecolor=RED, alpha=0.16, edgecolor='none'))
    arrow(ax, (0.2, 1.9), (x0 - 0.05, 1.9), color=TEAL, lw=1.8)
    arrow(ax, (x1 + 0.05, 1.9), (x1 + 0.85, 1.9), color=TEAL, lw=1.8)
    arrow(ax, (x0 + 0.45, 1.9), (x1 - 0.45, 1.9), color=MUTED, lw=1.1)
    arrow(ax, (xm, 1.5), (xm, 0.6), color=RED, lw=1.4, style='<|-|>')
    ax.text(xm + 0.55, 1.02, '10 mm deep,\nnot swept', color=RED, fontsize=10.5, ha='left', va='center')
    for k, line in enumerate(['exchanges by diffusion only', 'ℓ²/D = 10 s: 100 transits',
                              'shows up as a slow tail']):
        ax.text(xn, 2.05 - 0.36 * k, line, color=FG, fontsize=10.5, ha='left', va='center')
    save(fig, 'm07-flow-cell', 'Why the flow cell is a straight channel',
         'Two side views, not to scale. Top: the flow cell of the reference build. Gas enters at one end of a '
         'straight channel 1 millimetre high between the flow lid and the cartridge, passes over the film in its '
         'well and leaves at the opposite end. Mean speed 0.21 metres per second, Reynolds number 24, transit '
         '0.10 seconds, and diffusion across the 1 millimetre of gas takes about 0.1 seconds. Bottom: a channel '
         'with a blind pocket 10 millimetres deep, which the flow does not sweep. It exchanges with the stream by '
         'diffusion only, in about 10 seconds or a hundred transit times, and appears in the signal as a slow tail.')


# =============================================================== Module 08
def water_numbers():
    """Every number quoted for water in Module 08, recomputed."""
    p_w = 0.90 * p_sat(34.0)
    y_in, y_out = p_w / P_ATM, p_sat(22.0) / P_ATM
    r_in, r_out = y_in / (1 - y_in), y_out / (1 - y_out)
    n_total = P_ATM * 100e-6 / (R_GAS * (34.0 + 273.15))                # mol/min at 34 C
    n_dry = n_total * (1 - y_in)
    out = dict(p_w=p_w, y_in=y_in, y_out=y_out, dew=dew_point(p_w), r_in=r_in, r_out=r_out,
               water_in=n_total * y_in * 18.015e3, condensed=n_dry * (r_in - r_out) * 18.015e3,
               vapour_out=n_dry * r_out * 18.015e3, rh_needed=p_w / p_sat(22.0))
    assert abs(p_sat(34.0) - 5314) < 2 and abs(p_sat(22.0) - 2639) < 2 and abs(p_sat(25.0) - 3162) < 2
    assert abs(out['p_w'] - 4782) < 2 and abs(out['y_in'] - 0.0472) < 1e-4 and abs(out['dew'] - 32.1) < 0.05
    assert abs(out['y_out'] - 0.0260) < 1e-4 and abs(out['rh_needed'] - 1.81) < 0.01
    assert abs(out['r_in'] - 0.0495) < 1e-4 and abs(out['r_out'] - 0.0267) < 1e-4
    assert abs(out['water_in'] - 3.37) < 0.01 and abs(out['condensed'] - 1.55) < 0.01
    assert abs(out['vapour_out'] - 1.82) < 0.01
    assert abs(dew_point(0.42 * p_sat(31.0)) - 16.6) < 0.05 and abs(dew_point(0.91 * p_sat(35.0)) - 33.3) < 0.05
    assert abs(dew_point(0.753 * p_sat(25.0)) - 20.3) < 0.05
    assert abs(dew_point(0.50 * p_sat(22.0)) - 11.1) < 0.05 and abs(dew_point(0.50 * p_sat(25.0)) - 13.9) < 0.05
    assert abs(dew_point(p_w / 2) - 20.4) < 0.05 and abs(dew_point(p_w / 3) - 14.0) < 0.05   # dilution 1:1, 1:2
    assert abs(p_w / P_ATM / 100e-6 - 472) < 1                                       # water against 100 ppm
    assert abs(p_w / p_sat(37.0) - 0.76) < 0.005                                     # warmed to 37 C
    assert abs((2 / 3) * np.sqrt(2) * 2 - 1.9) < 0.02                                # % uncertainty of a 1:2 dilution
    assert abs(8.0 * 0.20 / (out['water_in'] * 1e-3) / 60 - 7.9) < 0.05           # hours to exhaust 8 g of gel
    k_ethanol = 1.9 * R_GAS * 298.15
    assert abs(k_ethanol - 4710) < 5 and abs(1.2 * R_GAS * 298.15 - 2975) < 5
    assert abs(0.27 * R_GAS * 298.15 - 669) < 2 and abs(3.3e-4 * R_GAS * 298.15 - 0.82) < 0.01
    assert abs(k_ethanol * 0.05 - 235) < 1 and abs(k_ethanol * 0.05 / 100 * 60 - 141) < 1
    return out


def dew_point_map():
    wn = water_numbers()
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2), gridspec_kw={'width_ratios': [1.75, 1]})
    temp = np.linspace(10, 40, 301)
    for rh, lw, color in [(1.0, 2.6, FG), (0.75, 1.4, MUTED), (0.5, 1.4, MUTED), (0.25, 1.4, MUTED)]:
        ax.plot(temp, 100 * rh * p_sat(temp) / P_ATM, color=color, lw=lw)
    for rh, xx, yy in [(1.0, 36.3, 6.6), (0.75, 39.6, 5.35), (0.5, 39.6, 3.6), (0.25, 39.6, 1.85)]:
        ax.text(xx, yy, f'{100 * rh:.0f} %', color=FG if rh == 1.0 else MUTED, fontsize=10.5, ha='right',
                va='center')
    tb = np.linspace(31, 35, 50)
    ax.fill_between(tb, 100 * 0.42 * p_sat(tb) / P_ATM, 100 * 0.91 * p_sat(tb) / P_ATM, color=ORANGE, alpha=0.35,
                    edgecolor=ORANGE, lw=1.2)
    ax.text(30.6, 1.55, 'simulated breath\n31–35 °C, 42–91 %', color=ORANGE, fontsize=10.5, ha='center', va='center')
    ax.annotate('', xy=(32.6, 2.35), xytext=(31.2, 1.9), arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.1))
    y22 = 100 * wn['y_out']
    ax.axhline(y22, color=BLUE, lw=1.6, ls=(0, (5, 3)))
    ax.text(10.5, 6.15, 'dashed: saturated at 22 °C. Gas above this\nline wets a room-temperature surface',
            color=BLUE, fontsize=10.5, ha='left', va='center')
    ax.plot([34], [100 * wn['y_in']], 'o', color=TEAL, ms=9)
    ax.annotate('', xy=(wn['dew'], 100 * wn['y_in']), xytext=(33.75, 100 * wn['y_in']),
                arrowprops=dict(arrowstyle='-|>', color=TEAL, lw=1.6))
    ax.text(31.6, 5.0, f"34 °C, 90 %:\ndew point {wn['dew']:.1f} °C", color=TEAL, fontsize=10.5, ha='right',
            va='bottom')
    ax.set(xlim=(10, 40), ylim=(0, 7.4), xlabel='gas temperature (°C)', ylabel='water in the gas (% by mole)',
           title='Relative humidity is not water content')
    ax.grid(True, alpha=0.35)
    ax.text(10.5, 6.9, 'curves: relative humidity', color=MUTED, fontsize=10.5, ha='left', va='center')

    bx.bar([0], [wn['water_in']], width=0.55, color=TEAL)
    bx.bar([1], [wn['vapour_out']], width=0.55, color=TEAL)
    bx.bar([1], [wn['condensed']], width=0.55, bottom=[wn['vapour_out']], color=RED)
    bx.text(0, wn['water_in'] / 2, f"{wn['water_in']:.2f}\nvapour", color=BG, fontsize=11, ha='center', va='center',
            fontweight='bold')
    bx.text(1, wn['vapour_out'] / 2, f"{wn['vapour_out']:.2f}\nvapour", color=BG, fontsize=11, ha='center',
            va='center', fontweight='bold')
    bx.text(1, wn['vapour_out'] + wn['condensed'] / 2, f"{wn['condensed']:.2f}\nliquid", color=BG, fontsize=11,
            ha='center', va='center', fontweight='bold')
    bx.set_xticks([0, 1], labels=['enters at\n34 °C, 90 %', 'after a\n22 °C tube'])
    bx.set(xlim=(-0.55, 1.55), ylim=(0, 4.3), ylabel='water (mg per minute at 100 mL/min)',
           title='Cooled in the line')
    bx.grid(True, axis='y', alpha=0.35)
    bx.text(0.5, 3.95, 'about 1.6 µL of liquid a minute:\nmore than the whole 1 µL film', color=RED, fontsize=10.5,
            ha='center', va='center')
    save(fig, 'm08-dew-point-map', 'Water content, relative humidity and dew point',
         'Two panels computed from the Magnus equation at one atmosphere. Left: water content of a gas in percent '
         'by mole against temperature from 10 to 40 degrees Celsius, with curves for 25, 50, 75 and 100 percent '
         'relative humidity. A shaded band marks simulated breath, 31 to 35 degrees and 42 to 91 percent. A point '
         'at 34 degrees and 90 percent holds 4.7 percent water and has a dew point of 32.1 degrees. A horizontal '
         'line at 2.6 percent marks saturation at 22 degrees: gas above it condenses on a surface at room '
         'temperature. Right: at 100 millilitres per minute that gas carries 3.37 milligrams of water a minute; '
         'after a tube at 22 degrees, 1.82 milligrams a minute remain as vapour and 1.55 have condensed.')


def gamma4(x):
    """Fraction that has emerged from four stirred tanks in series; x is time over one tank's time constant."""
    x = np.maximum(np.asarray(x, float), 0)
    return 1 - np.exp(-x) * (1 + x + x ** 2 / 2 + x ** 3 / 6)


def dryer_retention():
    tau0 = 3.0                                                          # s, 5 mL at 100 mL/min
    cases = [(0, MUTED, "k′ = 0: not retained"), (6, TEAL, "k′ = 6"), (25, BLUE, "k′ = 25"), (40, ORANGE, "k′ = 40")]
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    t = np.linspace(0, 300, 1201)
    expo = np.logspace(0.5, 3.5, 300)
    at120 = {}
    for k, color, label in cases:
        tank = (1 + k) * tau0 / 4
        ax.plot(t, gamma4(t / tank), color=color, label=f'{label}, mean delay {(1 + k) * tau0:.0f} s')
        bx.semilogx(expo, gamma4(expo / tank), color=color, label=label)
        at120[k] = float(gamma4(120 / tank))
    assert abs(at120[40] - 0.547) < 0.005 and abs(at120[25] - 0.862) < 0.005 and at120[6] > 0.999, at120
    ax.set(xlim=(0, 300), ylim=(-0.03, 1.08), xlabel='time after the step (s)',
           ylabel='concentration leaving / entering', title='A step through the dryer')
    ax.grid(True, alpha=0.35)
    ax.legend(loc='lower right', fontsize=10)
    bx.axvline(120, color=PURPLE, lw=1.5, ls=(0, (5, 3)))
    bx.text(135, 0.07, 'the 120 s exposure\nused in stage B5', color=PURPLE, fontsize=10.5, ha='left', va='bottom')
    bx.set(xlim=(3, 3000), ylim=(-0.03, 1.08), xlabel='exposure time (s)',
           ylabel='apparent recovery at the end of the exposure', title='Recovery depends on the wait')
    bx.grid(True, which='both', alpha=0.3)
    save(fig, 'm08-dryer-retention', 'A dryer delays the vapours it retains',
         'Two panels from a retention model with invented retention factors: a 5 millilitre dryer at 100 '
         'millilitres per minute treated as four stirred tanks in series, each slowed by a factor of one plus k '
         'prime. Left: after a step at the inlet, an unretained gas emerges within seconds, while vapours with '
         'retention factors of 6, 25 and 40 emerge with mean delays of 21, 78 and 123 seconds. Right: the '
         'apparent recovery at the end of an exposure rises with exposure time. After 120 seconds it is 100 '
         'percent, 86 percent and 55 percent for retention factors of 6, 25 and 40.')
    return at120


def simulated_breath():
    wn = water_numbers()
    fig, ax = diagram('Simulated breath: a test atmosphere made from gas, water and heat', size=(10.5, 5.6),
                      xlim=(0, 10.5), ylim=(0, 5.6))
    w, h, y = 1.7, 1.05, 3.75
    xs = [0.15, 2.2, 4.25, 6.3, 8.35]
    labels = [('CO₂ blend\n4–6 % in air', MUTED), ('Flow control\nabove 100 mL/min', MUTED),
              ('Bubbler in a\nwater bath at T$_d$', BLUE), ('Warmed line\nat T = 31–35 °C', ORANGE),
              ('Inlet of\nthe build', TEAL)]
    for (text, color), x in zip(labels, xs):
        box(ax, x, y, w, h, text, color, fontsize=10.5)
    for a, b in zip(xs[:-1], xs[1:]):
        arrow(ax, (a + w + 0.04, y + h / 2), (b - 0.04, y + h / 2), color=TEAL)
    box(ax, 6.2, 2.1, 1.9, 0.85, 'Vapour dose:\nheadspace by syringe', PURPLE, fontsize=10.5)
    arrow(ax, (7.15, 2.99), (7.15, y - 0.04), color=PURPLE)
    arrow(ax, (9.2, y - 0.3), (9.2, 3.05), color=MUTED, lw=1.3)
    ax.text(9.2, 2.9, 'excess\nto vent', color=MUTED, fontsize=10, ha='center', va='top')
    ax.text(0.2, 2.75, 'The bath temperature is the dew point:', color=FG, fontsize=11.5, ha='left', va='center')
    ax.text(0.2, 2.3, 'relative humidity at the inlet = p$_{sat}$(T$_d$) / p$_{sat}$(T)', color=BLUE, fontsize=11.5,
            ha='left', va='center')
    ax.text(0.2, 1.65, 'wanted at the inlet', color=MUTED, fontsize=10.5, ha='left', va='center')
    ax.text(3.0, 1.65, 'bath temperature', color=MUTED, fontsize=10.5, ha='left', va='center')
    rows = [('31 °C, 42 %', dew_point(0.42 * p_sat(31.0))), ('34 °C, 90 %', wn['dew']),
            ('35 °C, 91 %', dew_point(0.91 * p_sat(35.0)))]
    for k, (cond, td) in enumerate(rows):
        ax.text(0.2, 1.25 - 0.38 * k, cond, color=FG, fontsize=10.5, ha='left', va='center')
        ax.text(3.0, 1.25 - 0.38 * k, f'{td:.1f} °C', color=FG, fontsize=10.5, ha='left', va='center')
    ax.text(5.6, 1.05, 'A test atmosphere, not breath.\nThe build is never connected to a person.', color=RED,
            fontsize=11, ha='left', va='center')
    save(fig, 'm08-simulated-breath', 'How simulated breath is made',
         'Block diagram. A carbon dioxide blend of 4 to 6 percent in air passes a flow control set above 100 '
         'millilitres per minute, a bubbler in a water bath held at the dew-point temperature, and a line warmed '
         'to between 31 and 35 degrees Celsius, to the inlet of the build, with the excess going to a vent. A '
         'vapour dose of headspace is added by syringe into the warmed line. The relative humidity at the inlet '
         'is the saturation pressure at the bath temperature divided by the saturation pressure at the line '
         'temperature. Bath temperatures: 16.6 degrees for 42 percent at 31 degrees, 32.1 degrees for 90 percent '
         'at 34 degrees, 33.3 degrees for 91 percent at 35 degrees. A note states that this is a test '
         'atmosphere and the build is never connected to a person.')


# =============================================================== Module 09
RHO_IL, GAMMA_IL, MU_IL = 1520.0, 0.036, 0.0325        # [EMIM][NTf2] at 25 C: kg/m3, N/m, Pa s (NIST ILThermo)
WELL_R = 3.45e-3                                       # m, radius of the 37 mm2 well
G = 9.81


def storage_loss():
    k, c0, b = 0.015, 20.0, 0.5
    t95 = -np.log(0.95) / k
    assert abs(t95 - 3.42) < 0.005 and abs(np.exp(-k * 8) - 0.887) < 0.001 and abs(b / k - 33.3) < 0.05
    c8 = c0 * np.exp(-k * 8) + b / k * (1 - np.exp(-k * 8))
    assert abs(c8 - 21.5) < 0.05
    t = np.linspace(0, 24, 481)
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    ax.plot(t, 100 * np.exp(-k * t), color=TEAL)
    ax.axhline(95, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    ax.plot([t95, t95], [60, 95], color=MUTED, lw=1.2, ls=(0, (2, 3)))
    ax.text(t95 + 0.4, 63, f'95 % limit reached\nafter {t95:.1f} h', color=MUTED, fontsize=10.5, ha='left',
            va='bottom')
    ax.plot([8], [100 * np.exp(-k * 8)], 'o', color=ORANGE, ms=8)
    ax.text(8.5, 100 * np.exp(-k * 8) + 0.6, f'overnight (8 h): {100 * np.exp(-k * 8):.0f} %', color=ORANGE,
            fontsize=10.5, ha='left', va='bottom')
    ax.set(xlim=(0, 24), ylim=(60, 102), xlabel='storage time (h)', ylabel='vapour remaining (%)',
           title='Loss alone: k = 0.015 per hour')
    ax.grid(True, alpha=0.35)
    original = c0 * np.exp(-k * t)
    background = b / k * (1 - np.exp(-k * t))
    bx.plot(t, original, color=TEAL, label='from the original sample')
    bx.plot(t, background, color=RED, label='released by the container')
    bx.plot(t, original + background, color=FG, ls=(0, (5, 3)), label='what the sensor reads')
    bx.set(xlim=(0, 24), ylim=(0, 26), xlabel='storage time (h)', ylabel='concentration (arbitrary units)',
           title='Loss plus a background source')
    bx.grid(True, alpha=0.35)
    bx.legend(loc='center left', fontsize=10)
    save(fig, 'm09-storage-loss', 'A stored gas sample loses vapour and gains background',
         'Two panels computed from a first-order model. Left: with a loss rate of 0.015 per hour and nothing '
         'else, the vapour remaining falls below 95 percent after 3.4 hours and is 89 percent after 8 hours. '
         'Right: the same loss with a container that releases 0.5 units per hour into a sample that started at '
         '20 units. The part from the original sample falls, the part released by the container rises, and the '
         'total that a sensor reads rises slowly, so a steady or rising reading hides the loss.')


def contact_numbers():
    rho_au, hardness, force = 2.4e-8, 1e9, 1.0
    a = np.sqrt(force / (np.pi * hardness))
    r_c = rho_au / (2 * a)
    assert abs(a * 1e6 - 17.8) < 0.1 and abs(r_c * 1e3 - 0.67) < 0.01
    smear = (1 / 0.91) * 2e-3 / (1e-3 * 1e-6)
    assert abs(smear / 1e6 - 2.2) < 0.01
    y_cpe = 4.5e-7 * (1j * 2 * np.pi * 1.0) ** 0.90                     # film interface at 1 Hz (stage B2 values)
    z_clean = 1 / y_cpe
    z_leak = 1 / (y_cpe + 1 / 2.2e6)
    assert abs(abs(z_clean) / 1e3 - 425) < 1 and abs(np.degrees(np.angle(z_clean)) + 81.0) < 0.01
    assert abs(np.degrees(np.angle(z_leak)) + 70.5) < 0.1
    assert abs(0.5 / 9.0 - 0.056) < 0.001
    assert abs(y_cpe.real * 1e6 - 0.37) < 0.005 and abs(y_cpe.imag * 1e6 - 2.32) < 0.005
    assert abs(1e9 / smear - 455) < 1
    return a, r_c, smear, z_clean, z_leak


def contact_and_leakage():
    a, r_c, smear, _, _ = contact_numbers()
    fig, ax = diagram('', size=(10.5, 5.6), xlim=(0, 10.5), ylim=(0, 5.6))
    # ---- left: one spring pin on its pad
    ax.text(0.2, 5.3, 'One spring pin on its pad', color=FG, fontsize=13, fontweight='bold', ha='left', va='center')
    ax.add_patch(FancyBboxPatch((0.5, 3.75), 3.3, 0.7, boxstyle='round,pad=0.02,rounding_size=0.06',
                                facecolor=BG, edgecolor=ORANGE, lw=1.7))
    ax.text(2.15, 4.1, 'cartridge carrier', color=FG, fontsize=10.5, ha='center', va='center')
    ax.add_patch(Rectangle((1.45, 3.63), 1.4, 0.12, facecolor=ORANGE, edgecolor='none'))
    ax.text(3.0, 3.52, 'gold pad', color=ORANGE, fontsize=10.5, ha='left', va='center')
    ax.add_patch(FancyBboxPatch((1.97, 2.75), 0.36, 0.86, boxstyle='round,pad=0.0,rounding_size=0.17',
                                facecolor=BG, edgecolor=BLUE, lw=1.7))
    ax.add_patch(Rectangle((1.8, 1.25), 0.7, 1.5, facecolor=BG, edgecolor=BLUE, lw=1.7))
    ys = np.linspace(1.35, 2.65, 13)
    ax.plot(2.15 + 0.2 * np.array([0, 1, -1, 1, -1, 1, -1, 1, -1, 1, -1, 1, 0]), ys, color=BLUE, lw=1.4)
    ax.add_patch(Rectangle((0.5, 0.75), 3.3, 0.5, facecolor=BG, edgecolor=BLUE, lw=1.7))
    ax.text(2.15, 1.0, 'base', color=FG, fontsize=10.5, ha='center', va='center')
    ax.text(0.5, 2.0, 'plunger,\nbarrel and\nspring:\nabout 1 N', color=BLUE, fontsize=10.5, ha='left', va='center')
    ax.annotate('', xy=(2.3, 3.6), xytext=(2.9, 2.85), arrowprops=dict(arrowstyle='-', color=TEAL, lw=1.2))
    ax.text(2.75, 2.3, f'metal touches over a spot\nof radius a ≈ {a * 1e6:.0f} µm:\nρ/2a ≈ {r_c * 1e3:.1f} mΩ if clean',
            color=TEAL, fontsize=10.5, ha='left', va='center')
    # ---- right: where the resistances sit
    ax.plot([4.9, 4.9], [0.3, 5.45], color=GRID, lw=1.0)
    ax.text(5.15, 5.3, 'What the potentiostat sees', color=FG, fontsize=13, fontweight='bold', ha='left',
            va='center')
    yc = 3.9
    for x0, x1 in [(5.15, 5.4), (6.55, 7.0), (8.7, 9.05), (10.2, 10.35)]:
        ax.plot([x0, x1], [yc, yc], color=MUTED, lw=1.4)
    for x, wd, text, color in [(5.4, 1.15, 'pin, pad\nand lead', BLUE), (7.0, 1.7, 'film: 9.0 Ω\nplus interfaces', TEAL),
                               (9.05, 1.15, 'pin, pad\nand lead', BLUE)]:
        ax.add_patch(Rectangle((x, yc - 0.4), wd, 0.8, facecolor=BG, edgecolor=color, lw=1.7))
        ax.text(x + wd / 2, yc, text, color=FG, fontsize=10.5, ha='center', va='center')
    for x in (6.75, 8.87):
        ax.add_patch(Circle((x, yc), 0.06, facecolor=MUTED, edgecolor='none'))
    ax.plot([6.75, 6.75, 7.2], [yc, 2.35, 2.35], color=MUTED, lw=1.4)
    ax.plot([8.5, 8.87, 8.87], [2.35, 2.35, yc], color=MUTED, lw=1.4)
    ax.add_patch(Rectangle((7.2, 1.95), 1.3, 0.8, facecolor=BG, edgecolor=RED, lw=1.7))
    ax.text(7.85, 2.35, 'carrier\nsurface', color=FG, fontsize=10.5, ha='center', va='center')
    ax.text(5.15, 4.82, 'pin, pad and lead: about 2 Ω for the pair', color=BLUE, fontsize=10.5, ha='left',
            va='center')
    ax.text(5.15, 4.5, 'B4: the pair stays within 0.5 Ω of its first value', color=BLUE, fontsize=10.5, ha='left',
            va='center')
    ax.text(7.85, 1.7, 'B4: above 1 GΩ', color=RED, fontsize=10.5, ha='center', va='center')
    ax.text(5.15, 0.95, f'A 1 µm smear of ionic liquid between pads 2 mm apart is {smear / 1e6:.1f} MΩ,',
            color=FG, fontsize=10.5, ha='left', va='center')
    ax.text(5.15, 0.58, 'about five hundred times below the limit.', color=FG, fontsize=10.5, ha='left',
            va='center')
    save(fig, 'm09-contact-and-leakage', 'Contact resistance in series, leakage in parallel',
         'Two diagrams. Left: a spring pin in the base, with plunger, barrel and spring giving about 1 newton, '
         'presses on a gold pad under the cartridge carrier. Metal touches over a spot of radius about 18 '
         'micrometres, whose constriction resistance is about 0.7 milliohms if clean. Right: the circuit the '
         'potentiostat sees. Two blocks of pin, pad and lead, together about 2 ohms, sit in series with the film '
         'of 9.0 ohms and its interfaces; stage B4 requires them to stay within 0.5 ohms. The carrier surface '
         'forms a leakage path in parallel with the film; stage B4 requires it to stay above 1 gigaohm. A 1 '
         'micrometre smear of ionic liquid between pads 2 millimetres apart is 2.2 megaohms.')


def leakage_current():
    a, r_c, smear, _, _ = contact_numbers()
    fig, ax = figure(size=(10, 5.4))
    r = np.logspace(5, 11, 200)
    ax.loglog(r, 1e9 / r, color=FG)
    ax.axvspan(1e9, 1e11, color=TEAL, alpha=0.12)
    ax.text(1.25e9, 6e3, 'pass: above 1 GΩ', color=TEAL, fontsize=11, ha='left', va='center')
    for level, label, xx in [(27e3, 'oxygen in air on a 27 µm film: 27 µA', 3e6),
                             (1.3e3, 'one percent of oxygen: 1.3 µA', 3e6), (1.0, 'a trace target: 1 nA', 1.3e5)]:
        ax.axhline(level, color=MUTED, lw=1.2, ls=(0, (5, 3)))
        ax.text(xx, level * 1.25, label, color=MUTED, fontsize=10.5, ha='left', va='bottom')
    ax.plot([smear], [1e9 / smear], 'o', color=RED, ms=10)
    ax.annotate(f'1 µm smear of ionic liquid\nbetween pads: {smear / 1e6:.1f} MΩ, up to {1e9 / smear:.0f} nA',
                xy=(smear, 1e9 / smear), xytext=(1.5e5, 12), color=RED, fontsize=10.5, ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=RED, lw=1.1))
    ax.plot([1e9], [1.0], 'o', color=TEAL, ms=10)
    ax.set(xlim=(1e5, 1e11), ylim=(1e-2, 1e5), xlabel='insulation resistance between adjacent pins (Ω)',
           ylabel='leakage current at 1 V (nA)', title='What a leakage path costs at 1 V')
    ax.grid(True, which='major', alpha=0.35)
    save(fig, 'm09-leakage-current', 'Leakage current against insulation resistance at one volt',
         'Log-log plot of leakage current at 1 volt against the insulation resistance between adjacent pins, '
         'from 100 kilohms to 100 gigaohms: a straight line, current equals voltage over resistance. Horizontal '
         'lines mark the oxygen current in air on a 27 micrometre film (27 microamperes), one percent of oxygen '
         '(1.3 microamperes) and a trace target (1 nanoampere). The pass region is above 1 gigaohm, where leakage '
         'is below 1 nanoampere. A 1 micrometre smear of ionic liquid between pads, 2.2 megaohms, can leak up to '
         'about 455 nanoamperes.')


def film_numbers():
    cap_len = np.sqrt(GAMMA_IL / (RHO_IL * G))
    bond = lambda length: RHO_IL * G * length ** 2 / GAMMA_IL
    r1 = (3 * 1e-9 / (4 * np.pi)) ** (1 / 3)
    r5 = (3 * 5e-9 / (4 * np.pi)) ** (1 / 3)
    speed = lambda h: RHO_IL * G * h ** 2 / (3 * MU_IL)                 # m/s on a vertical wall
    assert abs(cap_len * 1e3 - 1.55) < 0.005 and abs(bond(WELL_R) - 4.9) < 0.05
    assert abs(r1 * 1e3 - 0.62) < 0.005 and abs(bond(r1) - 0.16) < 0.005 and abs(bond(r5) - 0.47) < 0.005
    assert abs(speed(27e-6) * 1e3 - 0.111) < 0.001 and abs(2 * WELL_R / speed(27e-6) - 62) < 0.5
    assert abs(2 * WELL_R / (speed(27e-6) * np.sin(np.radians(10))) / 60 - 5.9) < 0.05
    assert abs(2 * WELL_R / speed(135e-6) - 2.5) < 0.05
    assert abs(speed(54e-6) * 0.5 * 1e3 - 0.22) < 0.005 and abs(speed(54e-6) * 0.5 * 20 * 1e3 - 4.5) < 0.05
    assert abs(speed(27e-6) * 0.5 * 20 * 1e3 - 1.1) < 0.02
    assert abs(-np.log(0.90) / 5 - 0.021) < 0.0005 and abs(-np.log(0.98) / (-np.log(0.90) / 5) - 0.96) < 0.005
    sag = RHO_IL * G / GAMMA_IL * WELL_R ** 3 / (9 * np.sqrt(3))        # equilibrium sag of a pinned film, vertical
    assert abs(sag * 1e3 - 1.09) < 0.01 and abs(np.degrees(np.arcsin(27e-6 / sag)) - 1.4) < 0.05
    return cap_len, bond, r1, r5, speed


def film_tilt():
    cap_len, bond, r1, r5, speed = film_numbers()
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2))
    ell = np.logspace(-1, 1, 100)
    ax.loglog(ell, bond(ell * 1e-3), color=FG)
    ax.axhspan(1e-3, 1, color=TEAL, alpha=0.10)
    ax.axhspan(1, 100, color=RED, alpha=0.10)
    ax.text(2.0, 0.05, 'surface tension\nwins: the liquid\nholds its shape', color=TEAL, fontsize=10.5, ha='left',
            va='center')
    ax.text(0.115, 30, 'gravity wins:\nthe liquid moves', color=RED, fontsize=10.5, ha='left', va='center')
    points = [(0.3, 'rim height\n0.3 mm', (0.36, 0.011), 'left'), (r1 * 1e3, '1 µL as a drop', (0.56, 0.23), 'right'),
              (r5 * 1e3, '5 µL as a drop', (0.97, 0.66), 'right'),
              (WELL_R * 1e3, 'film across\nthe 6.9 mm well', (9.3, 2.0), 'right')]
    for x, label, (tx, ty), ha in points:
        ax.plot([x], [bond(x * 1e-3)], 'o', color=ORANGE, ms=8)
        ax.text(tx, ty, label, color=ORANGE, fontsize=10.5, ha=ha, va='center')
    ax.axvline(cap_len * 1e3, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    ax.text(cap_len * 1e3 * 1.08, 0.0016, f'capillary length\n{cap_len * 1e3:.2f} mm', color=MUTED, fontsize=10.5,
            ha='left', va='bottom')
    ax.set(xlim=(0.1, 10), ylim=(1e-3, 100), xlabel='length scale ℓ (mm)', ylabel='Bond number ρgℓ²/γ',
           title='Held in the well, but not held flat')
    ax.grid(True, which='major', alpha=0.35)

    theta = np.logspace(np.log10(2), np.log10(90), 200)
    for h_um, color in [(27, TEAL), (54, BLUE), (135, ORANGE)]:
        tcross = 2 * WELL_R / (speed(h_um * 1e-6) * np.sin(np.radians(theta)))
        bx.loglog(theta, tcross, color=color, label=f'{h_um} µm film')
    for level, label in [(60, '1 minute'), (3600, '1 hour')]:
        bx.axhline(level, color=MUTED, lw=1.2, ls=(0, (5, 3)))
        bx.text(88 if level > 100 else 36, level * 1.1, label, color=MUTED, fontsize=10.5,
                ha='right' if level > 100 else 'center', va='bottom')
    bx.set(xlim=(2, 90), ylim=(1, 2e4), xlabel='tilt from level (degrees)',
           ylabel='time for the film to creep across the well (s)', title='How long a tilt can last')
    bx.set_xticks([2, 5, 10, 20, 45, 90], labels=['2', '5', '10', '20', '45', '90'])
    bx.set_xticks([], minor=True)
    bx.grid(True, which='major', alpha=0.35)
    bx.legend(loc='lower left', fontsize=10.5)
    save(fig, 'm09-film-tilt', 'Bond number of the film and how long it survives a tilt',
         'Two panels computed for [EMIM][NTf2] at 25 degrees Celsius. Left: Bond number against length scale on '
         'logarithmic axes, crossing one at the capillary length of 1.55 millimetres. The rim height of 0.3 '
         'millimetres and the 1 and 5 microlitre deposits gathered into drops lie below one, where surface '
         'tension wins and the liquid holds its shape. The film spread across the 6.9 millimetre well lies at '
         '4.9, where gravity wins and the liquid moves. Right: the time for a film to creep across the well '
         'against tilt angle. A 27 micrometre film takes about one minute when vertical and about six minutes at '
         '10 degrees; films of 54 and 135 micrometres are four and twenty-five times faster.')


# =============================================================== Stage B4
def b4_contacts():
    rows = read('b4-contact-resistance.csv')
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    verdict = {}
    for label, color, name in [('new_pins', TEAL, 'new pins'), ('worn_pins', RED, 'worn pins'),
                               ('smeared_carrier', ORANGE, 'smeared carrier')]:
        sel = [r for r in rows if r['contact_set'] == label]
        n = np.array([int(r['insertion']) for r in sel])
        loop = np.array([float(r['loop_resistance_ohm']) for r in sel])
        leak = 1.0 / (np.array([float(r['leakage_current_na']) for r in sel]) * 1e-9) / 1e9      # gigaohm at 1.00 V
        dev = np.abs(loop - loop[0])
        verdict[label] = (bool(dev.max() <= 0.5), bool(leak.min() >= 1.0),
                          int(n[dev > 0.5][0]) if (dev > 0.5).any() else None,
                          int(n[leak < 1.0][0]) if (leak < 1.0).any() else None)
        ax.plot(n, loop, 'o-', color=color, ms=5, lw=1.6, label=f'{name}: largest change {dev.max():.2f} Ω')
        bx.semilogy(n, leak, 'o-', color=color, ms=5, lw=1.6, label=name)
    print('B4 contact verdicts', verdict)
    assert verdict['new_pins'][:2] == (True, True), verdict
    assert verdict['worn_pins'][:2] == (False, True) and verdict['worn_pins'][2] == 7, verdict
    assert verdict['smeared_carrier'][:2] == (True, False) and verdict['smeared_carrier'][3] == 15, verdict
    ax.axhspan(1.5, 2.5, color=TEAL, alpha=0.10)
    ax.text(20.3, 1.56, 'band: 0.5 Ω either side of 2.0 Ω', color=TEAL, fontsize=10.5, ha='right', va='bottom')
    ax.set(xlim=(0.5, 20.5), ylim=(1.4, 4.7), xlabel='insertion number', ylabel='loop resistance (Ω)',
           title='Contacts, with a shorting cartridge')
    ax.set_xticks([1, 5, 10, 15, 20])
    ax.grid(True, alpha=0.35)
    ax.legend(loc='upper left', fontsize=10)
    bx.axhline(1.0, color=MUTED, lw=1.4, ls=(0, (5, 3)))
    bx.text(0.8, 1.15, 'pass: above 1 GΩ', color=MUTED, fontsize=10.5, ha='left', va='bottom')
    bx.set(xlim=(0.5, 20.5), ylim=(0.03, 300), xlabel='insertion number',
           ylabel='insulation between adjacent pins (GΩ)', title='Insulation, with a blank cartridge')
    bx.set_xticks([1, 5, 10, 15, 20])
    bx.grid(True, which='major', alpha=0.35)
    bx.legend(loc='lower left', fontsize=10)
    save(fig, 'b4-contact-resistance', 'Stage B4 contact resistance and insulation over twenty insertions',
         'Two panels of synthetic data for three contact sets over twenty insertions. Left: loop resistance read '
         'with a shorting cartridge. New pins and a smeared carrier stay near 2.0 ohms; worn pins creep upward '
         'with erratic jumps and first move more than 0.5 ohms from their first reading at insertion 7. Right: '
         'insulation resistance between adjacent pins on a logarithmic axis. New and worn pins stay near 50 '
         'gigaohms; the smeared carrier falls from insertion 8 and drops below the 1 gigaohm limit at insertion 15.')
    return verdict


LEAK_VOLUME = 60e-6            # m3, syringe ballast
OPERATING_DP = 200.0           # Pa, suction at the cell in normal use (filter plus tubing)


def b4_leak():
    rows = read('b4-leak-down.csv')
    fig, ax = figure(size=(10, 5.2))
    styles = [('gasket_A_insertion_1', TEAL, '-', 'gasket A, insertion 1'),
              ('gasket_A_insertion_20', TEAL, (0, (4, 2)), 'gasket A, insertion 20'),
              ('gasket_B_insertion_1', BLUE, '-', 'gasket B, insertion 1'),
              ('gasket_B_insertion_20', BLUE, (0, (4, 2)), 'gasket B, insertion 20'),
              ('gasket_C_insertion_1', RED, '-', 'gasket C (nicked)')]
    results = {}
    for label, color, ls, name in styles:
        sel = [r for r in rows if r['run'] == label]
        t = np.array([float(r['time_s']) for r in sel])
        p = np.array([float(r['gauge_pressure_pa']) for r in sel])
        p5, p65 = p[(t >= 4.5) & (t <= 5.5)].mean(), p[(t >= 64.5) & (t <= 65.5)].mean()
        loss = 1 - p65 / p5
        fit = (t >= 5) & (p > 100)
        tau = -1 / np.polyfit(t[fit], np.log(p[fit]), 1)[0]
        conductance = LEAK_VOLUME / (P_ATM * tau)
        leak_ml_min = conductance * OPERATING_DP * 6e7
        results[label] = (loss, tau, leak_ml_min)
        ax.plot(t, p, color=color, ls=ls, lw=1.8, label=f'{name}: falls {100 * loss:.0f} % in 60 s')
    print('B4 leak-down', {k: tuple(round(float(x), 3) for x in v) for k, v in results.items()})
    assert all(results[k][0] < 0.05 for k in results if 'gasket_C' not in k), results
    loss_c, tau_c, leak_c = results['gasket_C_insertion_1']
    assert loss_c > 0.9 and abs(tau_c - 12) < 1.0 and abs(leak_c - 0.59) < 0.06, results['gasket_C_insertion_1']
    ax.axvspan(5, 65, color=GRID, alpha=0.35)
    ax.text(35, 2180, 'timed window: 5 s to 65 s', color=MUTED, fontsize=10.5, ha='center', va='center')
    ax.text(21, 1250, f'nicked gasket: τ = {tau_c:.0f} s, so C = V/(P τ)\ngives {leak_c:.1f} mL/min of room air\n'
            f'at 200 Pa of suction', color=RED, fontsize=10.5, ha='left', va='center')
    ax.set(xlim=(0, 90), ylim=(0, 2300), xlabel='time after clamping the syringe (s)',
           ylabel='gauge pressure (Pa)', title='Leak-down with a 60 mL ballast')
    ax.grid(True, alpha=0.35)
    ax.legend(loc='lower right', bbox_to_anchor=(1.0, 0.07), fontsize=10)
    save(fig, 'b4-leak-down', 'Stage B4 leak-down records for three gaskets',
         'Synthetic gauge pressure against time for five leak-down runs with a 60 millilitre ballast, starting '
         'near 2 kilopascals. Gaskets A and B, each at insertion 1 and insertion 20, lose between 1 and 2 percent '
         'in the timed window from 5 to 65 seconds and pass. A nicked gasket C decays with a time constant of '
         'about 12 seconds, which corresponds to about 0.6 millilitres per minute of room air drawn in at 200 '
         'pascals of suction, and fails.')
    return results


# =============================================================== Stage B5
def plateau(t, y):
    return y[(t >= 100) & (t < 120)].mean() - y[t < -2].mean()


def b5_steps():
    rows = read('b5-step-responses.csv')
    fig, axes = figure(2, 2, size=(10.5, 7.0), sharex=True)
    names = [('ethanol', 'Ethanol'), ('isopropanol', 'Isopropanol'), ('acetone', 'Acetone'), ('co2', 'Carbon dioxide')]
    recov = {}
    for ax, (vapour, title) in zip(axes.ravel(), names):
        pl = {}
        for path, color, label in [('direct', MUTED, 'direct'), ('filter_bypass', TEAL, 'filter, dryer bypassed'),
                                   ('filter_dryer', ORANGE, 'filter and dryer')]:
            sel = [r for r in rows if r['vapour'] == vapour and r['path'] == path]
            t = np.array([float(r['time_s']) for r in sel])
            y = np.array([float(r['response_au']) for r in sel])
            pl[path] = plateau(t, y)
            ax.plot(t, y - y[t < -2].mean(), color=color, lw=1.5, label=label)
        recov[vapour] = (pl['filter_bypass'] / pl['direct'], pl['filter_dryer'] / pl['filter_bypass'])
        ax.axvspan(0, 120, color=GRID, alpha=0.3)
        top = pl['direct']
        ax.set(xlim=(-20, 300), ylim=(-0.08 * top, 1.42 * top), title=title)
        ax.text(292, 1.33 * top, f'filter {recov[vapour][0]:.2f}   dryer {recov[vapour][1]:.2f}', color=FG,
                fontsize=10.5, ha='right', va='center')
        ax.text(60, 1.18 * top, 'vapour on', color=MUTED, fontsize=10, ha='center', va='center')
        ax.grid(True, alpha=0.35)
    print('B5 recoveries (filter, dryer)', {k: (round(a, 3), round(b, 3)) for k, (a, b) in recov.items()})
    assert all(abs(recov[v][0] - 1) < 0.05 for v in recov), recov
    assert 0.35 < recov['ethanol'][1] < 0.47 and 0.68 < recov['isopropanol'][1] < 0.80, recov
    assert 0.95 < recov['acetone'][1] < 1.01 and 0.97 < recov['co2'][1] < 1.03, recov
    axes[1, 1].legend(loc='center right', fontsize=10)
    for ax in axes[1]:
        ax.set_xlabel('time (s)')
    for ax in axes[:, 0]:
        ax.set_ylabel('response (arbitrary units)')
    save(fig, 'b5-step-responses', 'Stage B5 step responses of four vapours on three paths',
         'Four panels of synthetic data, one for each vapour, showing the response to a 120 second exposure on '
         'three paths: direct to the cell, through the filter with the dryer bypassed, and through filter and '
         f'dryer. The filter changes nothing beyond a few percent. Through the dryer, ethanol reaches {recov["ethanol"][1]:.2f} '
         f'of its bypass plateau and isopropanol {recov["isopropanol"][1]:.2f}, both still rising when the exposure '
         f'ends and both followed by a long tail; acetone reaches {recov["acetone"][1]:.2f} but takes tens of '
         f'seconds; carbon dioxide is unchanged at {recov["co2"][1]:.2f}.')
    return recov


def b5_humidity():
    rows = read('b5-humidity.csv')
    t = np.array([float(r['time_min']) for r in rows]) / 60.0
    p_before = np.array([float(r['rh_before_percent']) for r in rows]) / 100 * p_sat(
        np.array([float(r['temp_before_c']) for r in rows]))
    temp_after = np.array([float(r['temp_after_c']) for r in rows])
    rh_after = np.array([float(r['rh_after_percent']) for r in rows])
    p_after = np.maximum(rh_after, 0.05) / 100 * p_sat(temp_after)
    dew_b, dew_a = dew_point(p_before), dew_point(p_after)
    smooth = np.convolve(dew_a, np.ones(9) / 9, mode='same')
    t_break = t[smooth > 12.0][0]
    n_total = P_ATM * 100e-6 / (R_GAS * (34.0 + 273.15))                        # mol/min
    removed = ((p_before - p_after) / P_ATM * n_total * 18.015)[t <= t_break].sum()   # g, one sample a minute
    print('B5 dryer: dew point after passes 12 C at', round(t_break, 2), 'h; water removed', round(removed, 2), 'g')
    assert abs(t_break - 7.5) < 0.2 and abs(removed - 1.46) < 0.05 and abs(removed / 8.0 - 0.18) < 0.01

    cond = read('b5-condensation.csv')
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    ax.plot(t, dew_b, color=ORANGE, lw=1.6, label='before the dryer')
    ax.plot(t, dew_a, color=TEAL, lw=1.6, label='after the dryer')
    ax.axhline(22, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    ax.text(0.15, 23.0, 'room and tubing: 22 °C', color=MUTED, fontsize=10.5, ha='left', va='bottom')
    ax.axvline(t_break, color=PURPLE, lw=1.4, ls=(0, (2, 3)))
    ax.text(t_break + 0.15, -8, f'gel spent:\n{removed:.1f} g water\nin {t_break:.1f} h', color=PURPLE,
            fontsize=10.5, ha='left', va='center')
    ax.set(xlim=(0, 10), ylim=(-30, 40), xlabel='time on simulated breath (h)', ylabel='dew point (°C)',
           title='The dryer works until it is full')
    ax.grid(True, alpha=0.35)
    ax.legend(loc='center left', fontsize=10)

    out = {}
    for inlet, color, label in [('warm', TEAL, 'inlet and filter at 37 °C'), ('cold', RED, 'inlet and filter at 22 °C')]:
        sel = [r for r in cond if r['inlet'] == inlet]
        tc = np.array([float(r['time_s']) for r in sel])
        y = np.array([float(r['response_au']) for r in sel])
        y = y - y[tc < -2].mean()
        rh = np.mean([float(r['rh_at_filter_percent']) for r in sel])
        temp = np.mean([float(r['temp_at_filter_c']) for r in sel])
        out[inlet] = (plateau(tc, y), rh / 100 * p_sat(temp), tc, y)
        bx.plot(tc, y, color=color, lw=1.5, label=f'{label}: {rh:.0f} % at the filter')
    tc, y = out['cold'][2], out['cold'][3]
    tail = (tc >= 130) & (tc <= 400) & (y > 3)
    tau = -1 / np.polyfit(tc[tail], np.log(y[tail]), 1)[0]
    liquid_ul = tau * (100 / 60) / (1.9 * R_GAS * 298.15) * 1e3
    lost = 1 - out['cold'][1] / out['warm'][1]
    print('B5 condensation: cold/warm plateau', round(out['cold'][0] / out['warm'][0], 3), 'tail tau', round(tau, 1),
          's -> condensate', round(liquid_ul, 1), 'uL; water lost', round(lost, 3))
    assert abs(out['cold'][0] / out['warm'][0] - 0.5) < 0.05 and abs(tau - 141) < 8 and abs(liquid_ul - 50) < 3
    assert abs(lost - 0.45) < 0.01
    bx.axvspan(0, 120, color=GRID, alpha=0.3)
    bx.text(250, 62, f'tail: τ = {tau:.0f} s, as if\n{liquid_ul:.0f} µL of water\nheld the ethanol', color=RED,
            fontsize=10.5, ha='left', va='center')
    bx.set(xlim=(-20, 420), ylim=(-8, 135), xlabel='time (s)', ylabel='response (arbitrary units)',
           title='Ethanol in simulated breath')
    bx.grid(True, alpha=0.35)
    bx.legend(loc='upper right', fontsize=10)
    save(fig, 'b5-humidity-and-condensation', 'Stage B5 dryer breakthrough and one case of condensation',
         'Two panels of synthetic data. Left: dew point before and after the dryer during ten hours on simulated '
         'breath. Before the dryer it stays near 32 degrees Celsius. After the dryer it stays near minus 20 '
         f'degrees for about six hours, then climbs, passing 12 degrees after {t_break:.1f} hours, by which time '
         f'the gel has taken up {removed:.1f} grams of water, and levelling at the room temperature of 22 degrees. '
         'Right: the response to 120 seconds of ethanol in simulated breath with the dryer bypassed. With the '
         'inlet and filter at 37 degrees the humidity at the filter is 76 percent and the response is a clean '
         'step. With them at 22 degrees the humidity reads 100 percent, the response reaches only half the '
         f'height, and it decays with a time constant of {tau:.0f} seconds, as if {liquid_ul:.0f} microlitres '
         'of condensed water were holding the ethanol.')
    return t_break, removed, tau, liquid_ul


if __name__ == '__main__':
    gas_path()
    mixing_volume()
    flow_cell()
    dew_point_map()
    dryer_retention()
    simulated_breath()
    storage_loss()
    contact_and_leakage()
    leakage_current()
    film_tilt()
    b4_contacts()
    b4_leak()
    b5_steps()
    b5_humidity()
