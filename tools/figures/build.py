"""Figures for build stages B2 and B3, drawn from the synthetic datasets in docs/assets/data/build/."""
import csv
import numpy as np
from style import figure, save, DATA, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

BUILD = DATA / 'build'


def read(name):
    with (BUILD / name).open() as fh:
        rows = list(csv.DictReader(line for line in fh if not line.startswith('#')))
    return rows


def fit_series_cpe(f, z):
    """Fit Z = R + B (j w)^-alpha by scanning alpha and solving for R and B by weighted least squares."""
    w = 2 * np.pi * f
    best = None
    for alpha in np.arange(0.60, 1.0001, 0.002):
        basis = (1j * w) ** (-alpha)
        a = np.column_stack([np.ones_like(f), basis]) / np.abs(z)[:, None]
        b = z / np.abs(z)
        a2 = np.vstack([a.real, a.imag]); b2 = np.concatenate([b.real, b.imag])
        sol, *_ = np.linalg.lstsq(a2, b2, rcond=None)
        err = np.sum((a2 @ sol - b2) ** 2)
        if best is None or err < best[0]:
            best = (err, sol[0], 1 / sol[1], alpha)
    return best[1], best[2], best[3]


def impedance_check():
    rows = read('b2-impedance.csv')
    cell_constant, kappa, contacts = 8.16, 0.91, 2.0
    expected = cell_constant / kappa
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0))
    verdicts = {}
    for label, color, name in [('film_1', TEAL, 'good film'), ('film_left_in_room_air', ORANGE, 'left in room air'),
                               ('film_dewetted', RED, 'dewetted')]:
        sel = [r for r in rows if r['film'] == label]
        f = np.array([float(r['frequency_hz']) for r in sel])
        z = np.array([float(r['z_real_ohm']) + 1j * float(r['z_imag_ohm']) for r in sel])
        phase = np.degrees(np.angle(z))
        r_series, q, alpha = fit_series_cpe(f, z)
        r_film = r_series - contacts
        dev = (r_film - expected) / expected
        ph1 = phase[f.argmin()]
        verdicts[label] = (bool(abs(dev) <= 0.15), bool(ph1 <= -75))
        ax.loglog(f, np.abs(z), color=color, label=f'{name}: fitted film {r_film:.1f} Ω ({dev:+.0%})')
        bx.semilogx(f, phase, color=color, label=f'{name}: {ph1:.0f}° at 1 Hz')
    assert verdicts['film_1'] == (True, True), verdicts
    assert verdicts['film_left_in_room_air'] == (False, False), verdicts
    assert verdicts['film_dewetted'][0] is False, verdicts
    ax.text(1.5, 30.0, f'pass: fitted film resistance\nwithin 15 % of K/κ = {expected:.1f} Ω', color=MUTED, fontsize=10.5, ha='left', va='bottom')
    ax.set(xlabel='frequency (Hz)', ylabel='|Z| (Ω)', title='Magnitude: fit, do not read off', xlim=(1, 1e5))
    ax.grid(True, which='both', alpha=0.3); ax.legend(loc='upper right', fontsize=10)
    bx.axhline(-75, color=MUTED, lw=1.4, ls=(0, (5, 3)))
    bx.text(1.5, -68.5, 'pass: below −75° at 1 Hz', color=MUTED, fontsize=10.5, ha='left')
    bx.set(xlabel='frequency (Hz)', ylabel='phase (degrees)', title='Phase: is the interface blocking?', xlim=(1, 1e5), ylim=(-95, 5))
    bx.grid(True, which='both', alpha=0.3); bx.legend(loc='upper left', fontsize=10)
    save(fig, 'b2-impedance-check', 'Stage B2 impedance check on three synthetic films',
         'Two panels of synthetic impedance spectra from 1 hertz to 100 kilohertz. Left, magnitude: each film '
         'shows a capacitive slope bending toward a high-frequency plateau. A fit gives the good film about '
         '9 ohms after subtracting contacts, within 15 percent of the expected 9.0 ohms; a film left in '
         'room air fits low and a dewetted film fits far high. Right, phase: the good film is below minus '
         '75 degrees at 1 hertz, the film left in room air is not.')
    return verdicts


