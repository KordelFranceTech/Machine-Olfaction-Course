# %% [markdown]
# # Lab 09: search strategies
#
# **Everything here is synthetic.** The plume is a toy puff model, the sensor is a first-order lag and
# the robots are points. No number in this notebook is a measurement of any device or any real plume.
#
# The question: which search rule reaches an odour source, at what cost in distance, and what do the
# sensor's response time and the robot's speed do to the answer?
#
# The notebook goes with Module 17 (navigation by scent) and build stage B9. Cells run top to bottom in
# under a minute. Lines marked `# TASK` are yours to change.
#
# For an ODK integration, read the application at the end and the
# [ODK data guide](../../odk-data.md). The synthetic values here are not ODK specifications.


# %%
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.special import ndtr                     # the normal cumulative distribution

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script

XMAX, YMAX = 10.0, 3.0                             # arena: 0 to 10 m along the wind, -3 to 3 m across it
SOURCE = np.array([1.0, 0.0])                      # m
WIND = 0.5                                         # m/s, along +x, steady and known to every searcher
DT = 0.1                                           # s, simulation step
REACH = 0.25                                       # m, the robot has arrived inside this radius
THRESHOLD = 0.1                                    # reading that counts as "odour present" (arbitrary units)
START_X = 8.5                                      # m, so every trial starts 7.5 m downwind of the source
BUDGET = 40.0                                      # m, a trial ends when the robot has driven this far

# %% [markdown]
# ## 1. A puff plume, many copies at once
#
# One puff leaves the source every 0.1 s. It rides the wind, keeps the crosswind velocity the air had
# when it left (so the plume meanders) and spreads slowly. The class advances `n` independent plumes
# together, one per trial, which is what makes hundreds of trials affordable.

# %%
class PuffPlumes:
    """n independent meandering puff plumes. Arrays are (n, puffs)."""

    def __init__(self, n, seed, cross_std=0.05, cross_tau=3.0, size0=0.03, growth=5e-4):
        self.rng = np.random.default_rng(seed)
        self.n, self.cross_std, self.cross_tau = n, cross_std, cross_tau
        self.size0, self.growth = size0, growth
        puffs = int(np.ceil((XMAX - SOURCE[0]) / (WIND * DT))) + 5
        self.age = np.full(puffs, 1e6)             # s; a huge age parks unused puffs far downwind
        self.v = np.zeros((n, puffs))              # m/s, crosswind velocity each puff left with
        self.cross = cross_std * self.rng.standard_normal(n)
        self.count = 0

    def step(self):
        k = np.exp(-DT / self.cross_tau)           # the crosswind velocity is a slowly varying random walk
        self.cross = k * self.cross + self.cross_std * np.sqrt(1 - k * k) * self.rng.standard_normal(self.n)
        self.age += DT
        slot = self.count % self.age.size          # reuse the oldest puff, which has left the arena
        self.age[slot] = 0.0
        self.v[:, slot] = self.cross
        self.count += 1

    def run(self, seconds):
        for _ in range(int(round(seconds / DT))):
            self.step()

    def _sum(self, px, py, y):
        x = SOURCE[0] + WIND * self.age
        var = self.size0 ** 2 + 2 * self.growth * self.age
        d2 = (px[..., None] - x) ** 2 + (py[..., None] - y) ** 2
        return (np.exp(-d2 / (2 * var)) / (2 * np.pi * var)).sum(axis=-1) * DT

    def conc(self, px, py):
        """Concentration at one point per plume: px and py have shape (n,)."""
        return self._sum(px, py, SOURCE[1] + self.v * self.age)

    def field(self, k, gx, gy):
        """Concentration map of plume number k on a grid. For pictures only."""
        return self._sum(gx, gy, SOURCE[1] + self.v[k] * self.age)


demo = PuffPlumes(n=1, seed=3)
demo.run(25.0)
GX, GY = np.meshgrid(np.linspace(0, XMAX, 161), np.linspace(-YMAX, YMAX, 97))
snapshot = demo.field(0, GX, GY)

