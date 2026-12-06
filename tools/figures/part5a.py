"""Figures for Module 16 (plumes and fast sensing) and build stage B9 (two units on a mobile base).

The Module 16 figures come from the synthetic puff model of Module 17 run with small puffs, so that a
point sensor sees whiffs of tens of milliseconds. It is a teaching toy, not a validated dispersion
model. The B9 figures are drawn from the synthetic datasets written by tools/datasets/b9.py.
"""
import csv
import sys
from pathlib import Path

import numpy as np
from style import figure, save, plt, DATA, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED
from navigation import Plume, SOURCE

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'datasets'))
import b9  # noqa: E402  (plume and unit models of the stage's synthetic data)

BUILD = DATA / 'build'
D_FILM = 3.0e-10                                   # m2/s, design value used in stage B2 and Module 17
L_FILM = 1.0 / 37.0 * 1e-3                         # m: 1 uL on 37 mm2
TAU_FILM = L_FILM ** 2 / D_FILM                    # s, the diffusion time L2/D
assert abs(L_FILM * 1e6 - 27.0) < 0.05 and abs(TAU_FILM - 2.43) < 0.01

FAST = dict(wind=0.5, rate=60.0, dt=0.01, growth=1e-5, size0=0.005, cross_std=0.08, cross_tau=2.0, jitter=0.04)
THRESHOLD = 1.0                                    # plume-model units; a whiff is a run above this


# ---------------------------------------------------------------- shared signal tools
def film_gain(f, tau=TAU_FILM):
    """|H(f)| of a film of diffusion time tau = L2/D: gas at the top face, reading at the electrode plane."""
    return 1.0 / np.abs(np.cosh(np.sqrt(1j * 2 * np.pi * np.asarray(f, float) * tau)))


def film_kernel(dt, tau=TAU_FILM, seconds=25.0, delay=0.0):
    edges = np.arange(0, seconds + dt / 2, dt)
    s = np.where(edges > delay, b9.base_response(np.maximum(edges - delay, 0), 1.0, 1.0 / tau), 0.0)
    return np.diff(s)


def smooth(y, sigma_s, dt):
    half = max(1, int(round(4 * sigma_s / dt)))
    k = np.arange(-half, half + 1) * dt
    g = np.exp(-k ** 2 / (2 * sigma_s ** 2)); g /= g.sum()
    return np.convolve(np.pad(y, half, mode='edge'), g, mode='valid')


def bout_onsets(y, dt, sigma_s, min_rise):
    """Bouts: runs in which the smoothed signal keeps rising, kept if the total rise is large enough.
    Returns the time of steepest rise in each."""
    ys = smooth(y, sigma_s, dt)
    dy = np.diff(ys)
    up = np.r_[False, dy > 0, False]
    starts = np.where(up[1:] & ~up[:-1])[0]; ends = np.where(~up[1:] & up[:-1])[0]
    return np.array([(s + np.argmax(dy[s:e])) * dt for s, e in zip(starts, ends) if ys[e] - ys[s] >= min_rise])


def whiffs(c, dt, threshold=THRESHOLD):
    on = np.r_[False, c > threshold, False]
    starts = np.where(on[1:] & ~on[:-1])[0]; ends = np.where(~on[1:] & on[:-1])[0]
    return starts * dt, (ends - starts) * dt


def point_trace(seed, seconds, points):
    """Concentration at fixed points (metres downwind of the source, metres crosswind), 100 samples a second."""
    plume = Plume(seed, **FAST)
    plume.run(25)
    px = np.array([SOURCE[0] + p[0] for p in points]); py = np.array([p[1] for p in points])
    out = np.empty((int(round(seconds / plume.dt)), len(points)))
    for i in range(out.shape[0]):
        plume.step()
        out[i] = plume.conc(px, py)
    return out