def thickness_series():
    rows = read('b2-humidity-step.csv')
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0))
    thick, t90s = [], []
    for volume, color in [(1, TEAL), (2, BLUE), (3, PURPLE), (5, ORANGE)]:
        sel = [r for r in rows if int(r['volume_ul']) == volume]
        t = np.array([float(r['time_s']) for r in sel])
        y = np.array([float(r['series_resistance_ohm']) for r in sel])
        L = float(sel[0]['thickness_um'])
        start, end = y[t < 0].mean(), y[t > 180].mean()
        frac = (start - y) / (start - end)
        smooth = np.convolve(frac, np.ones(5) / 5, mode='same')
        t90 = t[(t > 0) & (smooth >= 0.9)][0]
        thick.append(L); t90s.append(t90)
        ax.plot(t, frac, color=color, lw=1.8, label=f'{volume} µL, {L:.0f} µm: t$_{{90}}$ = {t90:.1f} s')
    thick, t90s = np.array(thick), np.array(t90s)
    slope, intercept = np.polyfit(np.log10(thick), np.log10(t90s), 1)
    d_est = 1.03 * (thick * 1e-6) ** 2 / t90s
    print('t90', t90s, 'slope', round(slope, 2), 'D', d_est)
    assert 1.85 < slope < 2.15, slope
    assert np.all(np.abs(d_est / 3e-10 - 1) < 0.2), d_est
    ax.axhline(0.9, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    ax.set(xlim=(-10, 120), ylim=(-0.08, 1.12), xlabel='time after the humidity step (s)',
           ylabel='fraction of the final change', title='Step response of four films')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower right', fontsize=10)
    xs = np.array([20, 180])
    bx.loglog(thick, t90s, 'o', color=FG, ms=9)
    bx.loglog(xs, 10 ** (intercept + slope * np.log10(xs)), color=TEAL, lw=2,
              label=f'fit: t$_{{90}}$ ∝ L$^{{{slope:.2f}}}$')
    bx.set(xlabel='film thickness L (µm)', ylabel='t$_{90}$ (s)', title='Diffusion control predicts a slope of 2',
           xlim=(20, 180))
    bx.set_xticks([27, 54, 81, 135], labels=['27', '54', '81', '135'])
    bx.set_xticks([], minor=True)
    bx.grid(True, which='both', alpha=0.35); bx.legend(loc='upper left', fontsize=11)
    bx.text(170, t90s.min() * 1.05, f'D ≈ {d_est.mean():.1e} m²/s\nfrom D = 1.03 L²/t$_{{90}}$', color=MUTED,
            fontsize=10.5, ha='right', va='bottom')
    save(fig, 'b2-thickness-series', 'Stage B2 thickness series on synthetic data',
         'Two panels of synthetic data. Left: after a humidity step, films of 27, 54, 81 and 135 micrometres '
         f'reach 90 percent of their final change in about {t90s[0]:.1f}, {t90s[1]:.0f}, {t90s[2]:.0f} and {t90s[3]:.0f} seconds, '
         'each after a short delay. Right: on logarithmic axes the 90 percent time against thickness falls on '
         f'a line of slope {slope:.2f}, as diffusion control predicts.')
    return slope


def voltammograms():
    rows = read('b3-voltammetry.csv')
    fig, ax = figure(size=(10.5, 5.6))
    for atmosphere, color, label in [('nitrogen', MUTED, 'dry nitrogen'), ('dry_air', TEAL, 'dry air'),
                                     ('humid_air', ORANGE, 'humid air')]:
        sel = [r for r in rows if r['atmosphere'] == atmosphere]
        e = np.array([float(r['potential_v']) for r in sel]); i = np.array([float(r['current_ua']) for r in sel])
        ax.plot(e, i, color=color, lw=1.6, label=label)
    e_op = -1.25
    ax.axvline(e_op, color=PURPLE, lw=1.8, ls=(0, (5, 3)))
    ax.text(e_op - 0.02, 6.5, 'operating\npotential', color=PURPLE, fontsize=11, ha='right', va='center')
    ax.annotate('oxygen wave', xy=(-1.0, -13), xytext=(-0.55, -20), color=TEAL, fontsize=11,
                arrowprops=dict(arrowstyle='-', color=TEAL, lw=1.2))
    ax.annotate('superoxide\noxidised on return', xy=(-0.80, 5.0), xytext=(-0.45, 7.0), color=TEAL, fontsize=11,
                va='center', arrowprops=dict(arrowstyle='-', color=TEAL, lw=1.2))
    ax.annotate('water starts\nto reduce', xy=(-1.62, -48), xytext=(-1.38, -62), color=ORANGE, fontsize=11,
                va='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.2))
    ax.set(xlabel='potential against a silver quasi-reference (V)', ylabel='current (µA)', xlim=(-1.85, 0.25),
           ylim=(-85, 12), title='Three blanks before any analyte (synthetic, illustrative potentials)')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower right', fontsize=11)
    save(fig, 'b3-voltammograms', 'Stage B3 blank voltammograms in nitrogen, dry air and humid air',
         'Synthetic cyclic voltammograms. In dry nitrogen the trace is flat. In dry air an oxygen-reduction '
         'wave of about 27 microamperes appears near minus 1.0 volt, with a small return peak where '
         'superoxide is oxidised. In humid air the wave is larger, starts earlier, has no return peak, and '
         'water reduction adds a steep current beyond about minus 1.4 volts. A dashed line marks the chosen '
         'operating potential at minus 1.25 volts, on the oxygen plateau and short of the water current.')


def oxygen_steps():
    rows = read('b3-oxygen-steps.csv')
    t = np.array([float(r['time_s']) for r in rows]); i = np.array([float(r['current_ua']) for r in rows])
    o2 = np.array([float(r['oxygen_percent']) for r in rows])
    levels, means = [], []
    for k in range(5):
        window = (t >= 60 * k + 40) & (t < 60 * k + 60)
        levels.append(o2[window][0]); means.append(i[window].mean())
    levels, means = np.array(levels), np.array(means)
    slope, intercept = np.polyfit(levels, means, 1)
    blank = i[(t >= 40) & (t < 60)]
    detrended = blank - np.polyval(np.polyfit(t[(t >= 40) & (t < 60)], blank, 1), t[(t >= 40) & (t < 60)])
    lod = 3.3 * detrended.std(ddof=1) / abs(slope)
    print('slope uA per %', round(slope, 3), 'intercept', round(intercept, 2), 'LOD %O2', round(lod, 3))
    assert abs(slope + 26.92 / 21) < 0.05, slope
    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8), gridspec_kw={'width_ratios': [1.5, 1]})
    ax.plot(t, i, color=TEAL, lw=1.3)
    for k, level in enumerate([0, 5, 10, 15, 21, 0]):
        ax.text(60 * k + 30, 3.0, f'{level} %', color=MUTED, fontsize=11, ha='center')
        ax.axvline(60 * k, color=GRID, lw=1.0)
    ax.set(xlabel='time (s)', ylabel='current at −1.25 V (µA)', ylim=(-31, 5.5), xlim=(0, 360),
           title='Oxygen steps in dry nitrogen')
    ax.grid(True, axis='y', alpha=0.35)
    bx.plot(levels, means, 'o', color=FG, ms=8)
    xs = np.array([0, 21])
    bx.plot(xs, intercept + slope * xs, color=TEAL, lw=2)
    bx.set(xlabel='oxygen (% by volume)', ylabel='plateau current (µA)', title='Calibration')
    bx.grid(True, alpha=0.35)
    bx.text(20.5, -3, f'slope {slope:.2f} µA per %\nblank noise gives a\ndetection limit near {lod:.2f} %',
            color=MUTED, fontsize=10.5, ha='right', va='top')
    save(fig, 'b3-oxygen-steps', 'Stage B3 oxygen steps and calibration on synthetic data',
         'Two panels of synthetic data. Left: current at minus 1.25 volts while oxygen in dry nitrogen is '
         'stepped through 0, 5, 10, 15, 21 and 0 percent every 60 seconds; each step settles within about ten '
         f'seconds. Right: plateau current against oxygen fraction is a straight line of slope {slope:.2f} '
         f'microamperes per percent, and the blank noise corresponds to a detection limit near {lod:.2f} percent.')
    return slope, lod


if __name__ == '__main__':
    impedance_check()
    thickness_series()
    voltammograms()
    oxygen_steps()
