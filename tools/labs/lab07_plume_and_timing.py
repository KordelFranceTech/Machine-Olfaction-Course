# %% [markdown]
# # Lab 07 · Plume and timing
#
# Goes with stage B9 of the reference build. Two units sit 0.40 m apart along a 0.40 m/s wind, so
# vapour should reach the second one 1.0 s after the first. You measure that second from the two
# records, see what a difference between the units does to it, repair it, and then count bouts to
# ask how far away the source is.
#
# Every record here is synthetic: the stage's files, and the plume this notebook makes. Nothing is
# a measurement. Lines marked `# TASK` are yours to change; the code runs as it stands.
#
# For an ODK integration, read the application at the end and the
# [ODK data guide](../../odk-data.md). The synthetic values here are not ODK specifications.


# %%
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.signal import fftconvolve

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script
np.set_printoptions(precision=2, suppress=True)


def data_dir():
    here = Path.cwd()
    for base in [here, *here.parents]:
        for cand in (base / 'docs' / 'assets' / 'data', base / 'data'):
            if cand.is_dir():
                return cand
    import sys
    if 'google.colab' in sys.modules:                # on Colab: fetch only the course data, once
        import subprocess
        repo = Path('/content/Machine-Olfaction-Course')
        if not repo.is_dir():
            subprocess.run(['git', 'clone', '--quiet', '--depth', '1', '--filter=blob:none', '--sparse',
                            'https://github.com/KordelFranceTech/Machine-Olfaction-Course.git', str(repo)], check=True)
            subprocess.run(['git', '-C', str(repo), 'sparse-checkout', 'set', 'docs/assets/data'], check=True)
        return repo / 'docs' / 'assets' / 'data'
    raise FileNotFoundError('Run this from a copy of the course repository so the data folder can be found.')


# %% [markdown]
# ## 1. Two units and one step
#
# A unit is modelled as a pure delay (inlet tube and flow cell) followed by diffusion through the
# film to the electrode plane, as in stage B2. The film's time scale is `L**2 / D`. Module 14 reads
# the same curve as a dead time of `0.10 L**2/D` and a lag of `0.41 L**2/D`. The diffusion
# coefficient is a design value, to be confirmed by your own thickness series.

# %%
WIND = 0.40        # m/s
BOOM = 0.40        # m between the two inlets
DT = 0.1           # s, logging interval of a unit
DT_FAST = 0.01     # s, time step of the plume
D_FILM = 3.0e-10   # m2/s, design value (stage B2)
AREA_MM2 = 37.0    # wetted area of the chip
NOISE = 0.02       # reading noise per sample, arbitrary units
DRIFT = 0.0005     # random-walk step of the baseline per sample

# The three units of the stage's synthetic files: film volume (uL), delay (s), gain.
UNITS = {'a': (1.00, 0.40, 1.00), 'b': (1.02, 0.42, 1.03), 'c': (1.50, 0.90, 0.97)}


def l2_over_d(volume_ul):
    thickness = volume_ul / AREA_MM2 * 1e-3          # m
    return thickness ** 2 / D_FILM


def film_step(x, terms=400):
    """Fraction of the final reading at the electrode plane, at x = D t / L**2 after a step at the top face."""
    n = np.arange(terms)
    series = ((-1.0) ** n / (2 * n + 1)) * np.exp(-((2 * n + 1) ** 2) * np.pi ** 2 * np.asarray(x, float)[:, None] / 4)
    return np.clip(1 - 4 / np.pi * series.sum(axis=1), 0, 1)


X_TABLE = np.linspace(0, 20, 20001)
S_TABLE = film_step(X_TABLE)
S_TABLE[0] = 0.0


def unit_step(t, l2d, delay):
    """Reading of a unit after a unit step at t = 0: nothing for `delay` seconds, then the film."""
    return np.interp(np.maximum(np.asarray(t, float) - delay, 0) / l2d, X_TABLE, S_TABLE)


def unit_kernel(l2d, delay, dt, seconds=40.0):
    """Impulse response on a grid of step dt: the increments of the step response."""
    return np.diff(unit_step(np.arange(0, seconds + dt / 2, dt), l2d, delay))


