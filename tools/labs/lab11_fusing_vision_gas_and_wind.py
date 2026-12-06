# %% [markdown]
# # Lab 11: fusing vision, gas and wind
#
# **Everything here is synthetic.** The lane, the camera's scores, the wind and every gas reading come from
# a toy model with invented parameters. No number is a measurement of any device or room.
#
# The question: what does each sense add to a belief about where a source is, and what happens when one
# sense is missing, wrong or late?
#
# The notebook builds the grid belief of Module 19 on the 5 m by 3 m lane of stage B9, with the same model
# and the same random seed as that module's figures, so its ablation prints the numbers shown there.
# Lines marked `# TASK` are yours to change.
#
# For an ODK integration, read the application at the end and the
# [ODK data guide](../../odk-data.md). The synthetic values here are not ODK specifications.


# %%
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script

LX, LY, CELL = 5.0, 3.0, 0.25                      # lane and cell size, m. The wind blows along +x
GX = np.arange(CELL / 2, LX, CELL)                 # cell centres
GY = np.arange(CELL / 2, LY, CELL)
CX, CY = np.meshgrid(GX, GY)                       # 12 rows by 20 columns: 240 candidate source cells
NEAR = 0.3                                         # m: an estimate this close to the source counts as found

# %% [markdown]
# ## 1. The three senses as data
#
# **Camera.** A table of objects with a score each: the chance that this object is the source.
# **Gas and wind.** One row per reading: where the robot was, the wind direction it measured (degrees
# from the +x axis) and whether the gas units reported a hit. A hit is a bout, as at stage B9, with the
# two units already pooled into one decision.

# %%
camera = pd.DataFrame({'object': ['A', 'B', 'C'], 'x_m': [3.625, 0.875, 1.125], 'y_m': [2.375, 1.375, 0.625],
                       'score': [0.5, 0.3, 0.2]})
UNSEEN = (2.125, 2.125)                            # a source position the camera has no object for


def sweep_path(step=0.125):
    """Three crosswind passes, each nearer the upwind end. One reading every 0.125 m: 85 in all."""
    way = [(4.5, 0.25), (4.5, 2.75), (3.0, 2.75), (3.0, 0.25), (1.5, 0.25), (1.5, 2.75)]
    pts = [np.array(way[0], float)]
    for a, b in zip(way[:-1], way[1:]):
        a, b = np.array(a, float), np.array(b, float)
        n = int(round(np.linalg.norm(b - a) / step))
        pts += [a + (b - a) * k / n for k in range(1, n + 1)]
    return np.array(pts)


PATH = sweep_path()
assert len(PATH) == 85

# %% [markdown]
# ## 2. The gas model
#
# If the source were at $(s_x, s_y)$, a robot a distance $d$ downwind of it and $c$ to the side records a
# hit with probability
#
# $$ P(\text{hit}) = p_f + (p_0 - p_f)\,e^{-d/\lambda}\exp\!\left(-\frac{c^2}{2(\sigma_0 + \beta d)^2}\right) \quad (d > 0), \qquad p_f \text{ otherwise.} $$
#
# The five parameters are design values, not measurements. Without a wind reading every direction is
# equally likely, and the model is averaged over direction.

# %%
P_FALSE, P_PEAK, DECAY, WIDTH0, SPREAD = 0.02, 0.60, 4.0, 0.15, 0.15


def hit_probability(sx, sy, rx, ry, wind_angle=0.0):
    """Chance of a hit at the robot (rx, ry) for a source at (sx, sy). wind_angle in radians from +x."""
    ux, uy = np.cos(wind_angle), np.sin(wind_angle)
    dx, dy = rx - sx, ry - sy
    down = dx * ux + dy * uy
    cross = -dx * uy + dy * ux
    width = WIDTH0 + SPREAD * np.maximum(down, 0)
    plume = np.exp(-np.maximum(down, 0) / DECAY) * np.exp(-cross ** 2 / (2 * width ** 2))
    return np.where(down > 0, P_FALSE + (P_PEAK - P_FALSE) * plume, P_FALSE)


def hit_probability_no_wind(sx, sy, rx, ry, n=72):
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.mean([hit_probability(sx, sy, rx, ry, a) for a in angles], axis=0)


