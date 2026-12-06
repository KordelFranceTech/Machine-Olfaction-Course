"""Figures for Module 14 (signal processing and features) and Module 15 (machine learning and domain shift).

Everything here is synthetic. Module 14 uses the plane-sheet diffusion model of the sensing film that stage B2
tests (27 um film, D = 3e-10 m2/s) plus white noise and a linear baseline drift. Module 15 uses an invented
four-element array whose sensitivities change from day to day. None of it is a measurement of any device.
"""
import numpy as np
from scipy.stats import chi2
from style import figure, save, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

# ------------------------------------------------------------------ the film as a filter (Module 14)
THICKNESS = 27e-6                      # m, 1 uL on 37 mm2
DIFFUSIVITY = 3.0e-10                  # m2/s, design value used in stage B2
L2_D = THICKNESS ** 2 / DIFFUSIVITY    # s
TAU = 4 / np.pi ** 2 * L2_D            # s, slowest diffusion mode of a film on an impermeable base
T_DEAD = TAU * np.log(4 / np.pi)       # s, dead time of the single-mode approximation
FS = 20.0                              # Hz, example sampling rate
DT = 1 / FS
WORDS = {2: 'two', 3: 'three', 4: 'four', 5: 'five'}

assert abs(L2_D - 2.43) < 0.005
assert abs(TAU - 0.985) < 0.005 and abs(T_DEAD - 0.238) < 0.005
assert abs((T_DEAD + TAU * np.log(10)) / L2_D - 1.03) < 0.005          # the t90 = 1.03 L2/D of stage B2
assert abs(4 / np.pi ** 2 * (135e-6) ** 2 / DIFFUSIVITY - 24.6) < 0.1   # the 5 uL film
assert abs(1 / (2 * np.pi * TAU) - 0.16) < 0.005                        # corner frequency, Hz


def film_step(t, l2_d=L2_D, terms=200):
    """Fraction of the final concentration at the base of the film, a time t after a step at its top."""
    t = np.atleast_1d(np.asarray(t, float))
    x = np.maximum(t, 0)[:, None] / l2_d
    n = np.arange(terms)
    series = ((-1.0) ** n / (2 * n + 1)) * np.exp(-((2 * n + 1) ** 2) * np.pi ** 2 * x / 4)
    return np.where(t > 0, np.clip(1 - 4 / np.pi * series.sum(axis=1), 0, 1), 0.0)


_fine = np.arange(0, 6, 0.005)
assert abs((film_step(_fine) - film_step(_fine - 0.3)).max() - 0.22) < 0.005     # a 0.3 s whiff peaks at 22 % of the plateau
_rise = _fine[film_step(_fine) >= 0.9][0] - _fine[film_step(_fine) >= 0.1][0]
assert abs(_rise / TAU - 2.2) < 0.05                                             # 10-90 % rise time, about 2.2 tau
# Worked numbers quoted in Module 14
assert abs(np.hypot(0.2, 0.1) - 0.224) < 0.001                                   # u(r) for x = 12.0(2), b = 10.0(1) uA
assert abs(np.hypot(0.2 / 10, 12 * 0.1 / 10 ** 2) - 0.0233) < 0.0001             # u(q) for q = x/b - 1 = 0.200
assert abs(0.5 * 0.3 - 0.15) < 1e-12 and abs(2.5 * 0.3 - 0.75) < 1e-12           # smear at 0.3 m/s: filter, film


def film_output(c):
    """Response of the film to a concentration sequence c held constant over each sample interval."""
    k = np.arange(c.size + 1)
    step = film_step(k * DT)
    return np.convolve(c, np.diff(step))[:c.size]


def ema(x, tau_f, start=None):
    """Causal exponential moving average with time constant tau_f, started at the first sample."""
    alpha = 1 - np.exp(-DT / tau_f)
    z = np.empty_like(x, dtype=float)
    z[0] = x[0] if start is None else start
    for k in range(1, x.size):
        z[k] = z[k - 1] + alpha * (x[k] - z[k - 1])
    return z