L2D_A, L2D_C = l2_over_d(1.0), l2_over_d(1.5)
t50_factor = X_TABLE[np.argmax(S_TABLE >= 0.5)]
t90_factor = X_TABLE[np.argmax(S_TABLE >= 0.9)]
assert abs(t90_factor - 1.03) < 0.005 and abs(t50_factor - 0.38) < 0.005
print(f'1.0 uL film: L2/D = {L2D_A:.2f} s, dead time {0.10 * L2D_A:.2f} s, lag {0.41 * L2D_A:.2f} s, '
      f't90 = 1.03 L2/D = {1.03 * L2D_A:.1f} s')
print(f'1.5 uL film: L2/D = {L2D_C:.2f} s, t90 = {1.03 * L2D_C:.1f} s;  half rise at {t50_factor:.2f} L2/D')
assert abs(L2D_A - 2.43) < 0.01 and abs(1.03 * L2D_A - 2.5) < 0.02 and abs(1.03 * L2D_C - 5.6) < 0.05      # stage B9

# %% [markdown]
# The bench check of stage B9 joins every inlet to one tee and steps the vapour at `t = 0`. Fit a
# gain, a delay and `L**2/D` to each record by least squares over a grid.

# %%
common_step = pd.read_csv(data_dir() / 'build' / 'b9-common-step.csv', comment='#')


def fit_unit(t, y):
    best = None
    for l2d in np.arange(1.5, 8.01, 0.02):
        for delay in np.arange(0.0, 1.51, 0.02):
            model = unit_step(t, l2d, delay)
            gain = float(model @ y / (model @ model))
            err = float(((y - gain * model) ** 2).sum())
            if best is None or err < best[0]:
                best = (err, gain, delay, l2d)
    return best[1:]


t_step = common_step['time_s'].to_numpy()
fine = np.arange(0, 30, 0.01)
fits, half_rise = {}, {}
for u in 'abc':
    fits[u] = fit_unit(t_step, common_step[f'unit_{u}'].to_numpy())
    gain, delay, l2d = fits[u]
    half_rise[u] = float(fine[np.argmax(unit_step(fine, l2d, delay) >= 0.5)])
    print(f'unit {u.upper()}: gain {gain:.2f}, delay {delay:.2f} s, L2/D {l2d:.2f} s, half rise at {half_rise[u]:.2f} s')
assert abs(half_rise['b'] - half_rise['a']) < 0.2 < half_rise['c'] - half_rise['a']
assert abs(fits['a'][2] - 2.43) < 0.1 and abs(fits['c'][2] - 5.48) < 0.2
# TASK 1: plot the three records with their fitted curves. Which pairs pass the stage's check
#         (half-rise times within 0.2 s)? Fit only the first 3 s after the step: what happens to L2/D?

# %% [markdown]
# ## 2. A plume to practise on
#
# A toy plume, simpler than the puff model of Module 16. The source releases 40 puffs a second.
# Each puff leaves with the crosswind velocity of a slowly wandering wind plus a little of its own,
# travels in a straight line at the wind speed, and spreads as it goes. A point sensor records a
# short pulse whenever a puff passes over it. It is not a dispersion model. It gives records with
# whiffs, blanks and a known transit time.