def simulate_hits(rng, source, wind_sd_deg=8.0):
    """Hits along the sweep for one trial. The true wind is a few degrees off the direction the robot
    is told, and stays there for the whole trial."""
    angle = np.radians(wind_sd_deg) * rng.standard_normal()
    return rng.random(len(PATH)) < hit_probability(source[0], source[1], PATH[:, 0], PATH[:, 1], angle)


# One trial in the format a real lane session would have. The source is object B.
demo_source = tuple(camera.loc[1, ['x_m', 'y_m']])
readings = pd.DataFrame({'x_m': PATH[:, 0], 'y_m': PATH[:, 1], 'wind_deg': 0.0,
                         'hit': simulate_hits(np.random.default_rng(11), demo_source).astype(int)})
print(readings.head(3).to_string(index=False))
print(f'{len(readings)} readings, {readings.hit.sum()} hits')

# %% [markdown]
# ## 3. Task 1: prior, one update, one trial
#
# The prior puts the camera's scores on the cells that hold its objects and spreads a floor
# $\epsilon$ over every cell, for sources the camera missed. Bayes' rule then multiplies the belief by
# the likelihood of each reading and renormalises.

# %%
def cell_of(x, y):
    return np.abs(GY - y).argmin(), np.abs(GX - x).argmin()


def camera_prior(camera, floor=0.10):
    prior = np.full(CX.shape, floor / CX.size)
    for row in camera.itertuples():
        prior[cell_of(row.x_m, row.y_m)] += (1 - floor) * row.score
    return prior / prior.sum()


def update(belief, likelihood):
    posterior = belief * likelihood
    return posterior / posterior.sum()


# The worked example of Module 19: one hit with the robot at (3.125, 1.375).
robot = (3.125, 1.375)
like = {r.object: round(float(hit_probability(r.x_m, r.y_m, *robot)), 2) for r in camera.itertuples()}
joint = {k: s * like[k] for k, s in zip(camera.object, camera.score)}
posterior = {k: round(v / sum(joint.values()), 2) for k, v in joint.items()}
print('likelihood of the hit', like, ' posterior', posterior)
assert like == {'A': 0.02, 'B': 0.35, 'C': 0.11} and posterior == {'A': 0.07, 'B': 0.77, 'C': 0.16}

on_grid = update(camera_prior(camera), hit_probability(CX, CY, *robot))
print('on the grid with a floor of 0.10: B =', round(float(on_grid[cell_of(0.875, 1.375)]), 2))

# TASK 1a: repeat the three-object calculation for a miss, and for the same hit counted twice.


def run_trial(readings, prior, use_wind=True, keep=()):
    """Sequential update along one table of readings. Returns the final belief and snapshots."""
    belief, shots = prior.copy(), {}
    for t, row in enumerate(readings.itertuples()):
        if use_wind:
            p = hit_probability(CX, CY, row.x_m, row.y_m, np.radians(row.wind_deg))
        else:
            p = hit_probability_no_wind(CX, CY, row.x_m, row.y_m)
        belief = update(belief, p if row.hit else 1 - p)
        if t in keep:
            shots[t] = belief.copy()
    return belief, shots


def estimate(belief):
    iy, ix = np.unravel_index(belief.argmax(), belief.shape)
    return GX[ix], GY[iy]


prior = camera_prior(camera)
final, shots = run_trial(readings, prior, keep=(20, 52, 84))        # the end of each crosswind pass
fig, axes = plt.subplots(1, 4, figsize=(13, 3.1), layout='constrained')
for ax, (title, b) in zip(axes, [('prior from the camera', prior), ('after pass 1', shots[20]),
                                 ('after pass 2', shots[52]), ('after pass 3', shots[84])]):
    ax.imshow(b ** 0.3, origin='lower', extent=(0, LX, 0, LY), cmap='magma')
    ax.plot(PATH[:, 0], PATH[:, 1], color='w', lw=0.5, alpha=0.5)
    ax.plot(*demo_source, marker='o', ms=15, mfc='none', mec='cyan', mew=1.5)
    for row in camera.itertuples():
        ax.text(row.x_m + 0.15, row.y_m, row.object, color='w', fontsize=9, va='center')
    ax.set(title=title, xlabel='x, along the wind (m)')
