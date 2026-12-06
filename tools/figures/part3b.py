"""Figures for Modules 10 and 11 and build stages B6 and B7.

    python3 tools/figures/part3b.py

The stage figures are drawn from the synthetic datasets written by tools/datasets/b6_b7.py. Every number
quoted on the four pages is recomputed here and checked with an assert.
"""
import csv
import numpy as np
from scipy import stats
from style import (figure, diagram, box, arrow, save, DATA, Rectangle,
                   BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED)

BUILD = DATA / 'build'
K_B, Q_E, T_ROOM = 1.380649e-23, 1.602176634e-19, 298.15


def read(name):
    with (BUILD / name).open() as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith('#')))


def column(rows, key, kind=float):
    return np.array([kind(r[key]) for r in rows])


# ================================================================ Module 10
E_N, C_CELL = 20e-9, 0.5e-6           # amplifier voltage noise (V/sqrt Hz) and an illustrative cell capacitance (F)
SPAN, BITS = 2.5, 16                  # converter span (V) and resolution
LSB = SPAN / 2 ** BITS


def thermal(r_f, b):
    return np.sqrt(4 * K_B * T_ROOM * b / r_f)


def shot(current, b):
    return np.sqrt(2 * Q_E * current * b)


def voltage_noise(b, e_n=E_N, c=C_CELL):
    """Amplifier voltage noise acting on a capacitive cell, integrated from 0 to b."""
    return e_n * 2 * np.pi * c * np.sqrt(b ** 3 / 3)


def quantisation(r_f):
    return LSB / r_f / np.sqrt(12)


def potentiostat_blocks():
    fig, ax = diagram('A potentiostat is two amplifiers around a cell', size=(10.5, 5.9), xlim=(0, 10.5), ylim=(0, 6))
    h = 0.95
    # top row: set potential -> control amplifier -> counter electrode
    box(ax, 0.2, 4.35, 1.75, h, 'Set potential\n(from the\nmicrocontroller)', PURPLE, fontsize=10.5)
    box(ax, 2.85, 4.35, 2.0, h, 'Control amplifier:\ndrives CE until\nRE − WE = set value', TEAL, fontsize=10.5)
    arrow(ax, (1.99, 4.82), (2.81, 4.82), color=PURPLE)
    # the cell
    ax.add_patch(Rectangle((6.6, 1.55), 3.05, 3.9, facecolor='#13232b', edgecolor=ORANGE, lw=1.7))
    ax.text(8.12, 5.63, 'Cell: ionic-liquid film', ha='center', color=ORANGE, fontsize=11)
    for y, name, role in [(4.82, 'CE', 'counter electrode:\ncarries the current'),
                          (3.5, 'RE', 'reference electrode:\nsensed, no current'),
                          (2.1, 'WE', 'working electrode:\nwhere the vapour reacts')]:
        ax.add_patch(Rectangle((6.6, y - 0.2), 0.5, 0.4, facecolor=ORANGE, edgecolor='none'))
        ax.text(6.85, y, name, ha='center', va='center', color=BG, fontsize=10.5, fontweight='bold')
        ax.text(7.22, y, role, ha='left', va='center', color=FG, fontsize=10)
    arrow(ax, (4.89, 4.82), (6.56, 4.82), color=TEAL, label='current', fontsize=10.5)
    # reference feedback
    ax.plot([6.56, 3.85], [3.5, 3.5], color=BLUE, lw=1.8)
    arrow(ax, (3.85, 3.5), (3.85, 4.31), color=BLUE)
    ax.text(5.2, 3.64, 'sensed potential', ha='center', color=BLUE, fontsize=10.5)
    ax.text(5.2, 3.18, 'input draws picoamps or less', ha='center', color=MUTED, fontsize=10)
    # bottom row: working electrode -> transimpedance amplifier -> filter -> converter -> microcontroller
    ax.plot([6.56, 6.2], [2.1, 2.1], color=TEAL, lw=1.8)
    ax.plot([6.2, 6.2], [2.1, 1.05], color=TEAL, lw=1.8)
    arrow(ax, (6.2, 1.05), (5.94, 1.05), color=TEAL)
    ax.text(6.08, 1.62, 'cell current $i$', ha='right', color=TEAL, fontsize=10.5)
    box(ax, 3.9, 0.55, 2.0, h, 'Transimpedance\namplifier:\n$V = V_{mid} - i\\,R_f$', TEAL, fontsize=10.5)
    box(ax, 2.35, 0.55, 1.15, h, 'Low-pass\nfilter', BLUE, fontsize=10.5)
    box(ax, 0.2, 0.55, 1.75, h, 'Converter, then\nmicrocontroller:\ntime, range, flags', PURPLE, fontsize=10.5)
    arrow(ax, (3.86, 1.02), (3.54, 1.02), color=TEAL)
    arrow(ax, (2.31, 1.02), (1.99, 1.02), color=BLUE)
    arrow(ax, (1.07, 1.54), (1.07, 4.31), color=PURPLE)
    ax.text(1.2, 2.9, 'sets potential\nand range', ha='left', va='center', color=PURPLE, fontsize=10)
    ax.text(4.9, 0.2, 'feedback resistor $R_f$ sets the range', ha='center', color=MUTED, fontsize=10)
    ax.text(4.0, 2.5, 'Two-terminal chip: RE and CE\nshare one comb, so the set value\nspans both interfaces.',
            ha='center', va='center', color=MUTED, fontsize=10)
    save(fig, 'm10-potentiostat-blocks', 'Block diagram of a potentiostat',
         'Block diagram. The microcontroller sets a potential. A control amplifier drives the counter electrode '
         'of the cell until the reference electrode, which is sensed without drawing current, sits at the set '
         'value relative to the working electrode. The cell current leaves the working electrode into a '
         'transimpedance amplifier whose output is the mid-supply voltage minus current times the feedback '
         'resistor. A low-pass filter and a converter follow, and the microcontroller adds time, range and '
         'fault flags. On a two-terminal chip the reference and counter electrodes share one comb, so the set '
         'value spans both interfaces.')