def response_features():
    rng = np.random.default_rng(141)
    t = np.arange(-20, 60, DT)
    exposure = ((t >= 0) & (t < 30)).astype(float)
    amplitude, drift, sigma = 20.0, 0.04, 0.3                    # nA, nA/s, nA
    clean = amplitude * film_output(exposure)
    y = 40.0 + drift * (t + 20) + clean + sigma * rng.standard_normal(t.size)

    # Everything below uses only samples that precede the moment it is reported.
    tau_f = 0.3
    z = ema(y, tau_f)
    dz = np.r_[0.0, np.diff(z)] / DT
    blank = t < -1.0
    d_sigma = dz[blank & (t > -15)].std(ddof=1)
    threshold = 5 * d_sigma
    onset = t[(t > -1) & (dz > threshold)][0]
    pre = (t >= onset - 16) & (t < onset - 1)
    slope, intercept = np.polyfit(t[pre], y[pre], 1)
    held = y[(t >= onset - 6) & (t < onset - 1)].mean()
    base_line = intercept + slope * t
    plateau_win = (t >= 15) & (t < 30)
    plateau = (y[plateau_win] - base_line[plateau_win]).mean()
    plateau_held = (y[plateau_win] - held).mean()
    peak_slope = dz[(t > 0) & (t < 5)].max()
    r = y - base_line
    t90 = t[(t > 0) & (ema(r, tau_f) >= 0.9 * plateau)][0]
    print(f'm14 features: onset {onset:.2f} s, peak slope {peak_slope:.1f} nA/s, t90 {t90:.2f} s, plateau '
          f'{plateau:.2f} nA, plateau with held baseline {plateau_held:.2f} nA, drift fit {slope:.3f} nA/s')
    assert 0.15 < onset < 0.6, onset
    assert round(plateau, 1) == 20.0 and round(plateau_held, 1) == 21.1, (plateau, plateau_held)   # quoted in Module 14
    assert 2.3 < t90 < 3.3, t90

    fig, (ax, bx) = figure(2, 1, size=(10.5, 7.0), sharex=True, gridspec_kw={'height_ratios': [1.75, 1]})
    ax.axvspan(0, 30, color=GRID, alpha=0.35, lw=0)
    ax.text(15, 66.3, 'vapour on', color=MUTED, fontsize=11, ha='center')
    ax.plot(t, y, color=TEAL, lw=1.3, label='signal, sampled at 20 Hz')
    ax.plot(t[t >= onset - 16], base_line[t >= onset - 16], color=ORANGE, lw=1.8, ls=(0, (5, 3)),
            label='baseline: line fitted to the blank\nbefore the onset, carried forward')
    ax.plot([onset - 6, 30], [held, held], color=MUTED, lw=1.4, ls=(0, (2, 3)), label='baseline held at its last value')
    ax.axvline(onset, color=PURPLE, lw=1.5)
    ax.text(onset - 0.6, 47.0, f'onset flagged\n{onset:.2f} s after arrival', color=PURPLE, fontsize=10.5, ha='right', va='center')
    y90 = base_line[np.abs(t - t90).argmin()] + 0.9 * plateau
    ax.plot([t90], [y90], 'o', color=FG, ms=7)
    ax.annotate(f'90 % at {t90:.1f} s: film 2.5 s\nplus the smoothing filter', xy=(t90, y90), xytext=(5.5, 46.0), color=FG, fontsize=10.5, va='center',
                arrowprops=dict(arrowstyle='-', color=FG, lw=1.0))
    mid = 22.5
    b_mid = intercept + slope * mid
    ax.annotate('', xy=(mid, b_mid + plateau), xytext=(mid, b_mid), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=1.6))
    ax.text(mid - 0.7, b_mid + 0.62 * plateau, f'plateau {plateau:.1f} nA\n(mean of 15–30 s\nabove the baseline)', color=ORANGE,
            fontsize=10.5, va='center', ha='right')
    ax.text(32.5, 55.0, f'held baseline would read\n{plateau_held:.1f} nA: drift counted as signal', color=MUTED, fontsize=10.5, va='center')
    ax.set(ylabel='signal (nA)', ylim=(37, 68), title='One exposure, four features, no sample from the future')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper left', fontsize=10)

    bx.axvspan(0, 30, color=GRID, alpha=0.35, lw=0)
    bx.plot(t, dz, color=BLUE, lw=1.4)
    bx.axhline(threshold, color=PURPLE, lw=1.3, ls=(0, (5, 3)))
    bx.text(59.5, threshold + 0.8, 'threshold: five standard deviations of the blank', color=PURPLE, fontsize=10.5, ha='right')
    bx.axvline(onset, color=PURPLE, lw=1.5)
    bx.annotate(f'peak slope {peak_slope:.0f} nA/s', xy=(t[(t > 0) & (t < 5)][dz[(t > 0) & (t < 5)].argmax()], peak_slope),
                xytext=(6.0, peak_slope - 3.5), color=BLUE, fontsize=10.5, arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.0))
    bx.set(xlabel='time after the vapour reaches the film (s)', ylabel='smoothed slope (nA/s)', xlim=(-20, 60),
           ylim=(-17, 17))
    bx.grid(True, alpha=0.3)
    save(fig, 'm14-response-features', 'One synthetic response with its baseline, onset, slope and plateau features',
         'Two stacked panels of synthetic data sharing a time axis. Top: a signal sampled at 20 hertz sits on a '
         'baseline near 40 nanoamperes that drifts upward at 0.04 nanoamperes per second, rises by 20 nanoamperes '
         'while vapour is present from 0 to 30 seconds, then recovers. A line fitted to the blank before the onset '
         f'and carried forward gives a plateau of {plateau:.1f} nanoamperes; holding the baseline at its last value '
         f'gives {plateau_held:.1f}. The onset is flagged {onset:.2f} seconds after the vapour arrives and the '
         f'response reaches 90 percent at {t90:.1f} seconds. Bottom: the causally smoothed slope crosses a threshold '
         f'of five blank standard deviations at the onset and peaks near {peak_slope:.0f} nanoamperes per second.')
    return dict(onset=onset, plateau=plateau, plateau_held=plateau_held, t90=t90, peak_slope=peak_slope)


def moving_average(x, m):
    """Causal moving average of the last m samples (shorter at the start)."""
    c = np.cumsum(np.r_[0.0, x])
    k = np.arange(1, x.size + 1)
    lo = np.maximum(k - m, 0)
    return (c[k] - c[lo]) / (k - lo)