# %%
def plume(seed, seconds, points, strength=1.0, rate=40.0, size0=0.005, growth=1e-5,
          meander=0.08, meander_time=2.0, jitter=0.04):
    """Concentration (arbitrary units, 100 samples a second) at points (m downwind, m crosswind)."""
    rng = np.random.default_rng(seed)
    lead = max(p[0] for p in points) / WIND + 5.0                 # start early enough to fill the lane
    grid = int(round((seconds + lead) / DT_FAST))
    kicks = meander * np.sqrt(2 * DT_FAST / meander_time) * rng.standard_normal(grid)
    wander = np.empty(grid)
    wander[0] = meander * rng.standard_normal()
    for k in range(1, grid):
        wander[k] = wander[k - 1] * (1 - DT_FAST / meander_time) + kicks[k]
    n_puffs = rng.poisson(rate * (seconds + lead))
    release = np.sort(rng.uniform(-lead, seconds, n_puffs))
    crosswind = wander[np.minimum(((release + lead) / DT_FAST).astype(int), grid - 1)] + jitter * rng.standard_normal(n_puffs)
    n = int(round(seconds / DT_FAST))
    out = np.zeros((n, len(points)))
    for j, (x, y) in enumerate(points):
        size = np.sqrt(size0 ** 2 + 2 * growth * x / WIND)        # m, puff radius on arrival
        peak = strength * 7.6e-4 / (2 * np.pi * size ** 2) * np.exp(-(crosswind * x / WIND - y) ** 2 / (2 * size ** 2))
        index = np.round((release + x / WIND) / DT_FAST).astype(int)
        keep = (index >= 0) & (index < n) & (peak > 1e-6)
        train = np.zeros(n)
        np.add.at(train, index[keep], peak[keep])
        half = int(np.ceil(4 * size / WIND / DT_FAST))
        k = np.arange(-half, half + 1) * DT_FAST
        out[:, j] = np.convolve(train, np.exp(-k ** 2 / (2 * (size / WIND) ** 2)), mode='same')
    return out


def reading(conc, volume_ul, delay, rng, gain=1.0):
    """What a unit logs, ten times a second, for a concentration history at its inlet."""
    y = fftconvolve(conc, unit_kernel(l2_over_d(volume_ul), delay, DT_FAST))[:conc.size][::int(round(DT / DT_FAST))]
    return gain * y + np.cumsum(DRIFT * rng.standard_normal(y.size)) + NOISE * rng.standard_normal(y.size)


def tandem(seed, distance=2.0, offset=0.0, seconds=240.0):
    """Robot parked with the boom along the wind: concentration at the upwind and the downwind inlet."""
    return plume(seed, seconds, [(distance - BOOM / 2, offset), (distance + BOOM / 2, offset)])


conc = tandem(seed=1)
rng = np.random.default_rng(101)
y_a = reading(conc[:, 0], *UNITS['a'][:2], rng, UNITS['a'][2])
y_b = reading(conc[:, 1], *UNITS['b'][:2], rng, UNITS['b'][2])
y_c = reading(conc[:, 1], *UNITS['c'][:2], rng, UNITS['c'][2])

above = np.r_[False, conc[:, 0] > 0.2, False]
whiff_start = np.where(above[1:] & ~above[:-1])[0]
whiff_end = np.where(~above[1:] & above[:-1])[0]
print(f'upwind inlet, 240 s: {whiff_start.size} whiffs, median length {np.median(whiff_end - whiff_start) * DT_FAST * 1e3:.0f} ms, '
      f'signal {100 * (conc[:, 0] > 0.2).mean():.0f} % of the time, longest gap {np.diff(whiff_start).max() * DT_FAST:.1f} s')

t_fast, t = np.arange(conc.shape[0]) * DT_FAST, np.arange(y_a.size) * DT
fig, axes = plt.subplots(2, 1, figsize=(10, 5.2), sharex=True)
axes[0].plot(t_fast, conc[:, 0], lw=0.8, label='at the upwind inlet')
axes[0].plot(t_fast, conc[:, 1], lw=0.8, alpha=0.7, label='0.40 m downwind')
axes[0].set_ylabel('concentration')
axes[0].set_title('Synthetic: what the air carries, and what two units log')
axes[0].legend()
axes[1].plot(t, y_a, label='unit A (upwind)')
axes[1].plot(t, y_b, label='unit B')
axes[1].plot(t, y_c, label='unit C (1.5 uL film, longer tube)')
axes[1].set(xlim=(60, 100), xlabel='time (s)', ylabel='reading')
axes[1].legend()
fig.tight_layout()
plt.show()

# %% [markdown]
# ## 3. Arrival-time difference
#
# Cross-correlate the two records and read the lag at the peak. Stage B9 correlates the *rising
# rate*: smooth over 0.5 s, differentiate, set falls to zero. It is large during a bout and blind
# to the baseline.