def noise_budget():
    # the worked table on the page: 1 megohm range, 5 Hz bandwidth, 100 nA signal
    b = 5.0
    table = {'thermal': thermal(1e6, b), 'shot': shot(100e-9, b), 'voltage': voltage_noise(b),
             'quantisation': quantisation(1e6)}
    print('noise at 5 Hz on 1 Mohm (pA):', {k: round(v * 1e12, 3) for k, v in table.items()})
    assert abs(table['thermal'] * 1e12 - 0.287) < 0.002
    assert abs(table['shot'] * 1e12 - 0.400) < 0.002
    assert abs(table['voltage'] * 1e12 - 0.406) < 0.002
    assert abs(table['quantisation'] * 1e12 - 11.0) < 0.05
    analogue = np.sqrt(table['thermal'] ** 2 + table['shot'] ** 2 + table['voltage'] ** 2)
    assert abs(analogue * 1e12 - 0.64) < 0.01, analogue
    assert abs(LSB * 1e6 - 38.15) < 0.01
    for r_f, full_scale, code, therm in [(1e4, 100e-6, 3.81e-9, 2.87e-12), (1e6, 1e-6, 38.1e-12, 0.287e-12),
                                         (1e8, 10e-9, 0.381e-12, 0.0287e-12)]:
        assert abs(1.0 / r_f / full_scale - 1) < 1e-9
        assert abs(LSB / r_f / code - 1) < 0.002 and abs(thermal(r_f, b) / therm - 1) < 0.003
    assert abs(1.0 / 10e9 * 1e12 - 100) < 1e-6                        # 1 V across 10 gigohm, pA
    assert abs(1.25 / 1e9 * 1e9 - 1.25) < 1e-9                        # 1.25 V across 1 gigohm, nA
    mains = 2 * np.pi * 50 * 0.1e-12 * 230
    assert abs(mains * 1e9 - 7.23) < 0.01, mains
    assert abs(3.81e-9 / (26.92e-6 / 21) - 0.00297) < 0.0001          # one code on the 100 uA range, % oxygen
    assert abs(shot(27e-6, b) * 1e12 - 6.58) < 0.01

    bw = np.logspace(-1, 3, 200)
    fig, axes = figure(1, 2, size=(10.5, 5.2), sharey=False)
    cases = [(axes[0], 1e4, 27e-6, '100 µA range ($R_f$ = 10 kΩ),\n27 µA of oxygen current', 'pA', 1e12),
             (axes[1], 1e8, 1e-9, '10 nA range ($R_f$ = 100 MΩ),\n1 nA signal', 'pA', 1e12)]
    for ax, r_f, signal, title, unit, scale in cases:
        parts = [('feedback resistor (thermal)', thermal(r_f, bw), BLUE, '-'),
                 ('shot noise of the signal', shot(signal, bw), PURPLE, '-'),
                 ('amplifier voltage noise on 0.5 µF', voltage_noise(bw), ORANGE, '-'),
                 ('converter step, 16 bit', np.full_like(bw, quantisation(r_f)), RED, '-')]
        total = np.sqrt(sum(p[1] ** 2 for p in parts))
        for label, y, color, ls in parts:
            ax.loglog(bw, y * scale, color=color, lw=1.8, ls=ls, label=label)
        ax.loglog(bw, total * scale, color=FG, lw=2.8, label='total')
        ax.axvline(5, color=MUTED, lw=1.3, ls=(0, (5, 3)))
        ax.set(xlabel='measurement bandwidth (Hz)', ylabel=f'rms current noise ({unit})', xlim=(0.1, 1000), title=title)
        ax.title.set_fontsize(12.5)
        ax.grid(True, which='major', alpha=0.4)
    axes[0].set_ylim(0.1, 3e4)
    axes[1].set_ylim(1e-3, 3e3)
    axes[0].text(5.8, 0.14, 'build: 5 Hz', color=MUTED, fontsize=10, ha='left', va='bottom')
    axes[1].text(5.8, 1.4e-3, 'build: 5 Hz', color=MUTED, fontsize=10, ha='left', va='bottom')
    axes[1].legend(loc='upper left', fontsize=9.5)
    left5 = np.sqrt(thermal(1e4, 5) ** 2 + shot(27e-6, 5) ** 2 + voltage_noise(5) ** 2 + quantisation(1e4) ** 2)
    right5 = np.sqrt(thermal(1e8, 5) ** 2 + shot(1e-9, 5) ** 2 + voltage_noise(5) ** 2 + quantisation(1e8) ** 2)
    print('totals at 5 Hz: 100 uA range', left5, '10 nA range', right5)
    assert abs(left5 * 1e9 - 1.10) < 0.01 and abs(right5 * 1e12 - 0.42) < 0.01
    save(fig, 'm10-noise-budget', 'Noise budget against measurement bandwidth on two current ranges',
         'Two log-log panels of calculated rms current noise against measurement bandwidth from 0.1 to 1000 '
         'hertz at 25 degrees Celsius, for a 16-bit converter spanning 2.5 volts, an amplifier with 20 nanovolts '
         'per root hertz of voltage noise and an illustrative cell capacitance of 0.5 microfarad. Left, the '
         '100 microampere range with 27 microamperes of oxygen current: the converter step, 1.1 nanoamperes '
         'rms, is far above thermal and shot noise at every bandwidth below about 100 hertz. Right, the 10 '
         'nanoampere range with a 1 nanoampere signal: thermal and shot noise are tens of femtoamperes, the '
         'converter step is 0.11 picoampere, and amplifier voltage noise acting on the cell capacitance rises '
         'as bandwidth to the power 1.5 and dominates above about 2 hertz. At the 5 hertz bandwidth of the '
         'build the totals are 1.1 nanoamperes and 0.42 picoampere.')


def aliasing():
    f_mains, rate, window = 49.98, 10.0, 0.1
    alias = abs(f_mains - round(f_mains / rate) * rate)
    assert abs(alias - 0.02) < 1e-9
    t = np.arange(0, 120, 1 / rate)
    point = np.sin(2 * np.pi * f_mains * t)
    # mean of the sine over each 0.1 s window
    averaged = (np.cos(2 * np.pi * f_mains * t) - np.cos(2 * np.pi * f_mains * (t + window))) / (2 * np.pi * f_mains * window)
    gain = abs(np.sin(np.pi * f_mains * window) / (np.pi * f_mains * window))
    print('alias (Hz)', alias, 'gain of 0.1 s average at 49.98 Hz', gain)
    assert gain < 5e-4 and np.abs(averaged).max() < 5e-4 and abs(np.abs(point).max() - 1) < 0.01

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9), gridspec_kw={'width_ratios': [1.25, 1]})
    ax.axhspan(-1, 1, color=GRID, alpha=0.55, lw=0)
    ax.text(60, 1.08, '49.98 Hz pickup: about 6,000 cycles fill this band', color=MUTED, fontsize=10, ha='center', va='bottom')
    ax.plot(t, point, '.', color=RED, ms=3.5, label='one instantaneous sample every 0.1 s')
    ax.plot(t, averaged, color=TEAL, lw=2.2, label='mean over each 0.1 s')
    ax.set(xlabel='time (s)', ylabel='pickup (relative to its amplitude)', xlim=(0, 120), ylim=(-1.25, 1.75),
           title='Point sampling turns mains into "drift"')
    ax.legend(loc='upper right', fontsize=10)
    ax.grid(True, axis='x', alpha=0.3)
    f = np.linspace(0.01, 70, 3000)
    resp = np.abs(np.sin(np.pi * f * window) / (np.pi * f * window))
    bx.semilogy(f, np.maximum(resp, 1e-4), color=TEAL, lw=2.0)
    for fm, side, shift in ((50, 'right', -1.2), (60, 'left', 1.2)):
        bx.axvline(fm, color=RED, lw=1.3, ls=(0, (5, 3)))
        bx.text(fm + shift, 1.25, f'{fm} Hz', color=RED, fontsize=10.5, ha=side, va='bottom')
    bx.set(xlabel='frequency (Hz)', ylabel='gain of a 0.1 s average', xlim=(0, 70), ylim=(1e-3, 3),
           title='A 0.1 s average has nulls there')
    bx.grid(True, which='major', alpha=0.4)
    save(fig, 'm10-aliasing', 'Aliasing of mains pickup and its removal by averaging over 0.1 second',
         'Two calculated panels. Left: a 49.98 hertz interference sampled instantaneously ten times a second '
         'appears as a 0.02 hertz wave of the full pickup amplitude, one cycle every 50 seconds, which looks '
         'like sensor drift; the mean over each 0.1 second window is smaller than 0.0005 of the amplitude. '
         'Right: the gain of a 0.1 second average against frequency falls to zero at every multiple of 10 '
         'hertz, including 50 and 60 hertz.')