def filter_tradeoff():
    rng = np.random.default_rng(142)
    # Check the two closed forms by simulation: residual noise and delay of a ramp.
    noise = rng.standard_normal(400000)
    ramp = np.arange(4000) * DT
    for m in (5, 21, 81):
        alpha = 2 / (m + 1)
        tau_f = -DT / np.log(1 - alpha)
        ma_noise = moving_average(noise, m)[m:].std()
        ema_noise = ema(noise, tau_f)[10 * m:].std()
        assert abs(ma_noise - m ** -0.5) < 0.02 * m ** -0.5, (m, ma_noise)
        assert abs(ema_noise - m ** -0.5) < 0.03 * m ** -0.5, (m, ema_noise)
        delay = (m - 1) / (2 * FS)
        assert abs((ramp - moving_average(ramp, m))[-1] - delay) < 1e-6
        assert abs((ramp - ema(ramp, tau_f))[-1] - delay) < 1e-3
    assert abs((21 - 1) / (2 * FS) - 0.5) < 1e-12 and abs(21 ** -0.5 - 0.218) < 0.001

    t = np.arange(-10, 14, DT)
    clean = film_output((t >= 0).astype(float))
    y = clean + 0.08 * rng.standard_normal(t.size)
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2), gridspec_kw={'width_ratios': [1.35, 1]})
    ax.plot(t, y, color=GRID, lw=1.0, label='raw samples')
    ax.plot(t, clean, color=FG, lw=1.4, ls=(0, (2, 2)), label='noise-free film response')
    crossings = {}
    for m, color in [(5, TEAL), (21, BLUE), (81, ORANGE)]:
        z = moving_average(y, m)
        crossings[m] = t[(t > -1) & (z >= 0.5)][0]
        ax.plot(t, z, color=color, lw=2.0, label=f'causal average, {m} samples: delay {(m - 1) / (2 * FS):.1f} s')
    centred = np.convolve(y, np.ones(81) / 81, mode='same')
    ax.plot(t[40:-40], centred[40:-40], color=RED, lw=1.6, ls=(0, (5, 3)), label='centred average, 81 samples')
    ax.axvline(0, color=MUTED, lw=1.0)
    ax.annotate('rises before\nthe vapour arrives', xy=(-1.0, 0.13), xytext=(-3.8, 0.45), color=RED, fontsize=10.5,
                arrowprops=dict(arrowstyle='-', color=RED, lw=1.0), va='center')
    ax.set(xlabel='time after the vapour reaches the film (s)', ylabel='fraction of the final response', xlim=(-4, 8),
           ylim=(-0.25, 1.75), title='Smoothing a step')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper left', fontsize=9.8)
    half = t[(t > -1) & (clean >= 0.5)][0]
    print('m14 filter: half-rise of the film at', round(half, 2), 's; filtered traces cross half at',
          {m: round(v, 2) for m, v in crossings.items()})
    assert crossings[5] < crossings[21] < crossings[81]

    ms = np.arange(1, 400)
    bx.loglog(ms ** -0.5, np.maximum((ms - 1) / (2 * FS), 1e-3), color=FG, lw=2.2,
              label='moving average of M samples,\nor exponential average with α = 2/(M + 1)')
    for m, color in [(5, TEAL), (21, BLUE), (81, ORANGE)]:
        bx.loglog(m ** -0.5, (m - 1) / (2 * FS), 'o', color=color, ms=10)
        bx.annotate(f'M = {m}', (m ** -0.5, (m - 1) / (2 * FS)), xytext=(9, 5), textcoords='offset points', color=color,
                    fontsize=11)
    bx.set(xlabel='noise left after filtering (fraction of raw)', ylabel='delay added (s)', xlim=(0.06, 1.0), ylim=(0.02, 6),
           title='The cost at 20 Hz')
    bx.set_xticks([0.1, 0.2, 0.5, 1.0], labels=['0.1', '0.2', '0.5', '1'])
    bx.set_xticks([], minor=True)
    bx.set_yticks([0.1, 1], labels=['0.1', '1'])
    bx.grid(True, which='both', alpha=0.3)
    bx.legend(loc='lower left', fontsize=9.8)
    bx.text(0.93, 3.6, 'half the noise,\nfour times the delay', color=MUTED, fontsize=10.5, ha='right', va='center')
    save(fig, 'm14-filter-tradeoff', 'Delay added by a causal smoothing filter against the noise it removes',
         'Two panels of synthetic data. Left: a noisy step response of the film, sampled at 20 hertz, smoothed by '
         'causal moving averages of 5, 21 and 81 samples, which delay it by 0.1, 0.5 and 2.0 seconds. A centred '
         '81-sample average, drawn dashed, has no delay but starts to rise two seconds before the vapour arrives, '
         'because it uses samples from the future. Right: on logarithmic axes, the delay added against the fraction '
         'of white noise left. A moving average of M samples and an exponential average with alpha equal to 2 over '
         'M plus 1 lie on the same curve: noise falls as one over the square root of M and delay grows as M minus 1 '
         'over twice the sampling rate, so halving the noise costs about four times the delay.')
    return crossings