# %%
def smooth(y, sigma_s, dt):
    half = max(1, int(round(4 * sigma_s / dt)))
    k = np.arange(-half, half + 1) * dt
    g = np.exp(-k ** 2 / (2 * sigma_s ** 2))
    return np.convolve(np.pad(y, half, mode='edge'), g / g.sum(), mode='valid')


def rising_rate(y, dt=DT, sigma_s=0.5):
    return np.maximum(np.gradient(smooth(y, sigma_s, dt), dt), 0.0)


def xcorr(x, y, dt=DT, max_lag=6.0):
    """Normalised cross-correlation. A positive lag means y follows x. Returns lags, curve, lag at the peak."""
    x, y = x - x.mean(), y - y.mean()
    m = int(round(max_lag / dt))
    lags = np.arange(-m, m + 1)
    cc = np.array([np.dot(x[max(0, -k):x.size - max(0, k)], y[max(0, k):y.size - max(0, -k)]) for k in lags])
    cc = cc / max(np.linalg.norm(x) * np.linalg.norm(y), 1e-12)
    i = int(cc.argmax())
    shift = 0.0
    if 0 < i < cc.size - 1:                                        # parabola through the top three points
        shift = (cc[i - 1] - cc[i + 1]) / (2 * (cc[i - 1] - 2 * cc[i] + cc[i + 1]))
    return lags * dt, cc, (lags[i] + shift) * dt


def lag(x, y, **kw):
    return xcorr(rising_rate(x), rising_rate(y), **kw)[2]


def peak_width(curve, lags):
    top = lags[curve >= 0.5 * curve.max()]
    return top.max() - top.min()


true_lag = BOOM / WIND
lags, cc_raw, lag_raw = xcorr(y_a, y_b)
_, cc_rise, lag_rise = xcorr(rising_rate(y_a), rising_rate(y_b))
print(f'true transit time {true_lag:.2f} s')
print(f'A then B, raw readings: {lag_raw:.2f} s (peak {peak_width(cc_raw, lags):.1f} s wide)')
print(f'A then B, rising rates: {lag_rise:.2f} s (peak {peak_width(cc_rise, lags):.1f} s wide), '
      f'wind = {BOOM / lag_rise:.2f} m/s')
assert abs(lag_rise - true_lag) < 0.1 and peak_width(cc_rise, lags) < peak_width(cc_raw, lags)

RECORDS = {}                                                       # four parked records, reused below
for seed in (1, 2, 3, 4):
    c = tandem(seed)
    r = np.random.default_rng(100 + seed)
    RECORDS[seed] = dict(conc=c, rng=r, a=reading(c[:, 0], *UNITS['a'][:2], r, UNITS['a'][2]),
                         b=reading(c[:, 1], *UNITS['b'][:2], r, UNITS['b'][2]),
                         c=reading(c[:, 1], *UNITS['c'][:2], r, UNITS['c'][2]))
lag_ab = np.array([lag(rec['a'], rec['b']) for rec in RECORDS.values()])
print('A then B over four records:', lag_ab, 's')
assert np.all(np.abs(lag_ab - true_lag) < 0.1)
# TASK 2: the pair is not quite alike (unit B: 1.02 uL, 0.42 s). How much of the 0.02 to 0.04 s excess
#         does that explain? Cut a record into 20 s pieces and look at the scatter of the estimate.

# %% [markdown]
# ## 4. What a mismatch does
#
# Put unit C downwind in place of B, then upwind in place of A. Then keep the tubes equal and change
# only the film dose of the downwind unit.

# %%
lag_ac = np.array([lag(rec['a'], rec['c']) for rec in RECORDS.values()])
lag_ca = []
for seed, rec in RECORDS.items():
    slow_upwind = reading(rec['conc'][:, 0], *UNITS['c'][:2], rec['rng'], UNITS['c'][2])
    fast_downwind = reading(rec['conc'][:, 1], *UNITS['a'][:2], rec['rng'], UNITS['a'][2])
    lag_ca.append(lag(slow_upwind, fast_downwind))