axes[0].set_ylabel('y (m)')
fig.suptitle('Synthetic data: belief about the source position (ring: the true source, object B)')
plt.show()
ex, ey = estimate(final)
print(f'estimate ({ex:.3f}, {ey:.3f}), error {np.hypot(ex - demo_source[0], ey - demo_source[1]):.2f} m')

# TASK 1b: plot the probability on the true cell against the reading number. Which readings moved it most?

# %% [markdown]
# ## 4. Task 2: remove one sense at a time
#
# 400 trials. The source is A in half of them, B in 30 % and C in 20 %, so the camera's scores are
# calibrated. In logarithms each reading adds one term per cell, so a whole trial is one matrix product.

# %%
LIKE_WIND = np.array([hit_probability(CX, CY, x, y).ravel() for x, y in PATH])           # (85, 240)
LIKE_NONE = np.array([hit_probability_no_wind(CX, CY, x, y).ravel() for x, y in PATH])
FLAT = np.full(CX.shape, 1.0 / CX.size)


def localise(hits, prior, table, poses=slice(None)):
    """Most probable cell for each trial, and the probability the belief gives it. hits has shape
    (trials, readings); table holds the hit chance for every pose and candidate cell; poses selects
    which rows of the table the readings are paired with."""
    table = table[poses]
    with np.errstate(divide='ignore'):
        log_post = np.log(prior.ravel()) + hits @ np.log(table) + (1 - hits) @ np.log(1 - table)
    best = log_post.argmax(axis=1)
    confidence = 1.0 / np.exp(log_post - log_post.max(axis=1, keepdims=True)).sum(axis=1)
    return CX.ravel()[best], CY.ravel()[best], confidence


def found(hits, sources, prior, table, **kw):
    ex, ey, _ = localise(hits, prior, table, **kw)
    return np.hypot(ex - sources[:, 0], ey - sources[:, 1]) <= NEAR


def wilson(k, n, z=1.96):
    centre = (k + z * z / 2) / (n + z * z)
    half = z * np.sqrt(k * (n - k) / n + z * z / 4) / (n + z * z)
    return centre - half, centre + half


TRIALS = 400
counts = np.round(camera.score.to_numpy() * TRIALS).astype(int)
sources = np.repeat(camera[['x_m', 'y_m']].to_numpy(), counts, axis=0)                   # A, then B, then C
rng = np.random.default_rng(19)
hits_seen, hits_unseen = np.empty((TRIALS, len(PATH))), np.empty((TRIALS, len(PATH)))
for i in range(TRIALS):
    hits_seen[i] = simulate_hits(rng, sources[i])          # the source is an object the camera saw
    hits_unseen[i] = simulate_hits(rng, UNSEEN)            # the source is something it did not see

top = camera.loc[camera.score.idxmax()]
results = {'vision only': np.hypot(top.x_m - sources[:, 0], top.y_m - sources[:, 1]) <= NEAR,
           'gas only': found(hits_seen, sources, FLAT, LIKE_NONE),
           'gas + wind': found(hits_seen, sources, FLAT, LIKE_WIND),
           'gas + vision': found(hits_seen, sources, prior, LIKE_NONE),
           'gas + wind + vision': found(hits_seen, sources, prior, LIKE_WIND)}


def table_of(results):
    rows = []
    for name, ok in results.items():
        lo, hi = wilson(ok.sum(), ok.size)
        rows.append(dict(senses=name, found=int(ok.sum()), percent=round(100 * ok.mean()),
                         low=round(100 * lo), high=round(100 * hi)))
    return pd.DataFrame(rows).set_index('senses')


ablation = table_of(results)
print(ablation.to_string())
assert list(ablation.percent) == [50, 0, 28, 70, 96]       # the numbers in Module 19's figure

# TASK 2: hand in this table. Which single sense, added to gas, helps most? Then split the last row by
# which object was the source (sources[:200] are A, the next 120 B, the last 80 C).

# %% [markdown]
# ## 5. Task 3: a camera that is wrong
#
# Now the source is at a place where the camera saw nothing. Compare a prior with the floor, a prior
# without it, and no camera at all.