def deconvolution():
    rng = np.random.default_rng(143)
    t = np.arange(0, 24, DT)
    whiffs = [(2.0, 0.4), (3.0, 0.3), (4.2, 0.8), (9.0, 0.3), (9.8, 0.5), (11.0, 0.3), (15.0, 1.5), (17.5, 0.4)]
    c = np.zeros_like(t)
    for start, length in whiffs:
        c[(t >= start) & (t < start + length)] = 1.0
    sigma = 0.01
    y = film_output(c) + sigma * rng.standard_normal(t.size)

    tau_f = 0.15
    z = ema(y, tau_f)
    estimate = z + TAU * np.r_[0.0, np.diff(z)] / DT
    alpha = 1 - np.exp(-DT / tau_f)
    r = TAU / DT
    predicted = np.sqrt(alpha ** 2 * (1 + r) ** 2 + alpha * (1 - alpha - alpha * r) ** 2 / (2 - alpha))
    blank = rng.standard_normal(200000)                          # the same estimator applied to noise alone
    zb = ema(blank, tau_f)
    gain = (zb + TAU * np.r_[0.0, np.diff(zb)] / DT)[200:].std()

    def count(x, up, down):
        """Events counted with hysteresis: one event each time x rises above `up` after being below `down`."""
        n, armed = 0, True
        for v in x:
            if armed and v > up:
                n, armed = n + 1, False
            elif not armed and v < down:
                armed = True
        return n
    n_true, n_raw, n_est = count(c, 0.5, 0.5), count(y, 0.25, 0.15), count(estimate, 0.6, 0.4)
    print(f'm14 deconvolution: noise gain measured {gain:.2f}, predicted {predicted:.2f}, tau/tau_f {TAU / tau_f:.2f}; '
          f'whiffs true {n_true}, raw: {n_raw}, deconvolved: {n_est}; raw peak {y.max():.2f}')
    assert n_true == len(whiffs) == 8 and n_est == n_true and n_raw < n_true, (n_true, n_raw, n_est)
    assert abs(gain / predicted - 1) < 0.03, (gain, predicted)
    assert abs(predicted / (TAU / tau_f) - 1) < 0.15

    fig, axes = figure(3, 1, size=(10.5, 7.2), sharex=True)
    ax, bx, cx = axes
    ax.fill_between(t, 0, c, step='post', color=ORANGE, alpha=0.85, lw=0)
    ax.set(ylabel='vapour at\nthe film', ylim=(-0.15, 1.3), yticks=[0, 1],
           title=f'Eight whiffs in, {WORDS[n_raw]} bumps out of the film, eight back after deconvolution')
    bx.plot(t, y, color=TEAL, lw=1.6)
    bx.set(ylabel='film output\n(τ = 1.0 s)', ylim=(-0.15, 1.3), yticks=[0, 1])
    bx.text(23.8, 1.0, f'noise {sigma:.2f}', color=TEAL, fontsize=10.5, ha='right')
    cx.plot(t, estimate, color=BLUE, lw=1.4)
    cx.axhline(0.6, color=MUTED, lw=1.0, ls=(0, (5, 3)))
    cx.axhline(0.4, color=MUTED, lw=1.0, ls=(0, (5, 3)))
    cx.text(0.2, 1.62, 'dashed: count a whiff above 0.6, re-arm below 0.4', color=MUTED, fontsize=10.5, ha='left')
    cx.text(23.8, 1.62, f'noise {sigma * gain:.2f}: {gain:.0f} times larger', color=BLUE, fontsize=10.5, ha='right')
    cx.set(ylabel='deconvolved\nestimate', ylim=(-0.3, 1.95), yticks=[0, 1], xlabel='time (s)', xlim=(0, 24))
    for a in axes:
        a.grid(True, alpha=0.3)
    save(fig, 'm14-deconvolution', 'Deconvolving a slow film response recovers short whiffs and amplifies noise',
         'Three stacked panels of synthetic data on one time axis of 24 seconds. Top: the vapour arrives as eight '
         'whiffs between 0.3 and 1.5 seconds long. Middle: the output of a film with a one-second time constant '
         f'merges them into {WORDS[n_raw]} slow bumps that never reach full height, with noise of {sigma:.2f}. Bottom: the '
         'estimate formed from the smoothed output plus its slope times the film time constant shows all eight '
         f'whiffs at nearly full height, a quarter of a second late, with noise about {gain:.0f} times larger.')
    return dict(gain=gain, predicted=predicted, raw=n_raw)


# ------------------------------------------------------------------ a drifting four-element array (Module 15)
CLASSES = ['ethanol', 'acetone', 'humid air']
CLASS_COLOURS = [TEAL, ORANGE, BLUE]
# Mean response of elements 1-4 to each class on day 1, arbitrary units. Elements 1 and 2 are a redundant pair.
PATTERN = np.array([[1.00, 1.00, 1.30, 0.80],
                    [1.15, 1.15, 0.95, 1.05],
                    [0.85, 0.85, 1.45, 1.10]])
UNKNOWN = np.array([1.20, 1.20, 1.25, 0.40])           # isopropanol: never shown to the model
AGEING = np.array([0.012, 0.015, 0.070, 0.035])        # fractional loss of sensitivity per day, by element
DAYS, PER_CLASS, WINDOWS, STANDARDS = 10, 8, 10, 4
DAY_SD, DOSE_SD, EXPOSURE_SD, WINDOW_SD = 0.06, 0.10, 0.08, 0.015
TRAIN_DAYS = 3
LABEL_OFFSETS = [(1.8, -2.6), (-0.6, 2.7), (1.6, 2.0)]    # where the class names sit in the cluster figure
CAMPAIGNS = 20
D2_LIMIT = chi2.ppf(0.99, 4)
assert abs(D2_LIMIT - 13.28) < 0.005
assert abs(0.05 ** 0.25 - 0.473) < 0.001               # four right out of four: one-sided 95 % lower bound
assert abs(1 / (1 + np.exp(-2)) - 0.88) < 0.005        # a gap of 4 in squared distance: odds e^2 to 1