def film_numbers():
    """Every number about the film that Module 16 quotes."""
    f = np.logspace(-3, 2, 200001)
    g = film_gain(f)
    corner = f[np.argmax(g ** 2 <= 0.5)]
    assert abs(corner * TAU_FILM - 0.387) < 0.002, corner * TAU_FILM
    assert abs(corner - 0.159) < 0.002, corner
    thin = 0.387 * D_FILM / (L_FILM / 3) ** 2
    assert abs(thin - 1.43) < 0.02, thin
    boost = {hz: 1 / film_gain(hz) for hz in (1.0, 2.0, 10.0)}
    assert abs(boost[1.0] - 8.0) < 0.2 and abs(boost[2.0] - 25) < 1 and 2900 < boost[10.0] < 3300, boost
    dt = 0.001
    h = film_kernel(dt) / dt                                          # impulse response, per second
    pulse = 0.075                                                     # a 3 cm filament in a 0.4 m/s wind
    assert abs(0.03 / 0.4 - pulse) < 1e-12
    s = np.cumsum(h) * dt
    n = int(round(pulse / dt))
    peak = (s[n:] - s[:-n]).max()
    assert abs(h.max() * TAU_FILM - 1.85) < 0.03 and abs(peak - 0.057) < 0.002, (h.max() * TAU_FILM, peak)
    assert abs(0.02 / 0.5 - 0.040) < 1e-12                            # 2 cm filament, 0.5 m/s wind: 40 ms
    assert abs(2 / (0.5 * 0.2 ** 2) - 100) < 1e-9                     # averaging time in "Check yourself"
    print(f'film: corner {corner:.3f} Hz; one third thickness {thin:.2f} Hz; noise gain 1/2/10 Hz '
          f'{boost[1.0]:.1f}/{boost[2.0]:.0f}/{boost[10.0]:.0f}; 75 ms whiff reads {peak:.3f} of its height')
    return corner