lag_ca = np.array(lag_ca)
print(f'A upwind, C downwind: {lag_ac.mean():.2f} s, so the wind reads {BOOM / lag_ac.mean():.2f} m/s')
print(f'C upwind, A downwind: {lag_ca.mean():.2f} s, so the wind reads {BOOM / lag_ca.mean():.1f} m/s')
assert abs(lag_ac.mean() - 1.9) < 0.05 and abs(lag_ca.mean() - 0.1) < 0.03                # stage B9

VOLUMES = np.array([0.6, 0.7, 0.8, 0.9, 1.0, 1.1, 1.2, 1.3, 1.5, 1.75, 2.0])     # uL on the downwind unit
sweep = np.array([[lag(rec['a'], reading(rec['conc'][:, 1], v, UNITS['a'][1], rec['rng'])) for v in VOLUMES]
                  for rec in RECORDS.values()])
apparent = sweep.mean(axis=0)
extra = np.array([l2_over_d(v) for v in VOLUMES]) - L2D_A          # difference in L2/D, s
print(pd.DataFrame({'film (uL)': VOLUMES, 'lag (s)': apparent.round(2), 'wind (m/s)': (BOOM / apparent).round(2)}).to_string(index=False))
within = VOLUMES[np.abs(apparent / true_lag - 1) < 0.25]
print(f'lag within 25 % of the truth for films from about {within.min():.1f} to {within.max():.1f} uL')
share = (apparent[VOLUMES != 1.0] - apparent[VOLUMES == 1.0]) / extra[VOLUMES != 1.0]
print(f'bias per second of difference in L2/D: {share.min():.2f} to {share.max():.2f}')
assert 0.08 < share.min() and share.max() < 0.25

fig, ax = plt.subplots(figsize=(6.4, 4.4))
ax.errorbar(VOLUMES, apparent, yerr=sweep.std(axis=0), marker='o', capsize=3, label='lag at the correlation peak')
ax.plot(VOLUMES, true_lag + t50_factor * extra, '--', label='truth + difference in half-rise time')
ax.plot(VOLUMES, true_lag + 0.10 * extra, ':', label='truth + difference in dead time')
ax.axhspan(0.75 * true_lag, 1.25 * true_lag, alpha=0.12)
ax.set(xlabel='film on the downwind unit (uL); the upwind unit holds 1.0 uL', ylabel='apparent lag (s)',
       ylim=(0, 4), title='Synthetic: a thicker film downwind reads as a slower wind')
ax.legend()
fig.tight_layout()
plt.show()

# %% [markdown]
# Can one number repair it? Take four candidates for the extra delay of unit C over unit A, each
# from the fits of section 1, and subtract each from the apparent lag.

# %%
gain_a, delay_a, l2d_a = fits['a']
gain_c, delay_c, l2d_c = fits['c']
on_the_step = lag(common_step['unit_a'].to_numpy(), common_step['unit_c'].to_numpy())
candidates = {'dead time and tube': delay_c - delay_a + 0.10 * (l2d_c - l2d_a),
              'half-rise time': half_rise['c'] - half_rise['a'],
              'mean delay': delay_c - delay_a + 0.50 * (l2d_c - l2d_a),
              'lag on the common step, same processing': on_the_step}
for name, value in candidates.items():
    print(f'{name:40s} {value:.2f} s  ->  corrected lag {lag_ac.mean() - value:5.2f} s')
assert abs(candidates['half-rise time'] - 1.64) < 0.05 and abs(on_the_step - 1.08) < 0.05
# TASK 3: repeat the comparison with the smoothing at 1.5 s in place of 0.5 s (rising_rate has a
#         sigma_s argument). Does the bias stay the same? What does that say about a fixed correction?

# %% [markdown]
# ## 5. Match the lags
#
# If unit A records `y_A = h_A * c` and unit C records the same vapour a transit time later,
# `y_C = h_C * c(t - transit)`, then `h_C * y_A` and `h_A * y_C` have passed through the same two
# filters and differ only by the transit time. Filter each record with the other unit's fitted
# response, then correlate.