def campaign(seed):
    """One synthetic measurement campaign: ten days, each with standards, three known classes and one unknown."""
    rng = np.random.default_rng(seed)
    gains = np.exp(-AGEING * np.arange(DAYS)[:, None] + DAY_SD * rng.standard_normal((DAYS, 4)))

    def exposure(pattern, d):
        return pattern * gains[d] * (1 + DOSE_SD * rng.standard_normal()) + EXPOSURE_SD * rng.standard_normal(4)
    centres, label, day, standard = [], [], [], []
    for d in range(DAYS):
        standard.append(np.mean([exposure(PATTERN[0], d) for _ in range(STANDARDS)], axis=0))
        for k in range(4):
            for _ in range(PER_CLASS):
                centres.append(exposure(PATTERN[k] if k < 3 else UNKNOWN, d)); label.append(k); day.append(d)
    centres = np.array(centres)
    windows = centres[:, None, :] + WINDOW_SD * rng.standard_normal((len(centres), WINDOWS, 4))
    return dict(x=windows.mean(1), windows=windows, label=np.array(label), day=np.array(day),
                standard=np.array(standard))


def fit(x, y):
    """Class means and one pooled covariance: a linear discriminant."""
    mu = np.array([x[y == k].mean(0) for k in range(3)])
    resid = np.vstack([x[y == k] - mu[k] for k in range(3)])
    return mu, np.linalg.inv(resid.T @ resid / (len(resid) - 3))


def distances(model, x):
    """Squared Mahalanobis distance from each row of x to each class mean."""
    mu, precision = model
    diff = x[:, None, :] - mu[None]
    return np.einsum('nki,ij,nkj->nk', diff, precision, diff)


def nearest_neighbour(x_train, y_train, x):
    m, s = x_train.mean(0), x_train.std(0)                  # scaling constants from the training rows only
    a, b = (x_train - m) / s, (x - m) / s
    return y_train[((b[:, None, :] - a[None]) ** 2).sum(-1).argmin(1)]


def split_scores(c, rng):
    """Accuracy of a linear and a nearest-neighbour model under four ways of holding data out."""
    known = c['label'] < 3
    w = c['windows'][known]
    n = len(w)
    x = w.reshape(n * WINDOWS, 4)
    y = np.repeat(c['label'][known], WINDOWS); day = np.repeat(c['day'][known], WINDOWS)
    expo = np.repeat(np.arange(n), WINDOWS)
    rows = np.arange(len(x))

    def both(train, test):
        return ((distances(fit(x[train], y[train]), x[test]).argmin(1) == y[test]).mean(),
                (nearest_neighbour(x[train], y[train], x[test]) == y[test]).mean())
    out = {}
    out['windows'] = np.mean([both(np.setdiff1d(rows, f), f) for f in np.array_split(rng.permutation(len(x)), 5)], axis=0)
    out['exposures'] = np.mean([both(~np.isin(expo, g), np.isin(expo, g))
                                for g in np.array_split(rng.permutation(n), 5)], axis=0)
    out['days'] = np.mean([both(day != d, day == d) for d in range(DAYS)], axis=0)
    out['later'] = np.array(both(day < TRAIN_DAYS, day >= TRAIN_DAYS))
    return out


def frozen_model(c):
    known = (c['label'] < 3) & (c['day'] < TRAIN_DAYS)
    return fit(c['x'][known], c['label'][known])