fig, ax = plt.subplots(figsize=(9, 4.2))
ax.imshow(snapshot, origin='lower', extent=(0, XMAX, -YMAX, YMAX), cmap='magma', vmax=np.percentile(snapshot, 99.5))
ax.plot(*SOURCE, '*', color='cyan', ms=14)
ax.set(xlabel='x, along the wind (m)', ylabel='y, across the wind (m)',
       title='Synthetic puff plume at one instant (wind left to right)')
plt.show()

# %% [markdown]
# ## 2. The sensor: a first-order lag
#
# The sensor output $y$ follows the concentration $c$ at the robot through $\dot y = (c - y)/T$. Its 90 %
# response time is $\tau = T \ln 10 \approx 2.3\,T$. This notebook quotes $\tau$, the number that Module 17
# puts into $d = v\tau$. The reference build's 27 µm film has $\tau \approx 2.5$ s (stage B2).

# %%
def lag_filter(c, t90):
    """First-order lag with 90 % response time t90, applied to a record sampled every DT."""
    a = 1 - np.exp(-DT * np.log(10) / t90)
    y = np.zeros_like(c)
    for i in range(1, c.size):
        y[i] = y[i - 1] + a * (c[i] - y[i - 1])
    return y


probe = np.array([6.0]), np.array([0.45])          # a parked sensor 5 m downwind, a little off the axis
trace = np.empty(600)
for i in range(trace.size):
    demo.step()
    trace[i] = demo.conc(*probe)[0]
t = np.arange(trace.size) * DT

fig, ax = plt.subplots(figsize=(9, 3.6))
ax.plot(t, trace, color='0.6', lw=1, label='concentration at the inlet')
for t90, color in ((0.5, 'tab:blue'), (2.5, 'tab:orange'), (10.0, 'tab:red')):
    ax.plot(t, lag_filter(trace, t90), color=color, label=f'sensor, response time {t90} s')
ax.axhline(THRESHOLD, color='k', ls=':', lw=1)
ax.set(xlabel='time (s)', ylabel='reading (arbitrary units)', yscale='symlog', ylim=(0, 100),
       title='Synthetic data: one parked sensor, three response times (dotted line: threshold)')
ax.legend(fontsize=8, ncol=2, loc='upper right')
plt.show()
print(f'above threshold {np.mean(trace > THRESHOLD):.0%} of the time with no lag, '
      f'{np.mean(lag_filter(trace, 10.0) > THRESHOLD):.0%} with a 10 s response time')

# %% [markdown]
# ## 3. Three searchers
#
# Each searcher sees one reading per step and returns a heading. All three are written for `n` robots at
# once, so their state is held in arrays.
#
# **Compare-and-turn** keeps its heading while the reading rises and picks a new random heading when it
# does not. It is gradient climbing with one sensor.

# %%
class CompareTurn:
    name = 'compare-and-turn'

    def __init__(self, every=0.3):
        self.every = every                         # m driven between comparisons

    def reset(self, n, rng):
        self.rng = rng
        self.angle = np.full(n, np.pi)             # start by driving upwind
        self.last = np.zeros(n)
        self.driven = 0.0

    def step(self, reading, pos, ds):
        self.driven += ds
        if self.driven >= self.every:
            self.driven = 0.0
            worse = reading <= self.last
            self.angle = np.where(worse, self.rng.uniform(0, 2 * np.pi, reading.size), self.angle)
            self.last = reading.copy()
        hx, hy = np.cos(self.angle), np.sin(self.angle)
        hx = np.where(((pos[:, 0] <= 0) & (hx < 0)) | ((pos[:, 0] >= XMAX) & (hx > 0)), -hx, hx)   # bounce
        hy = np.where((np.abs(pos[:, 1]) >= YMAX) & (hy * pos[:, 1] > 0), -hy, hy)
        self.angle = np.arctan2(hy, hx)
        return np.column_stack([hx, hy])

# %% [markdown]
# **Surge-cast** is the three-line rule of Module 17: after a hit drive upwind for a fixed distance,
# otherwise cast across the wind on legs that lengthen at every turn. A hit here is a *level*: the reading
# is above the threshold.