# ================================================================ Module 11
def detection_limit_construction():
    z = stats.norm.ppf(0.95)
    lc, ld = z, 2 * z
    assert abs(lc - 1.645) < 0.001 and abs(ld - 3.29) < 0.001
    assert abs(stats.norm.sf(3) - 0.00135) < 1e-5
    assert abs((3 + z) - 4.645) < 0.001
    x = np.linspace(-3.6, 7.4, 800)
    blank, low = stats.norm.pdf(x), stats.norm.pdf(x - ld)
    fig, ax = figure(size=(10.5, 5.0))
    ax.plot(x, blank, color=MUTED, lw=2.4)
    ax.plot(x, low, color=TEAL, lw=2.4)
    ax.fill_between(x, blank, where=x >= lc, color=RED, alpha=0.75, lw=0)
    ax.fill_between(x, low, where=x <= lc, color=ORANGE, alpha=0.75, lw=0)
    ax.axvline(lc, color=FG, lw=1.6, ls=(0, (5, 3)))
    ax.plot([ld, ld], [0, 0.399], color=TEAL, lw=1.2, ls=(0, (2, 3)))
    ax.plot([0, 0], [0, 0.399], color=MUTED, lw=1.2, ls=(0, (2, 3)))
    ax.text(0, 0.425, 'blanks', color=MUTED, fontsize=12, ha='center')
    ax.text(ld, 0.425, 'samples at the detection limit', color=TEAL, fontsize=12, ha='center')
    ax.text(lc - 0.12, 0.485, 'critical value $L_C$ = 1.645 σ$_0$', color=FG, fontsize=11.5, ha='right')
    ax.text(lc + 0.12, 0.485, 'above it, report "detected"', color=MUTED, fontsize=10.5, ha='left')
    ax.annotate('α = 5 % of blanks\ncalled "detected"', xy=(1.95, 0.035), xytext=(2.75, 0.2), color=RED, fontsize=10.5,
                ha='left', va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.2))
    ax.annotate('β = 5 % of real\nsamples missed', xy=(1.35, 0.035), xytext=(0.55, 0.2), color=ORANGE, fontsize=10.5,
                ha='right', va='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.2))
    ax.text(7.3, 0.3, 'detection limit\n$L_D$ = 3.29 σ$_0$\n\nA sample at $L_C$\nitself is detected\nonly half the time.',
            color=MUTED, fontsize=10.5, ha='right', va='center')
    ax.set(xlabel='net reading, in units of the blank standard deviation σ$_0$', ylabel='probability density',
           xlim=(-3.6, 7.4), ylim=(0, 0.53), xticks=[-2, 0, lc, ld, 5], title='Two error rates define the detection limit')
    ax.set_xticklabels(['−2', '0', '1.645', '3.29', '5'])
    ax.grid(True, axis='y', alpha=0.3)
    save(fig, 'm11-detection-limit', "Currie's construction of the critical value and the detection limit",
         'Two normal curves of equal width on an axis of net reading in units of the blank standard deviation. '
         'The blank curve is centred on zero; the curve for samples at the detection limit is centred on 3.29. '
         'A dashed line at 1.645 marks the critical value. The 5 percent of the blank curve to its right are '
         'false positives, alpha; the 5 percent of the sample curve to its left are false negatives, beta. A '
         'sample whose true level equals the critical value would be detected half the time.')


def paired(rows, zero, sample, sign):
    return sign * (column(rows, sample) - column(rows, zero))


def element(name, conc_key, zero, sample, sign):
    """Day-1 detection limit and calibration, and the day-2 check, for one element of b7."""
    rows = read(name)
    day = column(rows, 'day', int)
    kind = np.array([r['kind'] for r in rows])
    conc = column(rows, conc_key)
    y = paired(rows, zero, sample, sign)
    sel = lambda d, k: (day == d) & (kind == k)
    blank = y[sel(1, 'blank')]
    n = blank.size
    t95 = stats.t.ppf(0.95, n - 1)
    s0 = blank.std(ddof=1)
    y_c = blank.mean() + t95 * s0 * np.sqrt(1 + 1 / n)
    fit = stats.linregress(conc[sel(1, 'cal')], y[sel(1, 'cal')])
    resid = y[sel(1, 'cal')] - (fit.intercept + fit.slope * conc[sel(1, 'cal')])
    s_y = np.sqrt((resid ** 2).sum() / (resid.size - 2))
    c_c = (y_c - blank.mean()) / fit.slope
    trend_p = stats.linregress(column(rows, 'run')[sel(1, 'blank')], blank).pvalue
    assert trend_p > 0.05, trend_p                                            # blanks show no trend with run order
    assert abs(fit.intercept - blank.mean()) < 2 * fit.intercept_stderr      # intercept agrees with the blanks
    assert 0.6 < y[sel(1, 'low')].std(ddof=1) / s0 < 1.5                      # scatter near the limit matches the blanks
    out = dict(rows=rows, day=day, kind=kind, conc=conc, y=y, sel=sel, n=n, t95=t95, s0=s0, y_c=y_c, fit=fit,
               s_y=s_y, resid=resid, blank_mean=blank.mean(), c_c=c_c, c_d=2 * c_c,
               blank1=int((blank > y_c).sum()), low1=int((y[sel(1, 'low')] > y_c).sum()),
               blank2=int((y[sel(2, 'blank')] > y_c).sum()),
               low2=int((y[sel(2, 'low')] > y_c).sum()),
               check=(y[sel(2, 'check')] - fit.intercept) / fit.slope, check_nominal=conc[sel(2, 'check')][0],
               zero=column(rows, zero), sample=column(rows, sample))
    return out


def oxygen():
    o = element('b7-oxygen.csv', 'oxygen_percent', 'zero_ua', 'sample_ua', +1)
    print('oxygen: s0', o['s0'], 'y_c', o['y_c'], 'c_c', o['c_c'], 'c_d', o['c_d'], 'slope', o['fit'].slope,
          'intercept', o['fit'].intercept, o['fit'].intercept_stderr, 'r2', o['fit'].rvalue ** 2, 's_y', o['s_y'],
          'day1 low', o['low1'], 'day2', o['blank2'], o['low2'], 'check', o['check'])
    assert o['n'] == 20 and abs(o['t95'] - 1.729) < 0.001
    assert abs(o['s0'] - 0.044) < 0.001 and abs(o['y_c'] - 0.077) < 0.001
    assert abs(o['fit'].slope - 1.279) < 0.001 and o['fit'].rvalue ** 2 > 0.9999
    assert abs(o['c_c'] - 0.061) < 0.001 and abs(o['c_d'] - 0.122) < 0.001
    assert (o['blank1'], o['low1'], o['blank2'], o['low2']) == (1, 19, 1, 10)
    assert abs(o['check'].mean() - 9.38) < 0.01 and o['check_nominal'] == 10.0
    return o


def ethanol():
    e = element('b7-ethanol.csv', 'ethanol_ppm', 'r_zero_ohm', 'r_sample_ohm', -1)
    print('ethanol: s0', e['s0'], 'y_c', e['y_c'], 'c_c', e['c_c'], 'c_d', e['c_d'], 'slope', e['fit'].slope,
          'r2', e['fit'].rvalue ** 2, 's_y', e['s_y'], 'day1 low', e['low1'], 'day2', e['blank2'], e['low2'],
          'check', e['check'], e['check_nominal'])
    assert abs(e['s0'] * 1e3 - 5.2) < 0.05 and abs(e['y_c'] * 1e3 - 10.3) < 0.1
    assert abs(e['fit'].slope * 1e6 - 89) < 1
    assert abs(e['c_c'] - 103) < 3 and abs(e['c_d'] - 207) < 3
    assert (e['blank1'], e['low1'], e['blank2'], e['low2']) == (1, 19, 0, 9)
    assert abs(e['check'].min() - 1640) < 5 and abs(e['check'].max() - 1820) < 5
    assert abs(e['check_nominal'] - 1779) < 1 and abs(e['check'].mean() / e['check_nominal'] - 0.973) < 0.002
    return e


def oxygen_budget(o, level=10.0):
    """Standard uncertainty of one oxygen reading near `level` percent, term by term (in % oxygen)."""
    sel, conc, fit = o['sel'], o['conc'], o['fit']
    c = conc[sel(1, 'cal')]
    scc = ((c - c.mean()) ** 2).sum()
    rep = o['s_y'] / fit.slope
    line = o['s_y'] / fit.slope * np.sqrt(1 / c.size + (level - c.mean()) ** 2 / scc)
    x = level / 21.0                                  # dry air taken as 21 % oxygen, as in stage B3
    ref = (1 - x) * np.sqrt(2) * 0.02 * level
    drift = abs(1 - o['check'].mean() / o['check_nominal']) / np.sqrt(3) * level
    day1 = np.sqrt(rep ** 2 + line ** 2 + ref ** 2)
    full = np.sqrt(day1 ** 2 + drift ** 2)
    return dict(rep=rep, line=line, ref=ref, drift=drift, day1=day1, full=full, scc=scc, cbar=c.mean())


def calibration_band():
    o = oxygen()
    sel, conc, y, fit = o['sel'], o['conc'], o['y'], o['fit']
    c, yc = conc[sel(1, 'cal')], y[sel(1, 'cal')]
    n = c.size
    budget = oxygen_budget(o)
    print('oxygen budget at 10 %:', {k: round(float(v), 4) for k, v in budget.items()})
    assert n == 15 and abs(budget['cbar'] - 10.4) < 1e-9 and abs(budget['scc'] - 753.6) < 1e-6
    assert abs(budget['rep'] - 0.048) < 0.001 and abs(budget['line'] - 0.012) < 0.001
    assert abs(budget['ref'] - 0.148) < 0.001 and abs(budget['drift'] - 0.36) < 0.005
    assert abs(budget['day1'] - 0.156) < 0.002 and abs(budget['full'] - 0.39) < 0.005
    assert abs((1 - 5 / 21) * np.sqrt(2) * 2 - 2.2) < 0.05        # blend uncertainty at 5 % oxygen, percent
    t975 = stats.t.ppf(0.975, n - 2)
    grid = np.linspace(0, 22, 200)
    half_line = t975 * o['s_y'] * np.sqrt(1 / n + (grid - c.mean()) ** 2 / budget['scc'])
    half_new = t975 * o['s_y'] * np.sqrt(1 + 1 / n + (grid - c.mean()) ** 2 / budget['scc'])
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    ax.plot(c, yc, 'o', color=FG, ms=7)
    ax.plot(grid, fit.intercept + fit.slope * grid, color=TEAL, lw=2)
    ax.set(xlabel='oxygen (% by volume)', ylabel='net reading (µA)', xlim=(0, 22), ylim=(0, 29),
           title='The line looks perfect')
    ax.grid(True, alpha=0.35)
    ax.text(1.0, 27.2, f'slope {fit.slope:.3f} µA per %\nintercept {fit.intercept:.2f} ± {fit.intercept_stderr:.2f} µA\n'
            f'R² = {fit.rvalue ** 2:.5f}', color=MUTED, fontsize=10.5, ha='left', va='top')
    bx.fill_between(grid, -half_new, half_new, color=GRID, alpha=0.7, lw=0, label='95 % band for one new reading')
    bx.fill_between(grid, -half_line, half_line, color=TEAL, alpha=0.45, lw=0, label='95 % confidence band of the line')
    bx.axhline(0, color=TEAL, lw=1.4)
    bx.plot(c, o['resid'], 'o', color=FG, ms=7)
    bx.set(xlabel='oxygen (% by volume)', ylabel='residual (µA)', xlim=(0, 22), ylim=(-0.24, 0.3),
           title='The residuals say more')
    bx.grid(True, alpha=0.35)
    bx.legend(loc='upper left', fontsize=10)
    save(fig, 'm11-calibration-band', 'Oxygen calibration line and its residuals with confidence bands',
         'Two panels of synthetic data from stage B7. Left: fifteen net readings at 1, 5, 10, 15 and 21 percent '
         f'oxygen fall on a straight line of slope {fit.slope:.3f} microamperes per percent with R squared of '
         f'{fit.rvalue ** 2:.5f}. Right: the residuals of the same fit, a few hundredths of a microampere at low '
         'levels and up to about 0.15 microampere at 15 and 21 percent, with the 95 percent confidence band '
         'of the line, narrowest at the mean level, and the wider 95 percent band for one new reading.')
    return o, budget


def two_concentration_fallacy():
    sigma, low, n = 60.0, 50.0, 30
    z = stats.norm.ppf(0.95)
    l_c, l_d = z * sigma, 2 * z * sigma
    p_single = stats.norm.sf((l_c - low) / sigma)
    print('L_C', l_c, 'L_D', l_d, 'P(single reading at 50 ppm > L_C)', p_single)
    assert abs(l_c - 99) < 0.5 and abs(l_d - 197) < 0.5 and abs(p_single - 0.21) < 0.005
    rng = np.random.default_rng(111)
    blank = rng.normal(0, sigma, n)
    sample = rng.normal(low, sigma, n)
    test = stats.ttest_ind(sample, blank)
    above = int((sample > l_c).sum())
    false_pos = int((blank > l_c).sum())
    print('t', test.statistic, 'p', test.pvalue, 'above L_C', above, 'blank above', false_pos)
    assert test.pvalue < 0.01 and above == 6, (test.pvalue, above)

    def smallest_significant(k):
        return stats.t.ppf(0.975, 2 * k - 2) * sigma * np.sqrt(2 / k)
    for k, expect in [(3, 136), (10, 56), (30, 31), (100, 17)]:
        assert abs(smallest_significant(k) - expect) < 1, (k, smallest_significant(k))

    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0))
    for x0, vals, color in [(0, blank, MUTED), (1, sample, TEAL)]:
        jitter = rng.uniform(-0.16, 0.16, n)
        ax.plot(x0 + jitter, vals, 'o', color=color, ms=5.5, alpha=0.85)
        m, se = vals.mean(), vals.std(ddof=1) / np.sqrt(n)
        ax.errorbar(x0 + 0.33, m, yerr=se, fmt='s', color=FG, ms=7, capsize=5, elinewidth=1.8)
    ax.text(1.38, sample.mean(), 'mean ±\nstandard\nerror', color=FG, fontsize=9.5, ha='left', va='center')
    ax.axhline(l_c, color=RED, lw=1.6, ls=(0, (5, 3)))
    ax.text(-0.42, l_c + 6, f'critical value {l_c:.0f} ppm', color=RED, fontsize=10.5, ha='left', va='bottom')
    ax.set(xlim=(-0.45, 1.75), ylim=(-170, 250), xticks=[0, 1], ylabel='reading (ppm)',
           title=f't-test: p = {test.pvalue:.4f}. Detected: {above} of {n}')
    ax.set_xticklabels([f'{n} blanks', f'{n} readings at {low:.0f} ppm'])
    ax.grid(True, axis='y', alpha=0.35)
    ks = np.arange(3, 301)
    bx.loglog(ks, [smallest_significant(k) for k in ks], color=TEAL, lw=2.4)
    bx.axhline(l_d, color=FG, lw=1.6, ls=(0, (5, 3)))
    bx.text(290, l_d * 1.08, f'detection limit {l_d:.0f} ppm: fixed by the sensor', color=FG, fontsize=10.5, ha='right', va='bottom')
    bx.text(12, 12.5, 'smallest level a t-test\ncalls "significant":\nfixed by your patience', color=TEAL, fontsize=10.5,
            ha='left', va='center')
    bx.plot([n], [smallest_significant(n)], 'o', color=ORANGE, ms=8)
    bx.text(n * 1.15, smallest_significant(n) * 1.1, f'n = {n}: {smallest_significant(n):.0f} ppm', color=ORANGE, fontsize=10.5,
            ha='left', va='bottom')
    bx.set(xlabel='readings at each level, n', ylabel='concentration (ppm)', xlim=(3, 300), ylim=(6, 400),
           title='More replicates, lower "limit"')
    bx.set_xticks([3, 10, 30, 100, 300], labels=['3', '10', '30', '100', '300'])
    bx.set_yticks([10, 30, 100, 300], labels=['10', '30', '100', '300'])
    bx.grid(True, which='major', alpha=0.4)
    save(fig, 'm11-two-concentration-fallacy', 'Why a t-test between two concentrations is not a detection limit',
         'Two panels of synthetic data for a sensor whose single readings scatter by 60 parts per million, so '
         f'that the critical value is {l_c:.0f} and the detection limit {l_d:.0f} parts per million. Left: thirty '
         'blank readings and thirty readings at 50 parts per million overlap almost completely, yet their means '
         f'differ with a t-test p value of {test.pvalue:.4f}; only {above} of the thirty readings at 50 parts per '
         'million exceed the critical value. Right: the smallest level that a two-sample t-test calls '
         'significant falls as one over the square root of the number of readings, from 136 parts per million '
         'with three readings per level to 17 with one hundred, while the detection limit stays where it is.')