# ---------------------------------------------------------------- Module 16
def whiffs_and_blanks():
    dt = FAST['dt']
    c = point_trace(7, 80.0, [(2.0, 0.0)])[:, 0]
    start, dur = whiffs(c, dt)
    blanks = start[1:] - (start[:-1] + dur[:-1])
    gamma = float((c > THRESHOLD).mean())
    y = np.convolve(c, film_kernel(dt))[:c.size]
    t = np.arange(c.size) * dt
    t0, t1 = 30.0, 50.0
    win = (t >= t0) & (t < t1)
    n_win = int(((start >= t0) & (start < t1)).sum())
    print(f'whiffs: present {gamma:.0%}; {start.size} whiffs in 80 s; median whiff {np.median(dur) * 1e3:.0f} ms; '
          f'median blank {np.median(blanks) * 1e3:.0f} ms; longest blank {blanks.max():.1f} s; '
          f'peak/mean {c.max() / c.mean():.0f}; in window {n_win}')
    assert 0.1 < gamma < 0.4 and 0.03 < np.median(dur) < 0.15 and blanks.max() > 10 * np.median(blanks)
    assert y[win].max() < 0.25 * c[win].max()

    fig, (ax, bx) = figure(2, 1, size=(10.5, 6.6), sharex=True, gridspec_kw={'height_ratios': [1.35, 1]})
    ax.plot(t[win] - t0, c[win], color=BLUE, lw=1.1)
    ax.axhline(THRESHOLD, color=MUTED, lw=1.0, ls=(0, (5, 3)))
    top = c[win].max()
    sel = (start >= t0) & (start < t1)
    ax.vlines(start[sel] - t0, -0.085 * top, -0.03 * top, color=ORANGE, lw=1.2)
    ax.text(0.25, 0.95 * top, 'ticks under the trace: whiff onsets', color=ORANGE, fontsize=10.5, va='center', ha='left')
    gaps = [(s + d, nxt) for s, d, nxt in zip(start[:-1], dur[:-1], start[1:]) if t0 < s + d and nxt < t1]
    g0, g1 = max(gaps, key=lambda g: g[1] - g[0])
    ax.annotate('', xy=(g0 - t0, 0.42 * top), xytext=(g1 - t0, 0.42 * top),
                arrowprops=dict(arrowstyle='<->', color=FG, lw=1.3))
    ax.text((g0 + g1) / 2 - t0, 0.46 * top, f'blank, {g1 - g0:.1f} s', color=FG, fontsize=11, ha='center')
    k = int(np.argmax(np.where(win, c, 0)))
    ax.annotate(f'one whiff:\n{dur[np.searchsorted(start, t[k]) - 1] * 1e3:.0f} ms above threshold',
                xy=(t[k] - t0, c[k]), xytext=(t[k] - t0 + (1.0 if t[k] - t0 < 13 else -1.0), 0.86 * top),
                color=FG, fontsize=11, ha='left' if t[k] - t0 < 13 else 'right', va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.set(ylabel='concentration\n(arbitrary units)', ylim=(-0.11 * top, 1.05 * top), xlim=(0, 20),
           title=f'No sensor lag, 2 m downwind: signal {gamma * 100:.0f} % of the time, '
                 f'median whiff {np.median(dur) * 1e3:.0f} ms')
    ax.grid(True, alpha=0.35)
    bx.plot(t[win] - t0, y[win], color=TEAL, lw=2.0, label='27 µm film, $L^2/D$ = 2.4 s')
    bx.axhline(c.mean(), color=ORANGE, lw=1.4, ls=(0, (5, 3)), label='mean of the fast trace over 80 s')
    bx.set(xlabel='time (s)', ylabel='reading\n(same units)', ylim=(0, 1.25 * max(y[win].max(), c.mean())),
           title=f'The same {n_win} whiffs through the film of the reference build')
    bx.grid(True, alpha=0.35)
    bx.legend(loc='upper right', fontsize=10.5, ncols=2)
    save(fig, 'm16-whiffs-and-blanks', 'Whiffs and blanks at a fixed point, with and without sensor lag',
         'Two panels of synthetic data from a puff model, 2 metres downwind of the source in a 0.5 metre per second '
         f'wind. Top: a sensor with no lag sees isolated spikes, called whiffs, a median of {np.median(dur) * 1e3:.0f} '
         f'milliseconds long, separated by blanks of zero signal that last up to several seconds; signal is present '
         f'{gamma * 100:.0f} percent of the time. Tick marks under the trace show the onset of each whiff. Bottom: the same '
         f'{n_win} whiffs in 20 seconds after diffusion through a 27 micrometre film with a diffusion time of 2.4 '
         'seconds merge into a few slow swells around the long-run mean, at less than a quarter of the peak height.')
    return gamma, float(np.median(dur))


def welch(x, dt, nseg=4096):
    w = np.hanning(nseg)
    step = nseg // 2
    spectra = [np.abs(np.fft.rfft((x[i:i + nseg] - x[i:i + nseg].mean()) * w)) ** 2
               for i in range(0, x.size - nseg + 1, step)]
    return np.fft.rfftfreq(nseg, dt)[1:], np.mean(spectra, axis=0)[1:] * 2 * dt / (w ** 2).sum()


def spectrum_and_passbands(corner):
    dt = FAST['dt']
    c = np.concatenate([point_trace(seed, 200.0, [(2.0, 0.0)])[:, 0] for seed in (7, 8, 9)])
    f, p = welch(c, dt)
    ref = p[f < 0.1].mean()
    p = p / ref
    half = f[np.argmax(np.cumsum(p) >= 0.5 * p.sum())]                # half the variance lies below this
    kept = float((p * film_gain(f) ** 2).sum() / p.sum())
    print(f'spectrum: half the variance above {half:.1f} Hz; the film keeps {kept:.1%} of the variance')
    assert half > 10 * corner and kept < 0.1

    fig, (ax, bx) = figure(2, 1, size=(10.5, 7.0), sharex=True, gridspec_kw={'height_ratios': [1.25, 1]})
    ax.loglog(f, p, color=BLUE, lw=1.6, label='plume fluctuations at 2 m (synthetic)')
    ax.loglog(f, p * film_gain(f) ** 2, color=TEAL, lw=2.0, label='what passes a 27 µm film')
    ax.axvline(corner, color=TEAL, lw=1.2, ls=(0, (5, 3)))
    ax.text(corner * 1.12, 3.0, f'film corner\n{corner:.2f} Hz', color=TEAL, fontsize=10.5, va='center')
    ax.axvline(half, color=BLUE, lw=1.2, ls=(0, (5, 3)))
    ax.text(half * 0.9, 3.0, f'half the variance\nlies above {half:.0f} Hz', color=BLUE, fontsize=10.5,
            va='center', ha='right')
    ax.set(ylabel='power spectral density\n(relative to 0.05 Hz)', ylim=(1e-6, 12), xlim=(0.02, 100),
           title='Where the fluctuations are, and what each sensor keeps')
    ax.grid(True, which='major', alpha=0.35)
    ax.legend(loc='lower left', fontsize=10.5)

    bands = [  # label, upper frequency (Hz), colour, solid edge?
        (f'27 µm film (reference build): {corner:.2f} Hz, derived', corner, TEAL, True),
        ('film one third as thick, 9 µm: 1.4 Hz, derived', 0.387 * D_FILM / (L_FILM / 3) ** 2, TEAL, True),
        ('metal-oxide sensor read as a level: seconds (datasheet class)', 0.3, ORANGE, False),
        ('mouse: correlations discriminated to 40 Hz (Ackels et al. 2021)', 40.0, PURPLE, True),
        ('fast heater-cycled metal-oxide nose: patterns to 60 Hz (Dennler et al. 2024)', 60.0, ORANGE, True),
    ]
    for k, (label, fmax, color, solid) in enumerate(bands):
        yb = len(bands) - 1 - k
        bx.barh(yb, fmax - 0.02, left=0.02, height=0.42, color=color, alpha=0.85 if solid else 0.45,
                edgecolor=color, linewidth=0, hatch=None if solid else '///')
        bx.text(0.0215, yb + 0.26, label, color=FG, fontsize=10.5, va='bottom', ha='left')
    bx.set(xlabel='frequency (Hz)', ylim=(-0.45, len(bands) - 0.15), yticks=[],
           title='How far up in frequency each one reaches')
    bx.grid(True, axis='x', which='major', alpha=0.35)
    save(fig, 'm16-spectrum-and-passbands', 'Plume fluctuation spectrum against the pass-bands of slow and fast sensors',
         'Two panels sharing a logarithmic frequency axis from 0.02 to 100 hertz. Top: the power spectrum of a '
         'synthetic plume trace 2 metres downwind is flat to about 1 hertz and falls away above 10 hertz; half of '
         f'its variance lies above {half:.0f} hertz. After a 27 micrometre film with a corner frequency of '
         f'{corner:.2f} hertz, derived from diffusion, only {kept * 100:.0f} percent of the variance remains. Bottom: bars showing '
         'how far up in frequency each sensor responds. The film of the reference build: 0.16 hertz. A film one '
         'third as thick: 1.4 hertz. A metal-oxide sensor read as a level: of order seconds, shown hatched because '
         'it varies by type. Mice discriminate odour correlations up to 40 hertz, from Ackels and colleagues 2021. '
         'A heater-cycled metal-oxide electronic nose encodes patterns up to 60 hertz, from Dennler and colleagues 2024.')
    return half, kept


def bout_rate_against_distance():
    dt = FAST['dt']
    dists = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]
    seeds = (11, 12, 13, 14)
    seconds = 150.0
    kern = film_kernel(dt)
    fast = np.empty((len(seeds), len(dists))); slow = np.empty_like(fast); present = np.empty_like(fast)
    for i, seed in enumerate(seeds):
        c = point_trace(seed, seconds, [(d, 0.0) for d in dists])
        rng = np.random.default_rng(600 + seed)
        for j in range(len(dists)):
            fast[i, j] = bout_onsets(c[:, j], dt, 0.01, THRESHOLD).size * 60 / seconds
            y = np.convolve(c[:, j], kern)[:c.shape[0]] + 0.02 * rng.standard_normal(c.shape[0])
            slow[i, j] = bout_onsets(y[::10], 10 * dt, 0.3, 0.3).size * 60 / seconds
            present[i, j] = (c[:, j] > THRESHOLD).mean()
    fm, fs, sm, ss = fast.mean(0), fast.std(0), slow.mean(0), slow.std(0)
    print('bouts per minute, fast:', fm.round(0), 'film:', sm.round(1), 'present:', present.mean(0).round(2))
    assert np.all(np.diff(fm) < 0), fm
    assert fm[0] > 2.5 * fm[-1]
    assert sm.max() < 0.25 * fm.min()
    assert np.all(np.diff(present.mean(0)) < 0)
    fold_fast, fold_slow = fm[0] / fm[-1], sm.max() / sm.min()
    assert fold_fast > 4 and fold_slow < 1.6, (fold_fast, fold_slow)

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    ax.errorbar(dists, fm, yerr=fs, color=BLUE, marker='o', ms=7, capsize=4, lw=2)
    ax.set(xlabel='distance downwind of the source (m)', ylabel='bouts per minute', ylim=(0, 1.16 * fm[0]),
           xlim=(0, 6.5), title='Sensor with no lag')
    ax.grid(True, alpha=0.35)
    gam = present.mean(0)
    for j, (dx, dy, ha) in {0: (0.3, 0.02, 'left'), 3: (0.25, 0.09, 'left'), 6: (0.3, 0.1, 'right')}.items():
        ax.text(dists[j] + dx, fm[j] + dy * fm[0], f'signal {gam[j] * 100:.0f} %\nof the time', color=MUTED,
                fontsize=10.5, va='bottom' if j else 'center', ha=ha)
    bx.errorbar(dists, sm, yerr=ss, color=TEAL, marker='s', ms=7, capsize=4, lw=2)
    bx.set(xlabel='distance downwind of the source (m)', ylabel='bouts per minute', ylim=(0, 1.9 * sm.max()),
           xlim=(0, 6.5), title='Same plume through the 27 µm film')
    bx.grid(True, alpha=0.35)
    bx.text(0.3, 1.78 * sm.max(), f'The film counts slow swells, not whiffs:\na {fold_slow:.1f}-fold change '
            f'where the fast\nsensor sees {fold_fast:.1f}-fold. Note the scale.',
            color=MUTED, fontsize=10.5, va='top', ha='left')
    save(fig, 'm16-bout-rate-distance', 'Bout rate against distance from the source for a fast and a slow sensor',
         'Two panels of synthetic data from a puff model, on the plume axis, mean and spread of four runs of 150 '
         f'seconds. Left: a sensor with no lag counts about {fm[0]:.0f} bouts per minute at 0.5 metres from the source, '
         f'falling steadily to about {fm[-1]:.0f} at 6 metres, while the fraction of time with signal falls from '
         f'{present.mean(0)[0] * 100:.0f} to {present.mean(0)[-1] * 100:.0f} percent. Right: after a 27 micrometre film the count is '
         f'between {sm.min():.0f} and {sm.max():.0f} bouts per minute at every distance: a {fold_slow:.1f}-fold change '
         f'where the fast sensor sees a {fold_fast:.1f}-fold change.')
    return fm, sm