# %%
class SurgeCast:
    name = 'surge-cast'

    def __init__(self, surge=0.3, first_leg=0.45):
        self.surge, self.first_leg = surge, first_leg          # m

    def reset(self, n, rng):
        self.since = np.full(n, np.inf)            # m driven since the last hit
        self.leg = np.zeros(n)                     # which cast leg the robot is on
        self.leg_driven = np.zeros(n)
        self.side = rng.choice([-1.0, 1.0], n)

    def detect(self, reading):
        # TASK 3: replace the level rule with an onset rule (the reading has risen by more than 0.05 in
        # the last second). You will need to remember the last ten readings in reset().
        return reading > THRESHOLD

    def step(self, reading, pos, ds):
        hit = self.detect(reading)
        self.since = np.where(hit, 0.0, self.since + ds)
        self.leg[hit] = 0
        self.leg_driven[hit] = 0.0
        surging = self.since < self.surge
        self.leg_driven += np.where(surging, 0.0, ds)
        turn = ~surging & ((self.leg_driven > self.first_leg * (self.leg + 1)) | (np.abs(pos[:, 1]) >= YMAX))
        self.leg[turn] += 1
        self.leg_driven[turn] = 0.0
        self.side[turn] *= -1.0
        cast = np.column_stack([np.zeros(reading.size), self.side])
        return np.where(surging[:, None], np.array([-1.0, 0.0]), cast)

# %% [markdown]
# **The Bayesian searcher** needs a model: the chance that a fast sensor at offset $(\Delta x, \Delta y)$
# from the source reads above threshold at a given instant. The plume centreline wanders with a standard
# deviation that grows as $a\,\Delta x$, and the sensor is hit when the centreline passes within a
# half-width $w_0 + w_1\Delta x$:
#
# $$ p(\Delta x, \Delta y) = \Phi\!\left(\frac{\Delta y + w}{a\,\Delta x}\right) - \Phi\!\left(\frac{\Delta y - w}{a\,\Delta x}\right), \qquad \Delta x > 0 $$
#
# Here $a$ = crosswind velocity spread / wind speed = 0.1, and $w_0$, $w_1$ were fitted to a long survey of
# this simulator. The next cell checks the model against the simulator at seven points. A real robot is
# never handed a model this good.

# %%
def hit_probability(dx, dy, a=0.1, w0=0.11, w1=0.073, p_false=0.01):
    s = np.maximum(dx, 1e-3)
    w = w0 + w1 * s
    p = ndtr((dy + w) / (a * s)) - ndtr((dy - w) / (a * s))
    return p_false + (1 - 2 * p_false) * np.where(dx > 0, p, 0.0)


survey = PuffPlumes(n=200, seed=1)
survey.run(20.0)
points = [(2.0, 0.0), (4.0, 0.0), (4.0, 0.4), (6.0, 0.45), (8.5, 0.0), (8.5, 0.75), (8.5, 1.5)]
hits = np.zeros(len(points))
for _ in range(300):
    survey.step()
    for j, (x, y) in enumerate(points):
        hits[j] += np.mean(survey.conc(np.full(200, x), np.full(200, y)) > THRESHOLD)
check = pd.DataFrame(points, columns=['x_m', 'y_m'])
check['simulated'] = hits / 300
check['model'] = [float(hit_probability(x - SOURCE[0], y - SOURCE[1])) for x, y in points]
print(check.round(2).to_string(index=False))
assert np.abs(check.simulated - check.model).max() < 0.08

# %% [markdown]
# The searcher keeps a probability for every cell of a 0.5 m grid ("the source is here"). Every 0.25 m it
# updates that map with Bayes' rule from a hit or a miss, then takes the step, out of eight directions,
# that is expected to leave the map with the least entropy. That is the one-step rule of infotaxis.

# %%
DIRECTIONS = np.array([[np.cos(a), np.sin(a)] for a in np.arange(8) * np.pi / 4])