# ================================================================ Stage B6
SAT, BROWNOUT, GAP, HEATER, RESET = 1, 2, 4, 8, 16


def load_log(name):
    rows = read(name)
    d = {k: column(rows, k) for k in ('host_time_s', 'uptime_ms', 'current_ua', 'range_ua', 'supply_v', 'film_temp_c')}
    d.update({k: column(rows, k, int) for k in ('boot', 'sample', 'flag_bits')})
    return d


def audit(d):
    """Find faults from the data alone, then compare with the flags."""
    same_boot = np.diff(d['boot']) == 0
    step_n, step_ms = np.diff(d['sample']), np.diff(d['uptime_ms'])
    stalls = np.where(same_boot & (np.abs(step_ms - step_n * 100) > 5))[0] + 1
    lost = np.where(same_boot & (step_n != 100))[0] + 1
    clipped = np.abs(d['current_ua']) >= 0.95 * d['range_ua']
    low = d['supply_v'] < 3.30
    first = d['boot'] == 1
    slope = np.polyfit(d['uptime_ms'][first] / 1000, d['host_time_s'][first] - d['uptime_ms'][first] / 1000, 1)[0]
    return dict(stalls=stalls, lost=lost, clipped=clipped, low=low, drift_ppm=-slope * 1e6,
                stall_flagged=[bool(d['flag_bits'][i] & GAP) for i in stalls],
                clipped_flagged=int(((d['flag_bits'] & SAT) > 0)[clipped].sum()),
                low_flagged=int(((d['flag_bits'] & BROWNOUT) > 0)[low].sum()),
                resets=np.where((d['flag_bits'] & RESET) > 0)[0])