# ---------------------------------------------------------------- Stage B9
def read(name):
    with (BUILD / name).open() as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith('#')))


def column(rows, key):
    return np.array([float(r[key]) for r in rows])


def rising_rate(y, dt=b9.DT, sigma_s=0.5):
    """Smoothed derivative with falls set to zero: large during a bout, blind to baseline drift."""
    return np.maximum(np.gradient(smooth(y, sigma_s, dt), dt), 0.0)


def xcorr(x, y, dt=b9.DT, max_lag=6.0):
    """Normalised cross-correlation; positive lag means y follows x. Returns lags, curve and the peak lag."""
    x = x - x.mean(); y = y - y.mean()
    m = int(round(max_lag / dt))
    lags = np.arange(-m, m + 1)
    cc = np.array([np.dot(x[max(0, -k):x.size - max(0, k)], y[max(0, k):y.size - max(0, -k)]) for k in lags])
    cc = cc / max(np.linalg.norm(x) * np.linalg.norm(y), 1e-12)
    i = int(cc.argmax())
    shift = 0.0
    if 0 < i < cc.size - 1:
        shift = (cc[i - 1] - cc[i + 1]) / (2 * (cc[i - 1] - 2 * cc[i] + cc[i + 1]))
    return lags * dt, cc, (lags[i] + shift) * dt