# %%
def matched(y_first, y_second, fit_first, fit_second, skip=30.0):
    """Each record filtered with the other unit's response; the first `skip` seconds are dropped."""
    k_first = unit_kernel(fit_first[2], fit_first[1], DT)
    k_second = unit_kernel(fit_second[2], fit_second[1], DT)
    cut = int(round(skip / DT))
    return (np.convolve(y_first, k_second)[:y_first.size][cut:], np.convolve(y_second, k_first)[:y_second.size][cut:])


lag_matched = np.array([lag(*matched(rec['a'], rec['c'], fits['a'], fits['c'])) for rec in RECORDS.values()])
print(f'A and C on the practice plume: as logged {lag_ac.mean():.2f} s, matched {lag_matched.mean():.2f} s')
assert abs(lag_matched.mean() - true_lag) < 0.05

rec = RECORDS[1]
lags, cc_logged, _ = xcorr(rising_rate(rec['a']), rising_rate(rec['c']))
_, cc_matched, _ = xcorr(*(rising_rate(v) for v in matched(rec['a'], rec['c'], fits['a'], fits['c'])))
print(f'width of the correlation peak: {peak_width(cc_logged, lags):.1f} s as logged, {peak_width(cc_matched, lags):.1f} s matched')

for wrong in (0.8, 0.9, 1.0, 1.1, 1.2):
    fit_wrong = (gain_c, delay_c, wrong * l2d_c)
    est = np.mean([lag(*matched(r['a'], r['c'], fits['a'], fit_wrong)) for r in RECORDS.values()])
    print(f'  L2/D of unit C taken as {wrong:.1f} of its fitted value: matched lag {est:.2f} s')

# %% [markdown]
# Now the stage's own file: the robot parked at three stations, unit A upwind, units B and C both
# sampling 0.40 m downwind.

# %%
stage = pd.read_csv(data_dir() / 'build' / 'b9-tandem.csv', comment='#')
rows = []
for station, block in stage.groupby('station'):
    a, b, c = (block[f'unit_{u}'].to_numpy() for u in 'abc')
    rows.append(dict(station=station, wind=block['wind_m_s'].mean(), a_b=lag(a, b), a_c=lag(a, c),
                     a_c_matched=lag(*matched(a, c, fits['a'], fits['c']))))
table = pd.DataFrame(rows).set_index('station')
print(table.round(2))
at_two = table.loc[2]
assert abs(at_two['a_b'] - 1.0) < 0.06 and abs(at_two['a_c'] - 1.9) < 0.06 and abs(at_two['a_c_matched'] - 1.0) < 0.06   # stage B9
assert np.all(np.abs(table['a_c_matched'] * table['wind'] / BOOM - 1) < 0.25)             # the acceptance test
# TASK 4: station 3 is 0.5 m off the plume axis. Cut its record into fixed 10 s windows and estimate
#         the A-B lag in each. How many land within 25 % of 1.0 s? Then grow each window until both
#         units have recorded three bouts (bout_onsets, below) and try again.

# %% [markdown]
# ## 6. Bouts as a distance cue
#
# A bout is a run of steady rise in the smoothed record whose total exceeds a threshold, here five
# times the reading noise. Schmuker, Bahr and Huerta (2016) found in a wind tunnel that the bout
# rate of a metal-oxide sensor predicted distance to the source. Count bouts on the plume axis for
# a sensor with no lag, read 100 times a second, and for the 27 um film.

# %%
def bout_onsets(y, dt, sigma_s, min_rise):
    """Time of steepest rise in each bout."""
    ys = smooth(y, sigma_s, dt)
    dy = np.diff(ys)
    up = np.r_[False, dy > 0, False]
    starts = np.where(up[1:] & ~up[:-1])[0]
    ends = np.where(~up[1:] & up[:-1])[0]
    return np.array([(s + np.argmax(dy[s:e])) * dt for s, e in zip(starts, ends) if ys[e] - ys[s] >= min_rise])


DISTANCES = [0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 6.0]     # m downwind of the source, on the axis
MIN_RISE = 5 * NOISE