def log_overview():
    d, good = load_log('b6-log-run1.csv'), load_log('b6-log-run2.csv')
    a, b = audit(d), audit(good)
    hours = d['host_time_s'] / 3600
    i_stall = a['stalls'][0]
    stall_s = (d['uptime_ms'][i_stall] - d['uptime_ms'][i_stall - 1]) / 1000 - 10
    clipped_min = a['clipped'].sum() * 10 / 60
    print('run 1: records', d['sample'].size, 'stall at h', hours[i_stall], 'length s', stall_s, 'flagged', a['stall_flagged'],
          '| clipped records', a['clipped'].sum(), 'flagged', a['clipped_flagged'], f'({clipped_min:.1f} min)',
          '| low supply', a['low'].sum(), 'flagged', a['low_flagged'], '| reset at h', hours[a['resets']],
          '| drift ppm', a['drift_ppm'], '| end supply', d['supply_v'][-1], '| min supply', d['supply_v'].min())
    print('run 2: records', good['sample'].size, 'stalls', b['stalls'].size, 'clipped', b['clipped'].sum(), 'low', b['low'].sum(),
          'resets', b['resets'].size, 'drift ppm', b['drift_ppm'], 'max current', np.abs(good['current_ua']).max(),
          'end supply', good['supply_v'][-1], 'heater records', int(((good['flag_bits'] & HEATER) > 0).sum()))
    first_pulse_min = (a['clipped'] & (hours < 3)).sum() * 10 / 60
    assert abs(first_pulse_min - 14) < 0.5, first_pulse_min
    assert d['sample'].size == 2876 and a['stalls'].size == 1 and abs(stall_s - 47) < 0.1 and a['stall_flagged'] == [False]
    assert abs(hours[i_stall] - 4.61) < 0.01
    assert a['clipped'].sum() == 97 and a['clipped_flagged'] == 97 and abs(clipped_min - 16) < 0.5
    assert a['low'].sum() == 2 and a['low_flagged'] == 2 and a['resets'].size == 1 and abs(hours[a['resets'][0]] - 7.257) < 0.002
    assert abs(d['supply_v'].min() - 3.28) < 0.005 and abs(d['supply_v'][-1] - 3.36) < 0.01
    assert abs(a['drift_ppm'] - 18) < 0.5 and abs(b['drift_ppm'] - 18) < 0.5
    assert good['sample'].size == 2880 and b['stalls'].size == 0 and b['lost'].size == 0 and b['clipped'].sum() == 0
    assert b['low'].sum() == 0 and b['resets'].size == 0 and abs(np.abs(good['current_ua']).max() - 43.8) < 0.3
    assert abs(18e-6 * 8 * 3600 - 0.52) < 0.005 and abs(20e-6 * 8 * 3600 - 0.58) < 0.005

    fig, (ax, bx, cx) = figure(3, 1, size=(10.5, 7.4), sharex=True, gridspec_kw={'height_ratios': [1.25, 1, 0.95]})
    ax.plot(hours, d['current_ua'], color=TEAL, lw=1.3)
    ax.axhline(-30, color=RED, lw=1.3, ls=(0, (5, 3)))
    ax.text(0.08, -29.8, 'range limit, 30 µA', color=RED, fontsize=10, ha='left', va='bottom')
    ax.set(ylabel='current (µA)', ylim=(-30.9, -25.2), title='Run 1: eight hours unattended, three faults')
    ax.grid(True, axis='y', alpha=0.35)
    ax.annotate('A  heater pulse warms the film;\nthe current leaves the range', xy=(2.12, -29.6), xytext=(2.45, -27.9), color=FG, fontsize=10.5,
                va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.1))
    ax.annotate('B  47 s with no samples', xy=(hours[i_stall], -26.75), xytext=(4.75, -25.75), color=FG, fontsize=10.5,
                va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.1))
    bx.plot(hours, d['supply_v'], color=ORANGE, lw=1.5)
    bx.axhline(3.30, color=RED, lw=1.3, ls=(0, (5, 3)))
    bx.text(0.08, 3.315, 'brown-out limit, 3.30 V', color=RED, fontsize=10, ha='left', va='bottom')
    bx.set(ylabel='supply (V)', ylim=(3.05, 4.1))
    bx.grid(True, axis='y', alpha=0.35)
    bx.annotate('C  second pulse, weak battery: supply dips, unit resets', xy=(7.25, 3.27), xytext=(3.1, 3.16), color=FG, fontsize=10.5,
                va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.1))
    names = [('heater on', HEATER, ORANGE), ('range', SAT, TEAL), ('supply', BROWNOUT, RED), ('reset', RESET, PURPLE), ('gap', GAP, FG)]
    for row, (label, bit, color) in enumerate(names):
        on = (d['flag_bits'] & bit) > 0
        cx.plot(hours[on], np.full(on.sum(), -row), '|', color=color, ms=13, mew=2.2)
    cx.set_yticks([-r for r in range(len(names))], labels=[n[0] for n in names])
    cx.set(ylim=(-4.6, 0.6), xlim=(0, 8), xlabel='time since start (h)')
    cx.set_ylabel('flags raised')
    cx.axvline(hours[i_stall], color=RED, lw=1.2, ls=(0, (2, 3)))
    cx.text(hours[i_stall] + 0.08, -4.0, 'B was never flagged', color=RED, fontsize=10.5, ha='left', va='center')
    cx.grid(True, axis='x', alpha=0.3)
    save(fig, 'b6-log-overview', 'Stage B6 synthetic eight-hour log with three faults',
         'Three stacked panels of a synthetic eight-hour log against time. Top, oxygen current near minus 27 '
         'microamperes on a 30 microampere range: during a ten-minute heater pulse at two hours the current '
         'sits at or near the range limit for about 14 minutes, fault A, and at 4.6 hours 47 seconds of '
         'samples are missing, fault B. Middle, supply voltage falling from 4.0 to 3.36 volts: at 7.25 hours a '
         'second heater pulse pulls it below the 3.30 volt limit and the unit resets, fault C. Bottom, the '
         'flags the firmware raised: heater, range, supply and reset flags mark faults A and C, but no gap flag '
         'marks fault B.')
    return d, good, a, b