def fit_unit(t, y):
    """Least-squares fit of gain, delay and diffusion time to a common-step record."""
    best = None
    for tau in np.arange(1.5, 8.01, 0.05):
        for delay in np.arange(0.0, 1.51, 0.02):
            model = np.where(t > delay, b9.base_response(np.maximum(t - delay, 0), 1.0, 1.0 / tau, terms=60), 0.0)
            gain = float(model @ y / (model @ model))
            err = float(((y - gain * model) ** 2).sum())
            if best is None or err < best[0]:
                best = (err, gain, delay, tau)
    return best[1:]


def lag_matching():
    step = read('b9-common-step.csv')
    ts = column(step, 'time_s')
    fits, t50 = {}, {}
    for u in 'abc':
        y = column(step, f'unit_{u}')
        fits[u] = fit_unit(ts, y)
        gain, delay, tau = fits[u]
        fine = np.arange(0, 30, 0.01)
        model = np.where(fine > delay, b9.base_response(np.maximum(fine - delay, 0), 1.0, 1.0 / tau), 0.0)
        t50[u] = float(fine[np.argmax(model >= 0.5)])
    print('fitted gain, delay, L2/D:', {u: tuple(round(v, 2) for v in fits[u]) for u in fits}, 't50', t50)
    assert abs(t50['b'] - t50['a']) < 0.2 and t50['c'] - t50['a'] > 1.0
    kern = {u: film_kernel(b9.DT, tau=fits[u][2], seconds=40.0, delay=fits[u][1]) for u in 'ac'}

    rows = read('b9-tandem.csv')
    expected = b9.BASELINE / b9.WIND
    lag, curves = {}, {}
    cut = 300                                                        # drop 30 s of filter start-up
    for station in (1, 2, 3):
        sel = [r for r in rows if int(r['station']) == station]
        a, b, c = (column(sel, f'unit_{u}') for u in 'abc')
        wind = column(sel, 'wind_m_s').mean()
        am = np.convolve(a, kern['c'])[:a.size][cut:]                # A through C's response
        cm = np.convolve(c, kern['a'])[:c.size][cut:]                # C through A's response
        for name, x, y in (('ab', a, b), ('ac', a, c), ('ac_matched', am, cm)):
            lags, cc, peak = xcorr(rising_rate(x), rising_rate(y))
            lag[station, name] = peak
            curves[station, name] = (lags, cc)
        lag[station, 'wind'] = wind
    print('lags (s):', {k: round(v, 2) for k, v in lag.items()})
    for station in (1, 2, 3):
        want = b9.BASELINE / lag[station, 'wind']
        assert abs(lag[station, 'ab'] / want - 1) < 0.25, (station, lag[station, 'ab'])
        assert lag[station, 'ac'] / want > 1.7, (station, lag[station, 'ac'])
        assert abs(lag[station, 'ac_matched'] / want - 1) < 0.25, (station, lag[station, 'ac_matched'])

    # Station 3 is off the axis: a short window often holds too few bouts to time anything.
    sel = [r for r in rows if int(r['station']) == 3]
    a, b = column(sel, 'unit_a'), column(sel, 'unit_b')
    total = a.size * b9.DT
    n = int(round(10.0 / b9.DT))
    starts = np.arange(0, a.size - n + 1, n)
    est = np.array([xcorr(rising_rate(a[s:s + n]), rising_rate(b[s:s + n]), max_lag=4.0)[2] for s in starts])
    good = np.abs(est / expected - 1) < 0.25
    onsets_a, onsets_b = bout_onsets(a, b9.DT, 0.5, 0.1), bout_onsets(b, b9.DT, 0.5, 0.1)
    grown = []                                                       # windows grown until each unit holds 3 bouts
    t0 = 0.0
    while True:
        t1 = t0 + 10.0
        while t1 <= total and min(((onsets_a >= t0) & (onsets_a < t1)).sum(),
                                  ((onsets_b >= t0) & (onsets_b < t1)).sum()) < 3:
            t1 += 5.0
        if t1 > total:
            break
        i0, i1 = int(round(t0 / b9.DT)), int(round(t1 / b9.DT))
        grown.append((t0, t1, xcorr(rising_rate(a[i0:i1]), rising_rate(b[i0:i1]), max_lag=4.0)[2]))
        t0 = t1
    grown_good = sum(abs(g[2] / expected - 1) < 0.25 for g in grown)
    print(f'station 3: {onsets_a.size} and {onsets_b.size} bouts in {total:.0f} s; 10 s windows {good.sum()}/{good.size} '
          f'within 25 %; windows grown to three bouts {grown_good}/{len(grown)}',
          [(int(g[0]), int(g[1]), round(g[2], 2)) for g in grown])
    assert good.mean() < 0.7 and grown_good == len(grown) >= 3

    fig = plt.figure(figsize=(10.5, 7.4), layout='constrained')
    axes = fig.subplot_mosaic([['step', 'xc'], ['win', 'win']], height_ratios=[1.15, 1])
    ax = axes['step']
    for u, color in (('a', TEAL), ('b', BLUE), ('c', ORANGE)):
        ax.plot(ts, column(step, f'unit_{u}'), color=color, lw=1.8,
                label=f'unit {u.upper()}: half-way at {t50[u]:.1f} s')
    ax.axhline(0.5, color=MUTED, lw=1.0, ls=(0, (5, 3)))
    ax.set(xlim=(-2, 16), xlabel='time after the common step (s)', ylabel='reading (arbitrary units)',
           title='Bench: one step to every inlet')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower right', fontsize=10.5)
    ax = axes['xc']
    for name, color, label in (('ab', BLUE, 'A and B, built alike'), ('ac', ORANGE, 'A and C, as logged'),
                               ('ac_matched', TEAL, 'A and C, lags matched')):
        lags, cc = curves[2, name]
        ax.plot(lags, cc, color=color, lw=2.0, label=f'{label}: {lag[2, name]:.1f} s')
    ax.axvline(expected, color=FG, lw=1.2, ls=(0, (5, 3)))
    ax.text(expected + 0.12, -0.36, f'baseline / wind = {expected:.1f} s', color=FG, fontsize=10.5, ha='left', va='center')
    ax.set(xlim=(-3, 6), ylim=(-0.45, 1.42), xlabel='lag of the downwind unit (s)', ylabel='cross-correlation of rising rate',
           title='Boom along the wind, 2 m downwind')
    ax.grid(True, alpha=0.35); ax.legend(loc='upper left', fontsize=10, ncols=1)
    ax = axes['win']
    tw = starts * b9.DT + 5.0
    ax.axhspan(0.75 * expected, 1.25 * expected, color=TEAL, alpha=0.13, lw=0)
    ax.axhline(expected, color=FG, lw=1.2, ls=(0, (5, 3)))
    ax.plot(tw, est, 'x', color=RED, ms=8, mew=2, label=f'fixed 10 s windows: {good.sum()} of {good.size} within 25 %')
    for k, (g0, g1, value) in enumerate(grown):
        ax.plot([g0 + 0.8, g1 - 0.8], [value, value], color=TEAL, lw=4, solid_capstyle='butt',
                label=f'windows grown to hold three bouts: {grown_good} of {len(grown)}' if k == 0 else None)
    ax.set(xlim=(0, total), ylim=(-4.4, 4.4), xlabel='time (s)', ylabel='lag estimate (s)',
           title='Parked 3 m downwind and 0.5 m off the axis, units A and B')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower left', fontsize=10.5, ncols=2)
    save(fig, 'b9-lag-matching', 'Stage B9: comparing arrival times at two units, and when the comparison misleads',
         'Three panels of synthetic data. Top left: the same vapour step given to three units. Units A and B reach '
         f'half of the final reading at {t50["a"]:.1f} and {t50["b"]:.1f} seconds; unit C, with a thicker film and a '
         f'longer inlet tube, at {t50["c"]:.1f} seconds. Top right: with the robot parked 2 metres downwind and the '
         'inlets 0.40 metres apart along a 0.40 metre per second wind, the cross-correlation of units A and B peaks '
         f'at {lag[2, "ab"]:.1f} seconds, as the wind predicts; A against C peaks at {lag[2, "ac"]:.1f} seconds; after each '
         f'record is filtered with the other unit\'s step response the peak returns to {lag[2, "ac_matched"]:.1f} '
         'seconds. Bottom: at a station off the plume axis, lag estimates from fixed 10 second windows scatter '
         f'between {est.min():.1f} and {est.max():.1f} seconds; only {good.sum()} of {good.size} fall within 25 percent of '
         f'the true value. Windows grown until each unit has recorded three bouts, between {min(g[1] - g[0] for g in grown):.0f} '
         f'and {max(g[1] - g[0] for g in grown):.0f} seconds long, give {grown_good} of {len(grown)} within 25 percent.')
    return lag, t50, (int(good.sum()), int(good.size), grown_good, len(grown))