def bout_rates(strength=1.0, seeds=(11, 12, 13, 14), seconds=150.0):
    """Bouts per minute at each distance: (fast sensor, film), one row per run."""
    fast, film = [], []
    for seed in seeds:
        c = plume(seed, seconds, [(d, 0.0) for d in DISTANCES], strength=strength)
        r = np.random.default_rng(600 + seed)
        fast.append([bout_onsets(c[:, j] + NOISE * r.standard_normal(c.shape[0]), DT_FAST, 0.02, MIN_RISE).size
                     for j in range(len(DISTANCES))])
        film.append([bout_onsets(reading(c[:, j], *UNITS['a'][:2], r), DT, 0.5, MIN_RISE).size
                     for j in range(len(DISTANCES))])
    return np.array(fast) * 60 / seconds, np.array(film) * 60 / seconds


fast, film = bout_rates()
print(pd.DataFrame({'distance (m)': DISTANCES, 'fast sensor': fast.mean(0).round(0), 'sd': fast.std(0).round(0),
                    'film': film.mean(0).round(1), 'sd ': film.std(0).round(1)}).to_string(index=False))
assert np.all(np.diff(fast.mean(0)) < 0) and fast.mean(0)[0] > 4 * fast.mean(0)[-1]

fig, axes = plt.subplots(1, 2, figsize=(10, 4.2))
axes[0].errorbar(DISTANCES, fast.mean(0), yerr=fast.std(0), marker='o', capsize=3)
axes[0].set(xlabel='distance downwind of the source (m)', ylabel='bouts per minute', title='Synthetic: sensor with no lag')
axes[1].errorbar(DISTANCES, film.mean(0), yerr=film.std(0), marker='s', capsize=3, color='C1')
axes[1].set(xlabel='distance downwind of the source (m)', ylabel='bouts per minute', title='Synthetic: the same plume through the 27 um film')
fig.tight_layout()
plt.show()

# %% [markdown]
# Two checks before trusting the count. Does it depend on how strong the source is? And how long
# must you count?

# %%
at_2m = DISTANCES.index(2.0)
for strength in (0.5, 1.0, 2.0):
    f, s = bout_rates(strength)
    reads_as = np.interp(f.mean(0)[at_2m], fast.mean(0)[::-1], DISTANCES[::-1])     # on the calibration above
    print(f'source x {strength:3.1f}: at 2 m the fast sensor counts {f.mean(0)[at_2m]:3.0f} per minute '
          f'(reads as {reads_as:.1f} m), the film {s.mean(0)[at_2m]:.1f}')

long_run = plume(21, 600.0, [(1.0, 0.0), (2.0, 0.0)])
r = np.random.default_rng(3)
for j, d in enumerate((1.0, 2.0)):
    onsets = bout_onsets(long_run[:, j] + NOISE * r.standard_normal(long_run.shape[0]), DT_FAST, 0.02, MIN_RISE)
    for window in (10, 30, 60):
        counts = np.histogram(onsets, bins=np.arange(0, 600.01, window))[0]
        print(f'{d:.0f} m, {window:2d} s windows: {counts.mean():5.1f} bouts, scatter {100 * counts.std() / counts.mean():.0f} %, '
              f'variance over mean {counts.var() / counts.mean():.1f}')
# TASK 5: set the threshold from each record's own standard deviation instead of a fixed 5 x noise.
#         Does the fast sensor's count depend less on source strength? Does the film gain a distance cue?

# %% [markdown]
# ## ODK application · O6 · clocks and response delay
#
# Begin with one ODK recording and the timing audit from [O1](../../odk-track.md#o1). Distinguish the
# observed sample interval from the chemical response time. For an optional two-kit trial, verify
# device identities, clock offsets and drift, and characterise each unit's response to a common change
# before estimating transit time. Two timestamp fields alone do not establish synchronisation. **Hand
# in:** the timing budget, gaps and repeated lag estimates, or the synthetic analysis if no suitable
# supervised plume experiment is available. See [O6](../../odk-track.md#o6).