def timestamp_check():
    d, good = load_log('b6-log-run1.csv'), load_log('b6-log-run2.csv')
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8))
    for log, color, label in [(d, RED, 'run 1'), (good, TEAL, 'run 2')]:
        same = np.diff(log['boot']) == 0
        step = np.diff(log['uptime_ms'])[same] / 1000
        hours = (log['host_time_s'][1:] / 3600)[same]
        ax.semilogy(hours, step, '.', color=color, ms=6 if label == 'run 1' else 3, label=label)
    ax.annotate('57 s for 100 samples:\nthe loop stalled', xy=(4.61, 57), xytext=(0.5, 38), color=RED, fontsize=10.5,
                va='center', arrowprops=dict(arrowstyle='-', color=RED, lw=1.1))
    ax.set(xlabel='time since start (h)', ylabel="unit's clock per 100 samples (s)", xlim=(0, 8), ylim=(7, 90),
           title='Counter against clock')
    ax.set_yticks([10, 20, 50], labels=['10', '20', '50'])
    ax.grid(True, which='major', alpha=0.4)
    ax.legend(loc='upper right', fontsize=10.5)
    offset = (good['host_time_s'] - good['uptime_ms'] / 1000) * 1000
    hours = good['host_time_s'] / 3600
    slope, intercept = np.polyfit(good['uptime_ms'] / 1000, offset, 1)
    late = offset - (intercept + slope * good['uptime_ms'] / 1000) > 100
    print('run 2 clock: slope ms/s', slope, 'total ms', slope * 28800, 'late packets', late.sum())
    assert abs(slope * 28800 + 518) < 12
    bx.plot(hours[~late], offset[~late], '.', color=TEAL, ms=3)
    bx.plot(hours[late], offset[late], '.', color=ORANGE, ms=5, label='sent twice')
    bx.plot(hours, intercept + slope * good['uptime_ms'] / 1000, color=FG, lw=1.6, label='fit: unit gains 18 ppm')
    bx.set(xlabel='time since start (h)', ylabel="host arrival minus unit's clock (ms)", xlim=(0, 8), ylim=(-560, 320),
           title='Arrival time is not acquisition time')
    bx.grid(True, alpha=0.35)
    bx.legend(loc='upper right', fontsize=10.5)
    save(fig, 'b6-timestamp-check', 'Stage B6 timestamp checks on synthetic logs',
         "Two panels of synthetic data. Left: the time on the unit's own clock for every 100 samples is 10 "
         'seconds throughout run 2, and throughout run 1 except for one step of 57 seconds at 4.6 hours, where '
         'the sampling loop stalled while the sample counter stayed continuous. Right: for run 2, host arrival '
         "time minus the unit's clock drifts steadily to about minus 0.5 second after eight hours, a crystal "
         'that gains 18 parts per million, with tens of milliseconds of radio latency scattered above the '
         'line and occasional packets about 150 milliseconds late.')