def entropy(q):
    return -(q * np.log(np.where(q > 0, q, 1.0))).sum(axis=-1)


class Infotaxis:
    name = 'infotaxis-style'

    def __init__(self, cell=0.5, stride=0.25, **model):
        gx, gy = np.meshgrid(np.arange(0, XMAX + 1e-9, cell), np.arange(-YMAX, YMAX + 1e-9, cell))
        self.gx, self.gy = gx.ravel(), gy.ravel()  # candidate source positions
        self.stride, self.model = stride, model

    def reset(self, n, rng):
        self.belief = np.full((n, self.gx.size), 1.0 / self.gx.size)
        self.driven = np.inf
        self.heading = np.zeros((n, 2))

    def step(self, reading, pos, ds):
        self.driven += ds
        if self.driven < self.stride:
            return self.heading
        self.driven = 0.0
        # 1. Bayes: multiply by the likelihood of what was just observed, and rule out where the robot stands.
        hit = reading > THRESHOLD
        p = hit_probability(pos[:, :1] - self.gx, pos[:, 1:] - self.gy, **self.model)
        b = self.belief * np.where(hit[:, None], p, 1 - p)
        b[np.hypot(pos[:, :1] - self.gx, pos[:, 1:] - self.gy) < REACH] = 0.0
        b /= b.sum(axis=1, keepdims=True)
        self.belief = b
        # 2. For each of eight next positions: expected entropy after one more observation there.
        nxt = pos[:, None, :] + self.stride * DIRECTIONS
        nxt[..., 0] = np.clip(nxt[..., 0], 0, XMAX)
        nxt[..., 1] = np.clip(nxt[..., 1], -YMAX, YMAX)
        pn = hit_probability(nxt[..., :1] - self.gx, nxt[..., 1:] - self.gy, **self.model)
        bb = b[:, None, :]
        rho = (bb * pn).sum(axis=-1)                                   # chance of a hit at each next position
        s_hit = entropy(bb * pn / rho[..., None])
        s_miss = entropy(bb * (1 - pn) / (1 - rho[..., None]))
        arrive = (bb * (np.hypot(nxt[..., :1] - self.gx, nxt[..., 1:] - self.gy) < REACH)).sum(axis=-1)
        expected = (1 - arrive) * (rho * s_hit + (1 - rho) * s_miss)   # arriving leaves no entropy at all
        self.heading = DIRECTIONS[expected.argmin(axis=1)]
        return self.heading

# %% [markdown]
# ## 4. Running trials
#
# `run_trials` runs `n` robots in `n` separate plumes. Each starts 7.5 m downwind at a random crosswind
# position and stops when it comes within 0.25 m of the source or has driven 40 m. The same `seed` gives
# the same plumes and the same starts, so searchers can be compared like for like.

# %%
def run_trials(searcher, n=60, seed=0, speed=0.3, t90=0.5, noise=0.01, keep_log=False):
    plume = PuffPlumes(n, seed)
    plume.run(20.0)                                # fill the arena before the robots start
    rng = np.random.default_rng(1000 + seed)
    pos = np.column_stack([np.full(n, START_X), rng.uniform(-1.5, 1.5, n)])
    start_y = pos[:, 1].copy()
    searcher.reset(n, rng)
    a = 1 - np.exp(-DT * np.log(10) / t90)         # first-order lag, 90 % response time t90
    lagged = np.zeros(n)
    active = np.ones(n, bool)
    steps, path = np.zeros(n), np.zeros(n)
    first_contact, closest = np.full(n, np.nan), np.full(n, np.inf)
    ds = speed * DT
    log = []
    for i in range(int(BUDGET / ds)):
        plume.step()
        lagged += a * (plume.conc(pos[:, 0], pos[:, 1]) - lagged)
        reading = lagged + noise * rng.standard_normal(n)
        first_contact = np.where(np.isnan(first_contact) & active & (reading > THRESHOLD), i * DT, first_contact)
        new = pos + ds * searcher.step(reading, pos, ds)
        new[:, 0] = np.clip(new[:, 0], 0, XMAX)
        new[:, 1] = np.clip(new[:, 1], -YMAX, YMAX)
        new = np.where(active[:, None], new, pos)  # robots that have arrived stay put
        path += np.hypot(new[:, 0] - pos[:, 0], new[:, 1] - pos[:, 1])
        pos = new
        steps += active
        dist = np.hypot(pos[:, 0] - SOURCE[0], pos[:, 1] - SOURCE[1])
        closest = np.minimum(closest, dist)
        active &= dist >= REACH
        if keep_log:
            log.append(np.column_stack([pos, reading]))
        if not active.any():
            break
    out = pd.DataFrame(dict(found=~active, time_s=steps * DT, path_m=path, start_y=start_y,
                            first_contact_s=first_contact, closest_m=closest, end_x=pos[:, 0], end_y=pos[:, 1]))
    return (out, np.array(log)) if keep_log else out