def swapped_pair():
    """The slow unit upwind: its extra lag cancels most of the transit time (quoted in 'What to expect')."""
    rng = np.random.default_rng(940)
    plume = b9.fan_plume(42)                                         # same plume as station 2
    conc = b9.record(plume, [(2.0 - b9.BASELINE / 2, 0.0), (2.0 + b9.BASELINE / 2, 0.0)], 240.0)
    upwind_c = b9.respond(conc[:, 0], 'c', rng)
    downwind_a = b9.respond(conc[:, 1], 'a', rng)
    lag = xcorr(rising_rate(upwind_c), rising_rate(downwind_a))[2]
    print(f'slow unit upwind: apparent lag {lag:.2f} s, apparent wind {b9.BASELINE / lag:.1f} m/s')
    assert 0.03 < lag < 0.2, lag
    return lag


def wilson(k, n, z=1.96):
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def search_trials():
    trials = read('b9-trials.csv')
    paths = read('b9-trajectories.csv')
    assert abs(wilson(10, 10)[0] - 10 / (10 + 1.96 ** 2)) < 1e-9 and abs(wilson(10, 10)[0] - 0.72) < 0.005
    assert abs(wilson(20, 20)[0] - 0.84) < 0.005
    summary = {}
    for name, *_ in b9.CONDITIONS:
        sel = [r for r in trials if r['condition'] == name]
        k = sum(int(r['reached']) for r in sel)
        on = [float(r['path_m']) for r in sel if r['start'] == 'on_axis']
        summary[name] = (k, len(sel), float(np.median(on)))
    print('trials:', summary)
    assert summary['bout_slow'][0] == summary['bout_slow'][1] == 20
    assert summary['bout_slow_capped'][0] == 0 and summary['level_slow_capped'][0] > 0
    assert summary['level_slow'][0] < 20
    ratio = summary['bout_fast'][2] / summary['bout_slow'][2]
    assert 1.4 < ratio < 2.2, ratio

    # Faint time-averaged plume for orientation.
    gx = np.linspace(-1.0, 3.4, 111); gy = np.linspace(-1.5, 1.5, 76)
    gxx, gyy = np.meshgrid(gx, gy)
    plume = b9.fan_plume(77)
    mean = np.zeros_like(gxx)
    for _ in range(240):
        plume.run(0.5)
        mean += plume.conc(SOURCE[0] + gxx, gyy)

    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2), gridspec_kw={'width_ratios': [1.45, 1]})
    ax.imshow(mean, origin='lower', extent=(gx[0], gx[-1], gy[0], gy[-1]), cmap='magma', vmin=0,
              vmax=np.percentile(mean, 99.5), aspect='equal', alpha=0.5)
    shown = {}
    for name, color in (('bout_fast', ORANGE), ('bout_slow', TEAL)):
        ids = [r['trial'] for r in trials if r['condition'] == name and r['start'] == 'off_axis'][:2]
        shown[name] = ids
        for tid in ids:
            sel = [r for r in paths if r['trial'] == tid]
            ax.plot(column(sel, 'x_m'), column(sel, 'y_m'), color=color, lw=1.6, alpha=0.95)
    ax.add_patch(plt.Circle((0, 0), b9.REACH, fill=False, edgecolor=FG, lw=1.2, ls=(0, (4, 3))))
    ax.plot(0, 0, marker='*', color=FG, ms=15, mec=BG, ls='none')
    ax.plot(3.0, 0.8, marker='s', color=BLUE, ms=9, mec=BG, ls='none')
    ax.text(3.0, 1.0, 'start', color=BLUE, fontsize=10.5, ha='center')
    ax.text(0.0, -0.52, 'dish, with\n0.3 m circle', color=FG, fontsize=10.5, ha='center', va='top')
    ax.annotate('', xy=(0.4, 1.3), xytext=(-0.6, 1.3), arrowprops=dict(arrowstyle='-|>', color=FG, lw=1.4))
    ax.text(0.5, 1.3, 'wind 0.4 m/s', color=FG, fontsize=10.5, ha='left', va='center')
    ax.plot([], [], color=TEAL, lw=2, label='0.05 m/s: smear 0.13 m')
    ax.plot([], [], color=ORANGE, lw=2, label='0.30 m/s: smear 0.75 m')
    ax.legend(loc='lower right', fontsize=10.5)
    ax.set(xlim=(gx[0], gx[-1]), ylim=(gy[0], gy[-1]), xlabel='distance downwind of the dish (m)', ylabel='crosswind (m)',
           title='Two runs at each speed, bout rule')

    order = [('bout_slow', 'bouts, 0.05 m/s', TEAL), ('bout_fast', 'bouts, 0.30 m/s', ORANGE),
             ('level_slow', 'level, 0.05 m/s', PURPLE), ('bout_slow_capped', 'bouts, dish capped', TEAL),
             ('level_slow_capped', 'level, dish capped', PURPLE)]
    for i, (name, label, color) in enumerate(order):
        k, n, _ = summary[name]
        lo, hi = wilson(k, n)
        yb = len(order) - 1 - i
        bx.plot([lo, hi], [yb, yb], color=color, lw=2.2)
        bx.plot(k / n, yb, 'o', color=color, ms=9, mec=BG)
        bx.text(0.5, yb + 0.2, f'{label}: {k} of {n}', color=FG, fontsize=10.5, ha='center', va='bottom')
    bx.axhline(1.5, color=GRID, lw=1.0)
    bx.set(xlim=(-0.04, 1.04), ylim=(-0.5, len(order) - 0.25), yticks=[], xlabel='fraction of trials that reach the dish',
           title='Outcomes, with 95 % intervals')
    bx.grid(True, axis='x', alpha=0.35)
    save(fig, 'b9-search-trials', 'Stage B9: surge-and-cast trials in a synthetic fan-driven plume',
         'Two panels of synthetic data. Left: a map with the dish at the origin, wind from left to right and a faint '
         'time-averaged plume. From a start 3 metres downwind and 0.8 metres off the axis, two runs at 0.05 metres per '
         'second cast into the plume and climb it in short steps; two runs at 0.30 metres per second also arrive, '
         'with longer crosswind legs. Right: the fraction of trials reaching the dish with 95 percent Wilson '
         f'intervals. Bout rule at 0.05 metres per second: {summary["bout_slow"][0]} of {summary["bout_slow"][1]}. Bout '
         f'rule at 0.30: {summary["bout_fast"][0]} of {summary["bout_fast"][1]}. Level rule at 0.05: '
         f'{summary["level_slow"][0]} of {summary["level_slow"][1]}. With the dish capped, the bout rule arrives in '
         f'{summary["bout_slow_capped"][0]} of {summary["bout_slow_capped"][1]} trials and the level rule in '
         f'{summary["level_slow_capped"][0]} of {summary["level_slow_capped"][1]}, by drifting baseline alone.')
    return summary, ratio


def abreast_numbers():
    """Level and bout differences with the boom across the wind (quoted on the stage page, no figure)."""
    rows = read('b9-abreast.csv')
    out = {}
    for run in ('1', '2', '3', '4'):
        sel = [r for r in rows if r['run'] == run]
        a, b = column(sel, 'unit_a'), column(sel, 'unit_b')
        n = int(round(5.0 / b9.DT))
        higher = np.array([a[s:s + n].mean() > b[s:s + n].mean() for s in range(0, a.size - n + 1, n)])
        out[run] = (sel[0]['offset_m'], float(a.mean() - b.mean()), int(higher.sum()), higher.size,
                    bout_onsets(a, b9.DT, 0.5, 0.1).size, bout_onsets(b, b9.DT, 0.5, 0.1).size)
    print('abreast run: (offset, mean A-B, 5 s windows with A higher, windows, bouts A, bouts B):',
          {k: (v[0], round(v[1], 3), *v[2:]) for k, v in out.items()})
    return out


if __name__ == '__main__':
    corner = film_numbers()
    whiffs_and_blanks()
    spectrum_and_passbands(corner)
    bout_rate_against_distance()
    lag_matching()
    swapped_pair()
    search_trials()
    abreast_numbers()