# ================================================================ Stage B7
def b7_detection_limit():
    o, e = oxygen(), ethanol()
    fig, axes = figure(1, 2, size=(10.5, 5.0))
    rng = np.random.default_rng(7)
    for ax, el, scale, unit, cunit, fmt, title in [
            (axes[0], o, 1.0, 'µA', '% oxygen', '{:.3f}', 'Oxygen by amperometry'),
            (axes[1], e, 1e3, 'mΩ', 'ppm ethanol', '{:.0f}', 'Ethanol by impedance')]:
        sel, y = el['sel'], el['y'] * scale
        for x0, k, color in [(0, 'blank', MUTED), (1, 'low', TEAL)]:
            vals = y[sel(1, k)]
            ax.plot(x0 + rng.uniform(-0.2, 0.2, vals.size), vals, 'o', color=color, ms=6.5, alpha=0.9)
        y_c, y_d = el['y_c'] * scale, (el['blank_mean'] + 2 * (el['y_c'] - el['blank_mean'])) * scale
        ax.axhline(y_c, color=RED, lw=1.6, ls=(0, (5, 3)))
        ax.axhline(y_d, color=FG, lw=1.3, ls=(0, (2, 3)))
        top = y[sel(1, 'low')].max()
        ax.set_ylim(y[sel(1, 'blank')].min() - 0.12 * top, top * 1.5)
        pad = 0.012 * top
        ax.text(2.42, y_c + pad, 'critical value ' + fmt.format(el['c_c']) + ' ' + cunit.split()[0], color=RED, fontsize=10, ha='right', va='bottom')
        ax.text(2.42, y_d + pad, 'detection limit ' + fmt.format(el['c_d']) + ' ' + cunit.split()[0], color=FG, fontsize=10, ha='right', va='bottom')
        low_level = el['conc'][sel(1, 'low')][0]
        ax.set(xlim=(-0.5, 2.5), xticks=[0, 1], ylabel=f'net reading ({unit})', title=title)
        ax.set_xticklabels(['20 blanks', f'20 at {low_level:g} {cunit.split()[0]}'])
        ax.text(-0.42, top * 1.42, f'blank s.d. {el["s0"] * scale:.3g} {unit}\n{el["low1"]} of 20 low-level readings\nabove the critical value',
                color=MUTED, fontsize=10, ha='left', va='top')
        ax.grid(True, axis='y', alpha=0.35)
    save(fig, 'b7-detection-limit', 'Stage B7 day-1 blanks, low-level replicates, critical value and detection limit',
         'Two panels of synthetic day-1 data. Left, oxygen by amperometry: twenty blank net readings scatter '
         f'about zero with standard deviation {o["s0"]:.3f} microampere; the critical value corresponds to '
         f'{o["c_c"]:.2f} percent oxygen and the detection limit to {o["c_d"]:.2f} percent; {o["low1"]} of twenty '
         'readings of a 0.12 percent standard lie above the critical value. Right, ethanol by impedance: blank '
         f'standard deviation {e["s0"] * 1e3:.1f} milliohm, critical value {e["c_c"]:.0f} parts per million, detection '
         f'limit {e["c_d"]:.0f} parts per million; {e["low1"]} of twenty readings of a 250 parts per million standard '
         'lie above the critical value.')
    return o, e