def wilson(k, n, z=1.96):
    """95 % Wilson interval for k successes in n trials."""
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


assert abs(wilson(10, 10)[0] - 10 / (10 + 1.96 ** 2)) < 1e-9       # the bound quoted on the stage B9 page


def summarise(results):
    k, n = int(results.found.sum()), len(results)
    lo, hi = wilson(k, n)
    won = results[results.found]
    return dict(trials=n, found=k, rate=k / n, low=lo, high=hi,
                median_path_m=won.path_m.median(), median_time_s=won.time_s.median())

# %% [markdown]
# ## 5. Task 1: the three searchers in the same plumes
#
# A fast sensor (response time 0.5 s) at 0.3 m/s.

# %%
searchers = [CompareTurn(), SurgeCast(), Infotaxis()]
logs, rows = {}, []
for s in searchers:
    results, logs[s.name] = run_trials(s, seed=0, keep_log=True)
    rows.append(dict(searcher=s.name, **summarise(results)))
baseline = pd.DataFrame(rows).set_index('searcher')
print(baseline.round(2).to_string())

# TASK 1: repeat with seed=1 and seed=2 and pool the three runs (180 trials per searcher). Hand in the
# pooled table. Is the difference in path length between surge-cast and the Bayesian searcher larger than
# the spread between seeds? What fraction of compare-and-turn's readings were below the threshold?

show = 1                                           # which of the 60 trials to draw
fig, ax = plt.subplots(figsize=(9, 4.4))
for name, color in (('compare-and-turn', 'tab:orange'), ('surge-cast', 'tab:green'), ('infotaxis-style', 'tab:blue')):
    track = logs[name][:, show, :2]
    ax.plot(track[:, 0], track[:, 1], color=color, lw=1.2, label=name)
ax.plot(*SOURCE, '*', color='k', ms=14)
ax.set(xlim=(0, XMAX), ylim=(-YMAX, YMAX), aspect='equal', xlabel='x, along the wind (m)', ylabel='y (m)',
       title=f'Synthetic data: trial {show}, same plume and start for all three')
ax.legend(fontsize=8, loc='upper left')
plt.show()

# %% [markdown]
# ## 6. Task 2: response time and speed
#
# Module 17 gives the smear $d = v\tau$. Sweep both factors for surge-cast and plot success against $d$.
# If $d$ is the quantity that matters, points with different speeds fall on one curve.

# %%
SPEEDS = (0.1, 0.3, 0.6)                           # m/s
RESPONSE_TIMES = (0.5, 1.0, 2.5, 5.0, 10.0, 20.0)  # s


def sweep(make_searcher, n=40, seed=1):
    rows = []
    for v in SPEEDS:
        for t90 in RESPONSE_TIMES:
            r = run_trials(make_searcher(), n=n, seed=seed, speed=v, t90=t90)
            rows.append(dict(speed=v, t90=t90, smear_m=v * t90, **summarise(r)))
    return pd.DataFrame(rows)


swept = sweep(SurgeCast)
print(swept[['speed', 't90', 'smear_m', 'rate', 'median_path_m']].round(2).to_string(index=False))