def split_accuracy(campaigns):
    rng = np.random.default_rng(151)
    scores = [split_scores(c, rng) for c in campaigns]
    keys = ['windows', 'exposures', 'days', 'later']
    names = ['random windows', 'whole exposures', 'whole days,\none at a time', 'days 4–10 after\ntraining on 1–3']
    mean = np.array([np.mean([s[k] for s in scores], axis=0) for k in keys])        # split x model
    low = np.array([np.min([s[k] for s in scores], axis=0) for k in keys])
    high = np.array([np.max([s[k] for s in scores], axis=0) for k in keys])
    print('m15 splits (linear, nearest neighbour):', dict(zip(keys, (100 * mean).round(1).tolist())))
    assert mean[0, 1] > 0.995 and mean[1, 1] < 0.92, mean[:, 1]                    # memorising model: 100 % on random windows
    assert abs(mean[0, 0] - mean[1, 0]) < 0.02, mean[:, 0]
    assert mean[3, 0] < mean[2, 0] - 0.08 and mean[3, 1] < mean[2, 1] - 0.08, mean  # predicting forward is harder
    assert (100 * mean).round().astype(int).tolist() == [[94, 100], [93, 89], [92, 87], [77, 75]], mean

    fig, ax = figure(size=(10.5, 5.4))
    pos = np.arange(4)
    for j, (label, color, shift) in enumerate([('linear discriminant (12 means, one covariance)', TEAL, -0.19),
                                               ('nearest neighbour (remembers every training window)', ORANGE, 0.19)]):
        ax.bar(pos + shift, 100 * mean[:, j], width=0.36, color=color, label=label,
               yerr=100 * np.array([mean[:, j] - low[:, j], high[:, j] - mean[:, j]]), ecolor=FG, capsize=4,
               error_kw=dict(lw=1.3))
        for p, v, h in zip(pos, mean[:, j], high[:, j]):
            ax.text(p + shift, 100 * h + 1.2, f'{100 * v:.0f} %', ha='center', color=color, fontsize=11.5)
    ax.axhline(100 / 3, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    ax.text(4.02, 100 / 3 + 1.5, 'guessing', color=MUTED, fontsize=10.5, ha='right')
    ax.set_xticks(pos, labels=names)
    ax.set(ylabel='accuracy on held-out windows (%)', ylim=(0, 136), xlim=(-0.55, 4.08), yticks=[0, 20, 40, 60, 80, 100],
           title='Same data, same models, four ways to hold data out')
    ax.set_xlabel('what was held out for testing', labelpad=8)
    ax.grid(True, axis='y', alpha=0.3)
    ax.legend(loc='upper left', fontsize=10.5)
    save(fig, 'm15-split-accuracy', 'Accuracy of two classifiers under four ways of splitting synthetic drifting data',
         'Bar chart of synthetic data from a four-element array measured on ten days, eight exposures per class per '
         'day, ten windows per exposure, averaged over twenty simulated campaigns with bars showing the range. '
         f'Holding out random windows: linear discriminant {100 * mean[0, 0]:.0f} percent, nearest neighbour '
         f'{100 * mean[0, 1]:.0f} percent. Holding out whole exposures: {100 * mean[1, 0]:.0f} and '
         f'{100 * mean[1, 1]:.0f} percent. Holding out whole days one at a time: {100 * mean[2, 0]:.0f} and '
         f'{100 * mean[2, 1]:.0f} percent. Training on days 1 to 3 and testing on days 4 to 10: '
         f'{100 * mean[3, 0]:.0f} and {100 * mean[3, 1]:.0f} percent. Guessing among three classes gives 33 percent.')
    return mean


def cluster_drift(campaigns):
    frozen, corrected = [], []
    for c in campaigns:
        model = frozen_model(c)
        reference = c['standard'][:TRAIN_DAYS].mean(0)
        known = c['label'] < 3
        f, g = [], []
        for d in range(DAYS):
            test = known & (c['day'] == d)
            f.append((distances(model, c['x'][test]).argmin(1) == c['label'][test]).mean())
            gain = c['standard'][d] / reference                   # one number per element, from that day's standards
            g.append((distances(model, c['x'][test] / gain).argmin(1) == c['label'][test]).mean())
        frozen.append(f); corrected.append(g)
    frozen, corrected = np.array(frozen), np.array(corrected)
    fm, cm = frozen.mean(0), corrected.mean(0)
    print('m15 frozen by day   ', (100 * fm).round(0).tolist())
    print('m15 corrected by day', (100 * cm).round(0).tolist())
    assert round(100 * fm[0]) == 99 and round(100 * fm[-1]) == 61, fm               # quoted in Module 15
    assert round(100 * cm[TRAIN_DAYS:].min()) == 91 and round(100 * cm[TRAIN_DAYS:].max()) == 95, cm
    assert round(100 * (1 - fm[7:].mean())) == 34, fm                                 # misclassified on days 8 to 10

    # Two-dimensional view in which the frozen model's distance is ordinary distance: whiten, then take the
    # plane through the three class means.
    c = campaigns[0]
    mu, precision = frozen_model(c)
    whiten = np.linalg.cholesky(precision).T                     # (whiten @ v) . (whiten @ v) = v' precision v
    centre = mu.mean(0)
    basis = np.linalg.svd((mu - centre) @ whiten.T, full_matrices=False)[2][:2]

    def project(x):
        return (x - centre) @ whiten.T @ basis.T
    pm = project(mu)
    shown = [(0, 'o', 26, True, 'day 1'), (5, 's', 30, False, 'day 6'), (9, '^', 36, False, 'day 10')]
    points = {(d, k): project(c['x'][(c['label'] == k) & (c['day'] == d)]) for d, *_ in shown for k in range(3)}
    everything = np.vstack(list(points.values()))
    lo, hi = np.array([-8.6, -6.3]), np.array([6.6, 4.6])
    assert (everything > lo + 0.3).all() and (everything < hi - 0.3).all(), (everything.min(0), everything.max(0))

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9), gridspec_kw={'width_ratios': [1.5, 1]})
    gx, gy = np.meshgrid(np.linspace(lo[0], hi[0], 400), np.linspace(lo[1], hi[1], 400))
    dist = np.array([(gx - m[0]) ** 2 + (gy - m[1]) ** 2 for m in pm])
    for i, j in ((0, 1), (1, 2), (0, 2)):                        # boundary between classes i and j, where k is farther
        k = 3 - i - j
        ax.contour(gx, gy, np.ma.masked_where(dist[k] < np.minimum(dist[i], dist[j]), dist[i] - dist[j]), levels=[0],
                   colors=[MUTED], linewidths=1.3, linestyles=[(0, (5, 3))])
    for d, marker, size, filled, _ in shown:
        for k in range(3):
            q = points[(d, k)]
            ax.scatter(q[:, 0], q[:, 1], marker=marker, s=size, linewidths=1.4, alpha=0.9,
                       facecolors=CLASS_COLOURS[k] if filled else 'none', edgecolors=CLASS_COLOURS[k])
    for k in range(3):
        path = project(PATTERN[k] * np.exp(-AGEING * np.arange(DAYS)[:, None]))
        ax.plot(path[:, 0], path[:, 1], color=CLASS_COLOURS[k], lw=1.8)
        ax.annotate('', xy=path[-1], xytext=path[-2], arrowprops=dict(arrowstyle='-|>', color=CLASS_COLOURS[k], lw=1.8))
    for _, marker, size, filled, label in shown:
        ax.scatter([], [], marker=marker, s=size, facecolors=FG if filled else 'none', edgecolors=FG, linewidths=1.4, label=label)
    ax.plot([], [], color=MUTED, lw=1.3, ls=(0, (5, 3)), label='boundaries learned on days 1–3')
    ax.set(xlabel='first discriminant axis', ylabel='second discriminant axis', xlim=(lo[0], hi[0]), ylim=(lo[1], hi[1]),
           title='The classes move; the boundaries do not')
    ax.set_aspect('equal')
    ax.grid(True, alpha=0.3)
    for k, (dx, dy) in enumerate(LABEL_OFFSETS):
        ax.text(pm[k, 0] + dx, pm[k, 1] + dy, CLASSES[k], color=CLASS_COLOURS[k], fontsize=12, ha='center', va='center')
    ax.legend(loc='lower center', fontsize=9.6, ncol=4, columnspacing=1.0, handletextpad=0.4)

    days = np.arange(1, DAYS + 1)
    bx.axvspan(0.5, TRAIN_DAYS + 0.5, color=GRID, alpha=0.4, lw=0)
    bx.text((TRAIN_DAYS + 1) / 2, 72, 'training\ndays', color=MUTED, fontsize=10.5, ha='center', va='center')
    for runs_by_day, color in ((frozen, RED), (corrected, TEAL)):          # shaded: 10th to 90th percentile of campaigns
        bx.fill_between(days, *(100 * np.percentile(runs_by_day, [10, 90], axis=0)), color=color, alpha=0.2, lw=0)
    bx.plot(days, 100 * fm, 'o-', color=RED, label='frozen model')
    bx.plot(days, 100 * cm, 's-', color=TEAL, label='each element divided by the gain\nits standards show that day')
    bx.axhline(100 / 3, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    bx.text(10.4, 100 / 3 + 1.5, 'guessing', color=MUTED, fontsize=10.5, ha='right')
    bx.set(xlabel='day', ylabel='exposures classified correctly (%)', xlim=(0.5, 10.5), ylim=(20, 103), xticks=days,
           title='What a daily standard buys')
    bx.grid(True, alpha=0.3)
    bx.legend(loc='lower left', fontsize=9.6, bbox_to_anchor=(0.0, 0.16))
    save(fig, 'm15-cluster-drift', 'Class clusters of a synthetic array drifting across fixed decision boundaries',
         'Two panels of synthetic data. Left: exposures of ethanol, acetone and humid air from one simulated campaign, '
         'plotted on the two discriminant axes of a model trained on days 1 to 3, in units of within-class standard '
         'deviations. On day 1 each class sits inside its own region. By day 6 and day 10 all three clusters have '
         'moved several standard deviations along curved paths, and many points lie across the fixed boundaries. '
         'Right: accuracy by day, averaged over twenty campaigns, with the 10th to 90th percentile shaded. The frozen model falls from '
         f'{100 * fm[0]:.0f} percent on day 1 to {100 * fm[-1]:.0f} percent on day 10. Dividing each element by the gain '
         f'measured that day on four ethanol standards keeps accuracy between {100 * cm[TRAIN_DAYS:].min():.0f} and '
         f'{100 * cm[TRAIN_DAYS:].max():.0f} percent on days 4 to 10.')
    return fm, cm


def abstention(campaigns):
    d_new, d_late, d_unknown = [], [], []
    late_min, late_gap, late_right = [], [], []
    unknown_as = np.zeros(3, int)
    for c in campaigns:
        train = (c['label'] < 3) & (c['day'] < TRAIN_DAYS)
        x, y = c['x'][train], c['label'][train]
        for fold in np.array_split(np.random.default_rng(152).permutation(len(x)), 6):   # exposures the model has not seen
            d_new += list(distances(fit(np.delete(x, fold, 0), np.delete(y, fold)), x[fold]).min(1))
        model = frozen_model(c)
        unknown = (c['label'] == 3) & (c['day'] < TRAIN_DAYS)
        du = distances(model, c['x'][unknown])
        d_unknown += list(du.min(1)); unknown_as += np.bincount(du.argmin(1), minlength=3)
        late = (c['label'] < 3) & (c['day'] >= TRAIN_DAYS)
        dl = distances(model, c['x'][late]); ordered = np.sort(dl, axis=1)
        late_min += list(ordered[:, 0]); late_gap += list(ordered[:, 1] - ordered[:, 0])
        late_right += list(dl.argmin(1) == c['label'][late])
        d_late += list(ordered[c['day'][late] >= 7, 0])
    d_new, d_late, d_unknown = map(np.array, (d_new, d_late, d_unknown))
    late_min, late_gap, late_right = map(np.array, (late_min, late_gap, late_right))
    reject = {name: float((d > D2_LIMIT).mean()) for name, d in (('new', d_new), ('late', d_late), ('unknown', d_unknown))}
    base = float(late_right.mean())

    def curve(score):
        order = np.argsort(-score)
        n = np.arange(1, len(order) + 1)
        return n / len(order), np.cumsum(late_right[order]) / n
    cov_gap, acc_gap = curve(late_gap)
    cov_dist, acc_dist = curve(-late_min)
    at = lambda cov, acc, f: float(acc[np.searchsorted(cov, f)])
    keep = late_gap >= 4.0
    print(f'm15 abstention: reject new {reject["new"]:.3f}, days 8-10 {reject["late"]:.3f}, unknown {reject["unknown"]:.3f}; '
          f'unknown labelled {unknown_as.tolist()}; days 4-10 accuracy {base:.3f}; gap rule at 60 % coverage '
          f'{at(cov_gap, acc_gap, 0.6):.3f}, at 30 % {at(cov_gap, acc_gap, 0.3):.3f}; distance rule at 60 % '
          f'{at(cov_dist, acc_dist, 0.6):.3f}; gap >= 4 keeps {keep.mean():.3f} with accuracy {late_right[keep].mean():.3f}')
    assert [round(100 * reject[k]) for k in ('new', 'late', 'unknown')] == [2, 28, 96], reject   # quoted in Module 15
    assert unknown_as[0] == unknown_as.sum()                    # every isopropanol exposure sits nearest to ethanol
    assert round(100 * base) == 78 and round(100 * at(cov_gap, acc_gap, 0.6)) == 90
    assert at(cov_dist, acc_dist, 0.6) < at(cov_gap, acc_gap, 0.6) - 0.03

    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2))
    bins = np.logspace(-1, 3, 41)
    for d, color, label in [(d_new, TEAL, f'known vapours, training days,\nexposures not used to fit: {100 * reject["new"]:.0f} % rejected'),
                            (d_late, ORANGE, f'known vapours, days 8–10: {100 * reject["late"]:.0f} % rejected'),
                            (d_unknown, PURPLE, f'isopropanol, never trained on: {100 * reject["unknown"]:.0f} % rejected')]:
        ax.hist(d, bins=bins, weights=np.full(d.size, 100 / d.size), histtype='stepfilled', color=color, alpha=0.3, lw=0)
        ax.hist(d, bins=bins, weights=np.full(d.size, 100 / d.size), histtype='step', color=color, lw=1.8, label=label)
    ax.axvline(D2_LIMIT, color=FG, lw=1.5, ls=(0, (5, 3)))
    ax.text(D2_LIMIT * 1.15, 30.5, f'abstain beyond {D2_LIMIT:.1f}', color=FG, fontsize=10.5, va='top')
    ax.set(xscale='log', xlabel='squared distance to the nearest class mean, $D^2$', ylabel='share of exposures (%)',
           xlim=(0.1, 1000), ylim=(0, 45), title='Unfamiliar: far from every class')
    ax.grid(True, alpha=0.3)
    ax.legend(loc='upper left', fontsize=9.6)

    bx.plot(100 * cov_gap, 100 * acc_gap, color=TEAL, label='keep the largest gaps between\nbest and second-best class')
    bx.plot(100 * cov_dist, 100 * acc_dist, color=ORANGE, label='keep the smallest distances')
    bx.axhline(100 * base, color=MUTED, lw=1.2, ls=(0, (5, 3)))
    bx.text(3, 100 * base - 2.2, f'answering everything: {100 * base:.0f} %', color=MUTED, fontsize=10.5, ha='left')
    bx.plot(100 * keep.mean(), 100 * late_right[keep].mean(), 'o', color=FG, ms=8)
    bx.annotate(f'gap of 4 or more:\n{100 * keep.mean():.0f} % answered, {100 * late_right[keep].mean():.0f} % right',
                xy=(100 * keep.mean(), 100 * late_right[keep].mean()), xytext=(52, 97.5), color=FG, fontsize=10.5,
                va='center', arrowprops=dict(arrowstyle='-', color=FG, lw=1.0))
    bx.set(xlabel='coverage: exposures answered (%)', ylabel='accuracy on those answered (%)', xlim=(0, 100), ylim=(60, 101),
           title='Ambiguous: days 4–10, frozen model')
    bx.grid(True, alpha=0.3)
    bx.legend(loc='lower left', fontsize=9.8)
    save(fig, 'm15-abstention', 'Two abstention rules on synthetic array data: distance for unfamiliar inputs, gap for ambiguous ones',
         'Two panels of synthetic data pooled over twenty simulated campaigns. Left: histograms, on a logarithmic '
         'axis, of the squared Mahalanobis distance from each exposure to the nearest class mean of a model trained '
         f'on days 1 to 3. A limit of {D2_LIMIT:.1f}, the 99 percent point of a chi-squared distribution with four '
         f'degrees of freedom, rejects {reject["new"]:.0%} of new exposures of known vapours on the training days, '
         f'{reject["late"]:.0%} of known vapours on days 8 to 10 and {reject["unknown"]:.0%} of isopropanol exposures, '
         'which the model never saw. Right: accuracy among answered exposures against coverage for days 4 to 10. '
         f'Answering everything gives {100 * base:.0f} percent. Keeping the exposures with the largest gap between '
         f'the best and second-best class raises accuracy to {100 * at(cov_gap, acc_gap, 0.6):.0f} percent at 60 '
         f'percent coverage; keeping those nearest a class mean reaches only {100 * at(cov_dist, acc_dist, 0.6):.0f} percent.')
    return reject, base


if __name__ == '__main__':
    response_features()
    filter_tradeoff()
    deconvolution()
    runs = [campaign(1500 + k) for k in range(CAMPAIGNS)]
    split_accuracy(runs)
    cluster_drift(runs)
    abstention(runs)