def b7_day2_check():
    o, e = oxygen(), ethanol()
    budget = oxygen_budget(o)
    u_o2 = 2 * budget['day1'] / 10.0                        # expanded, relative, at 10 %
    # ethanol near 1800 ppm: repeatability from the fit, standard from bubbler temperature, flows and saturation
    a_b, a_c = 1598.673, -46.424
    per_kelvin = a_b * np.log(10) / (298.15 + a_c) ** 2
    rep = e['s_y'] / e['fit'].slope / e['check_nominal']
    ref = np.sqrt((0.3 * per_kelvin) ** 2 + (np.sqrt(2) * 0.02) ** 2 + (0.03 / np.sqrt(3)) ** 2)
    u_et = 2 * np.sqrt(rep ** 2 + ref ** 2)
    print('vapour pressure sensitivity per K', per_kelvin, 'U oxygen', u_o2, 'ethanol rep', rep, 'ref', ref, 'U ethanol', u_et)
    assert abs(per_kelvin - 0.058) < 0.001 and abs(u_o2 - 0.031) < 0.001 and abs(u_et - 0.11) < 0.005
    ratio_o, ratio_e = o['check'] / o['check_nominal'], e['check'] / e['check_nominal']
    assert np.all(np.abs(ratio_o - 1) > u_o2) and np.all(np.abs(ratio_e - 1) < u_et)
    zero1 = e['zero'][e['day'] == 1]; zero2 = e['zero'][e['day'] == 2]
    shift = zero1.mean() - zero2.mean()
    blank_abs = e['sample'][e['sel'](1, 'blank')]
    thr = blank_abs.mean() - e['t95'] * blank_abs.std(ddof=1) * np.sqrt(1 + 1 / 20)
    abs_false = int((e['sample'][e['sel'](2, 'blank')] < thr).sum())
    print('ethanol baseline shift', shift, 'in blank sd', shift / e['s0'], 'absolute false positives day 2', abs_false,
          'ratios', ratio_o, ratio_e)
    assert abs(shift - 0.39) < 0.005 and abs_false == 10 and abs(shift / e['s0'] - 75) < 1

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9), gridspec_kw={'width_ratios': [1.2, 1]})
    runs1 = np.arange(1, zero1.size + 1); runs2 = zero1.size + 4 + np.arange(1, zero2.size + 1)
    ax.plot(runs1, zero1, 'o', color=MUTED, ms=5, label='day 1')
    ax.plot(runs2, zero2, 'o', color=ORANGE, ms=5, label='day 2')
    ax.axhline(thr, color=RED, lw=1.5, ls=(0, (5, 3)))
    ax.text(2, thr - 0.02, 'day-1 threshold on the raw resistance:\nevery day-2 blank would count as ethanol', color=RED, fontsize=10, ha='left', va='top')
    ax.annotate('', xy=(runs2[0] - 2, zero2.mean()), xytext=(runs2[0] - 2, zero1.mean()),
                arrowprops=dict(arrowstyle='<|-|>', color=FG, lw=1.3))
    ax.text(runs2[0] - 3, (zero1.mean() + zero2.mean()) / 2 - 0.05, f'{shift:.2f} Ω', color=FG, fontsize=10.5, ha='right', va='center')
    ax.set(xlabel='exposure, in run order', ylabel='resistance in clean air (Ω)', ylim=(10.5, 11.12),
           title='Ethanol element: the baseline moved')
    ax.grid(True, axis='y', alpha=0.35)
    ax.legend(loc='center left', fontsize=10.5)
    for x0, ratio, u, color, label in [(0, ratio_o, u_o2, TEAL, 'oxygen\n10 %'), (1, ratio_e, u_et, PURPLE, 'ethanol\n1,779 ppm')]:
        bx.add_patch(Rectangle((x0 - 0.3, 100 * (1 - u)), 0.6, 200 * u, facecolor=GRID, edgecolor='none', alpha=0.8))
        bx.plot(x0 + np.array([-0.12, 0, 0.12]), 100 * ratio, 'o', color=color, ms=8)
    bx.axhline(100, color=MUTED, lw=1.2)
    bx.text(-0.42, 100 * (1 - u_o2) - 0.5, 'outside ±U:\nsensitivity fell 6 %', color=TEAL, fontsize=10, ha='left', va='top')
    bx.text(1.36, 100 * ratio_e.mean(), 'inside ±U', color=PURPLE, fontsize=10, ha='left', va='center')
    bx.set(xlim=(-0.5, 1.95), xticks=[0, 1], ylim=(88, 112), ylabel='day-2 reading (% of prepared value)',
           title='Check standards on day 2')
    bx.set_xticklabels(['oxygen\n10 %', 'ethanol\n1,779 ppm'])
    bx.grid(True, axis='y', alpha=0.35)
    save(fig, 'b7-day2-check', 'Stage B7 day-2 check on synthetic data',
         'Two panels of synthetic data. Left: the resistance of the ethanol element in clean air is about '
         f'11.0 ohms throughout day 1 and about {shift:.2f} ohm lower on day 2, some 75 blank standard '
         'deviations, so a threshold set on the raw resistance on day 1 would call every day-2 blank a '
         'detection; paired readings are unaffected. Right: day-2 check standards read with the day-1 '
         f'calibration. Oxygen at 10 percent reads {100 * ratio_o.mean():.0f} percent of its prepared value, outside '
         f'the expanded uncertainty of {100 * u_o2:.1f} percent; ethanol at 1,779 parts per million reads '
         f'{100 * ratio_e.mean():.0f} percent, inside its expanded uncertainty of {100 * u_et:.0f} percent.')
    return u_o2, u_et


def check_page_numbers():
    """Worked numbers quoted in the text of the four pages that no figure above recomputes."""
    # Module 10
    assert abs(1.0 / (1.5 * 26.92e-6) / 1e3 - 24.8) < 0.1                     # largest feedback resistor, kilohm
    assert abs(60 - 2 * 25) == 10                                              # 60 Hz sampled at 25 per second
    assert abs(0.1 / 40e-6 - 2500) < 1                                         # resynchronise two units, s
    assert abs((323.15 / 298.15) / (15.3 / 32.5) - 2.3) < 0.05                 # diffusion gain from 25 to 50 C
    assert abs(25 / 100 - 0.25) < 1e-12 and abs(0.25 / 3.7 * 1e3 - 68) < 0.5   # heater power (W) and current (mA)
    assert abs(10 * 32 * 28800 / 1e6 - 9.2) < 0.05                             # megabytes in eight hours
    assert abs(1 / (2 * 0.1) - 5) < 1e-12                                      # noise bandwidth of a 0.1 s average
    # Module 11 and B7
    assert abs(stats.norm.sf(stats.norm.ppf(0.95) - 0) - 0.05) < 1e-9
    assert abs(2 * stats.t.ppf(0.95, 19) - 3.46) < 0.005
    assert abs(stats.binom.sf(2, 10, 0.05) - 0.0115) < 0.0005                  # 3 or more of 10 blanks above
    assert abs(stats.binom.cdf(7, 10, 0.95) - 0.0115) < 0.0005                 # 7 or fewer of 10 detected
    assert abs(stats.binom.cdf(16, 20, 0.95) - 0.016) < 0.001                  # 16 or fewer of 20 detected
    assert abs(3.3 * 0.10 / (26.92 / 21) - 0.26) < 0.005                       # B3 quick estimate, % oxygen
    assert abs(10 ** (5.24677 - 1598.673 / (298.15 - 46.424)) / 1.01325 * 1e6 / 39 - 2000) < 15
    a, b, c = 5.24677, 1598.673, -46.424
    p25 = 10 ** (a - b / (298.15 + c)); p23 = 10 ** (a - b / (296.15 + c))
    assert abs(p25 * 100 - 7.87) < 0.01 and abs(p25 / 1.01325 * 100 - 7.77) < 0.01 and abs(1 - p23 / p25 - 0.111) < 0.001


if __name__ == '__main__':
    check_page_numbers()
    potentiostat_blocks()
    noise_budget()
    aliasing()
    detection_limit_construction()
    calibration_band()
    two_concentration_fallacy()
    log_overview()
    timestamp_check()
    b7_detection_limit()
    b7_day2_check()