fig, ax = plt.subplots(figsize=(7, 4.2))
for v, marker in zip(SPEEDS, 'osD'):
    g = swept[swept.speed == v]
    ax.errorbar(g.smear_m, g.rate, yerr=[g.rate - g.low, g.high - g.rate], marker=marker, capsize=3,
                label=f'{v} m/s')
ax.set(xscale='log', xlabel='smear d = v × response time (m)', ylabel='fraction reaching the source',
       ylim=(0, 1.05), title='Synthetic data: surge-cast with a level threshold')
ax.legend(title='speed')
plt.show()

# TASK 2: (a) read off the smear at which success falls below 90 %, and compare it with REACH and with the
# plume's width near the source. (b) Run sweep(Infotaxis) (about 30 s) and add it to the plot. Which
# searcher loses success, and which loses distance?

# %% [markdown]
# ## 7. Task 3: one failure, taken apart
#
# Take the slowest sensor at 0.3 m/s. Sort each failed trial into one of Module 17's three sub-tasks:
# never found the plume, lost it while tracking, or went past the source.

# %%
results, log = run_trials(SurgeCast(), seed=2, speed=0.3, t90=10.0, keep_log=True)


def classify(r):
    if r.found:
        return 'reached'
    if np.isnan(r.first_contact_s):
        return 'never made contact'
    if r.end_x < SOURCE[0] - REACH:
        return 'ended upwind of the source'
    return 'lost the plume'


results['outcome'] = results.apply(classify, axis=1)
print(results.outcome.value_counts().to_string())

failed = results.index[results.outcome != 'reached'][0]
track = log[:, failed, :]
hit = track[:, 2] > THRESHOLD
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(9, 7.5), height_ratios=[1.6, 1], layout='constrained')
ax1.plot(track[:, 0], track[:, 1], color='0.6', lw=1)
ax1.scatter(track[hit, 0], track[hit, 1], s=6, color='tab:red', label='detector says "hit"')
ax1.plot(*SOURCE, '*', color='k', ms=14)
ax1.set(xlim=(0, XMAX), ylim=(-YMAX, YMAX), aspect='equal', xlabel='x (m)', ylabel='y (m)',
        title=f'Synthetic data: failed trial {failed}, response time 10 s at 0.3 m/s')
ax1.legend(fontsize=8)
ax2.plot(np.arange(len(track)) * DT, track[:, 2], color='tab:red')
ax2.axhline(THRESHOLD, color='k', ls=':', lw=1)
ax2.set(xlabel='time (s)', ylabel='reading (arbitrary units)', yscale='symlog', xlim=(0, 60))
plt.show()

# TASK 3: (a) hand in the counts above and one sentence on what the picture shows. (b) Make the change
# described in SurgeCast.detect, rerun this cell and the sweep, and hand in the new success rates and
# median path lengths. (c) Say why the onset rule behaves differently.

# %% [markdown]
# ## 8. Task 4: a decision for stage B9
#
# The reference build's film has a response time of about 2.5 s.

# %%
for v in (0.05, 0.3):
    r = summarise(run_trials(SurgeCast(), n=40, seed=3, speed=v, t90=2.5))
    print(f'{v} m/s: smear {v * 2.5:.2f} m, reached {r["found"]}/{r["trials"]}, '
          f'median path {r["median_path_m"]:.1f} m, median time {r["median_time_s"]:.0f} s')

# TASK 4: choose a speed and a hit rule for the reference build and defend the choice in three sentences,
# using your numbers from tasks 2 and 3. State one thing this simulator leaves out that could change it.

# %% [markdown]
# ## ODK application · O6 · from simulation to a robot
#
# After the simulation, integrate one ODK on a slow mobile base using a documented interface. Audit
# time alignment with pose, measure end-to-end response under a supervised test, and choose speed from
# the resulting delay budget. Keep commanded pose, measured pose and chemical measurements distinct.
# **Hand in:** repeated trial outcomes and a Wilson interval, with simulation and physical trials
# labelled separately. The [ODK track](../../odk-track.md#o6) links the Isaac Sim/Isaac Lab route;
# success in a simulator does not establish physical plume navigation.