# %%
unseen = np.tile(UNSEEN, (TRIALS, 1))
priors = {'gas + wind, camera left out': FLAT, 'all three, floor 0.10': prior,
          'all three, no floor': camera_prior(camera, floor=0.0)}
wrong = table_of({name: found(hits_unseen, unseen, pr, LIKE_WIND) for name, pr in priors.items()})
# How often does the belief end more than 90 % sure of a cell that is not the source?
wrong['sure_and_wrong_pct'] = [round(100 * np.mean(~found(hits_unseen, unseen, pr, LIKE_WIND)
                                                   & (localise(hits_unseen, pr, LIKE_WIND)[2] > 0.9)))
                               for pr in priors.values()]
print(wrong.to_string())
assert list(wrong.percent) == [23, 16, 0]                  # the numbers in Module 19's figure

FLOORS = (0.0, 0.01, 0.03, 0.1, 0.3, 0.6, 0.9, 1.0)
sweep = pd.DataFrame({'floor': FLOORS,
                      'camera_right_pct': [100 * found(hits_seen, sources, camera_prior(camera, f), LIKE_WIND).mean()
                                           for f in FLOORS],
                      'camera_wrong_pct': [100 * found(hits_unseen, unseen, camera_prior(camera, f), LIKE_WIND).mean()
                                           for f in FLOORS]})
print(sweep.round({'camera_right_pct': 0, 'camera_wrong_pct': 0}).to_string(index=False))

fig, ax = plt.subplots(figsize=(6.5, 3.8))
ax.plot(sweep.floor, sweep.camera_right_pct, 'o-', label='source is one of the seen objects')
ax.plot(sweep.floor, sweep.camera_wrong_pct, 's-', label='source is something the camera missed')
ax.set(xlabel='floor ε (share of the prior spread over all cells)', ylabel='found within 0.3 m (%)',
       title='Synthetic data: the cost and the value of the floor')
ax.set_xscale('symlog', linthresh=0.01)
ax.legend(fontsize=8)
plt.show()

# TASK 3: hand in both tables and the plot. If the camera misses the source in one trial out of ten, which
# floor gives the highest overall success, and by how much? What would you measure to set it on a real robot?

# %% [markdown]
# ## 6. Task 4: a reading that arrives late
#
# A sensor with response time $\tau$ on a robot moving at $v$ logs each hit a distance $v\tau$ further
# along the path. With one reading every 0.125 m, the reference build at 0.05 m/s is one reading late
# and at 0.3 m/s six readings late. Delay the hit record and pair it, wrongly, with the pose at which it
# was logged.

# %%
def delayed(hits, k):
    """The same hits, logged k readings late. The first k logged readings are misses."""
    late = np.zeros_like(hits)
    late[:, k:] = hits[:, :hits.shape[1] - k]
    return late


rows = []
for k in (0, 1, 2, 4, 6):
    ok = found(delayed(hits_seen, k), sources, prior, LIKE_WIND)
    rows.append(dict(readings_late=k, displacement_m=k * 0.125, found_pct=round(100 * ok.mean())))
lag = pd.DataFrame(rows)
print(lag.to_string(index=False))

# TASK 4: repair it. If the delay k is known, the reading logged at step t belongs to the pose at step
# t - k. Use the `poses` argument of found(): found(delayed(hits_seen, k)[:, k:], sources, prior, LIKE_WIND,
# poses=slice(0, len(PATH) - k)). Hand in the table with a third column for the repaired filter, and the
# speed you would choose for stage B9 if the lag could not be corrected.

# %% [markdown]
# ## ODK application · O6–O7 · gas, vision and model comparison
#
# Use one ODK with separately logged camera, pose and wind data, if available. Document each clock and
# its uncertainty before joining records; keep unmatched observations missing. Compare gas-only,
# vision-only and combined decisions on held-out trials. For OVLM, record the interface, model version
# when available, inputs, prompt and output; use the app's edge model or an explicitly chosen cloud
# endpoint with a key. Cloud requests send their inputs off the device. Do not assume a response
# contains calibrated source probabilities or the grid fields used by this notebook. **Hand in:** the
# ablation, latency and failure cases. See [O6](../../odk-track.md#o6) and
# [O7](../../odk-track.md#o7).
