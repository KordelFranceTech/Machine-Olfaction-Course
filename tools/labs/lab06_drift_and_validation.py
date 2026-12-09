# %% [markdown]
# # Lab 06 · Drift and validation
#
# Goes with stage B8 of the reference build. You score one classifier three ways on the six-day
# array record, look at the drift that separates the scores, try a correction that could run on the
# day, and give the classifier a way to say "unknown".
#
# The record is synthetic, and so are the isopropanol runs made in section 5. Nothing here is a
# measurement. Lines marked `# TASK` are yours to change; the code runs as it stands.
#
# For an ODK integration, read the application at the end and the
# [ODK data guide](../../odk-data.md). The synthetic values here are not ODK specifications.


# %%
from pathlib import Path
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script
np.set_printoptions(precision=3, suppress=True)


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
# ## 1. Load the record and apply the fault rule
#
# One row is one 60 s step. `y_e1_pct` to `y_e4_pct` are the percentage changes in conductance of the
# four elements. Each day opens and closes with a reference step of +20 % relative humidity. The
# fault rule of stage B8 was fixed before any label was read: a run is invalid if E1 and E2 differ
# by more than 10 % of their mean, or by 0.3 percentage points if that is larger.

# %%
CLASSES = ['ethanol', 'acetone', 'humidity']
Y_COLS = ['y_e1_pct', 'y_e2_pct', 'y_e3_pct', 'y_e4_pct']

features = pd.read_csv(data_dir() / 'build' / 'b8-array-features.csv', comment='#')
y_all = features[Y_COLS].to_numpy()
day_all = features['day'].to_numpy()
is_step = (features['role'] == 'step').to_numpy()
label_all = features['vapour'].map(CLASSES.index).to_numpy()
days = np.unique(day_all)

pair_gap = np.abs(y_all[:, 0] - y_all[:, 1])
flagged = pair_gap > np.maximum(0.10 * np.abs(y_all[:, 0] + y_all[:, 1]) / 2, 0.30)
print('runs:', len(features), '| flagged by day:', {int(d): int(flagged[day_all == d].sum()) for d in days})
assert len(features) == 174 and int(flagged.sum()) == 5 and not flagged[~is_step].any()

use = is_step & ~flagged
y, day, label = y_all[use], day_all[use], label_all[use]
level = features['level'].to_numpy()[use]
print('valid single-vapour steps:', len(y))

# %% [markdown]
# ## 2. One classifier, two ways to split
#
# Scale each run's four responses to unit length, so that the level drops out and the pattern
# remains. Classify by the three nearest neighbours. Score it on five random folds, then leaving
# out one whole day at a time.

# %%
def unit_length(v):
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def knn(train_x, train_label, test_x, k=3):
    dist = ((test_x[:, None, :] - train_x[None, :, :]) ** 2).sum(-1)
    nearest = np.argsort(dist, axis=1)[:, :k]
    return np.array([np.bincount(v, minlength=len(CLASSES)).argmax() for v in train_label[nearest]])


def cross_validate(x, folds):
    """Predicted label of every run, each predicted by a model that did not train on its fold."""
    pred = np.zeros_like(label)
    for test in folds:
        pred[test] = knn(x[~test], label[~test], x[test])
    return pred


n = len(y)
shuffled = np.random.default_rng(0).permutation(n)
random_folds = [np.isin(np.arange(n), shuffled[i::5]) for i in range(5)]
day_folds = [day == d for d in days]

pattern = unit_length(y)
ok_random = cross_validate(pattern, random_folds) == label
ok_by_day = cross_validate(pattern, day_folds) == label


def by_day(ok):
    return [round(100 * ok[day == d].mean()) for d in days]


print(f'random five-fold split:  {100 * ok_random.mean():.0f} %')
print(f'leave one day out:       {100 * ok_by_day.mean():.0f} %   by held-out day: {by_day(ok_by_day)}')
assert round(100 * ok_random.mean()) == 99 and round(100 * ok_by_day.mean()) == 71       # stage B8
assert min(by_day(ok_by_day)) == 33

# %% [markdown]
# The algorithm did not change between the two lines. Under the random split each test run has
# same-day neighbours in the training set. Count how often the nearest neighbour comes from the
# test run's own day.

# %%
dist = ((pattern[:, None, :] - pattern[None, :, :]) ** 2).sum(-1)
np.fill_diagonal(dist, np.inf)
same_day = day[dist.argmin(axis=1)] == day
print(f'nearest neighbour is from the same day for {100 * same_day.mean():.0f} % of runs; '
      f'chance would give {100 * np.mean([np.mean(day == d) for d in day]):.0f} %')
# TASK 1: tabulate true label against predicted label for the leave-one-day-out run
#         (pd.crosstab does it). Which two classes are confused, and which never are?

# %% [markdown]
# ## 3. Look at the drift
#
# The reference step is the same stimulus every day, so its response tracks each element's gain.

# %%
reference = np.array([y_all[(day_all == d) & ~is_step].mean(axis=0) for d in days])   # mean of the two steps
reference_first = np.array([y_all[(day_all == d) & ~is_step][0] for d in days])       # the opening step only
gain = reference / reference[0]
print('gain of each element against day 1 (rows are days):')
print(pd.DataFrame(gain, index=[f'day {d}' for d in days], columns=['E1', 'E2', 'E3', 'E4']).round(2))


def ratios(v):
    """The pattern of a run as two numbers: E3 and E4, each divided by the mean of the pair."""
    pair = (v[:, 0] + v[:, 1]) / 2
    return np.c_[v[:, 2] / pair, v[:, 3] / pair]


corrected_y = y / reference[day - 1]
fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.2))
for ax, q, title in [(axes[0], ratios(y), 'As measured'), (axes[1], ratios(corrected_y), 'Divided by the day\'s reference')]:
    for c, name in enumerate(CLASSES):
        for d in days:
            m = (label == c) & (day == d)
            ax.plot(q[m, 0], q[m, 1], 'osv^Dp'[d - 1], ms=5, color=f'C{c}', alpha=0.7,
                    label=name if d == 1 else None)
    ax.set_xlabel('E3 over the pair')
    ax.set_ylabel('E4 over the pair')
    ax.set_title(f'Synthetic: {title.lower()}')
axes[0].legend(title='marker shape = day')
fig.tight_layout()
plt.show()
# TASK 2: which element drifts most, and by what factor between its lowest and highest day?
#         On which day does the uncorrected classifier fail worst, and what moved on that day?

# %% [markdown]
# ## 4. Correct with the reference, and say what the model saw
#
# Divide each response by that element's reference response of the day, rescale, and score again.
# This is calibration transfer with one standard (Module 15). It uses two labelled humidity steps
# from the test day and no vapour label from it.

# %%
corrected = unit_length(corrected_y)
ok_by_day_ref = cross_validate(corrected, day_folds) == label
print(f'leave one day out, with the reference: {100 * ok_by_day_ref.mean():.0f} %   by day: {by_day(ok_by_day_ref)}')
assert round(100 * ok_by_day_ref.mean()) == 96 and min(by_day(ok_by_day_ref)) == 85                # stage B8

# %% [markdown]
# Two stricter questions. The closing reference step is not available while the day is running, so
# repeat the correction with the opening step alone. And a model in use has seen no later day, so
# train on days 1 to 3 and test on days 4 to 6.

# %%
corrected_live = unit_length(y / reference_first[day - 1])
ok_live = cross_validate(corrected_live, day_folds) == label
print(f'leave one day out, opening reference only: {100 * ok_live.mean():.0f} %   by day: {by_day(ok_live)}')

early, late = day <= 3, day > 3
forward = {}
for name, x in [('no correction', pattern), ('both reference steps', corrected), ('opening reference only', corrected_live)]:
    forward[name] = float((knn(x[early], label[early], x[late]) == label[late]).mean())
    print(f'train on days 1-3, test on days 4-6, {name:23s} {100 * forward[name]:.0f} %')
assert round(100 * ok_live.mean()) == 94 and forward['no correction'] < 0.5 < 0.9 < forward['both reference steps']
# TASK 3: the reference is a humidity step, yet most of the remaining errors are ethanol and acetone
#         runs on days 3 and 4. Use the first ethanol and the first acetone step of each day as two
#         more standards (stage B8, variants) and report what that buys. Those runs must then leave the test set.

# %% [markdown]
# ## 5. An unknown vapour
#
# The classifier knows three classes and will give one of them to anything. Make 36 isopropanol
# steps, six on each day, with a response pattern the model has never seen. The pattern is a
# placeholder. Each day's gains are those the reference steps measured, with a little day-to-day
# and run-to-run scatter on top.

# %%
S_ISOPROPANOL = np.array([1.2, 1.2, 1.2, 0.20])     # % conductance per 1000 ppm on E1..E4; invented
SIGMA_Y = 0.055                                     # % conductance, noise of one element (stage B8)


def unknown_runs(seed=7):
    rng = np.random.default_rng(seed)
    rows = []
    for d in days:
        day_factor = np.exp(np.array([0.05, 0.05, 0.05, 0.15]) * rng.standard_normal(4))
        day_factor[1] = day_factor[0]                # the twins share a film lot and a day
        for ppm in (1000, 1000, 2000, 2000, 4000, 4000):
            delivered = np.exp(0.03 * rng.standard_normal())            # dilution error, shared by all films
            response = gain[d - 1] * day_factor * S_ISOPROPANOL * ppm / 1000 * delivered
            rows.append((d, ppm, *(response + SIGMA_Y * rng.standard_normal(4))))
    table = np.array(rows)
    return table[:, 0].astype(int), table[:, 1], table[:, 2:]


day_u, level_u, y_u = unknown_runs()
corrected_u = y_u / reference[day_u - 1]
forced = np.zeros(len(y_u), dtype=int)
for d in days:
    train = day != d
    forced[day_u == d] = knn(corrected[train], label[train], unit_length(corrected_u[day_u == d]))
print('isopropanol runs labelled as:', {CLASSES[c]: int((forced == c).sum()) for c in range(3)})

# %% [markdown]
# Give the model a way to decline. With class means and one pooled covariance, the squared distance
# of a run to each class is `D2 = (x - mu)' inv(Sigma) (x - mu)`. Abstain when the smallest `D2`
# exceeds the 99 % point of a chi-squared distribution. Module 15 quotes 13.3 for four features.
# With the level divided out and the twins merged, a pattern has two free numbers, the two ratios
# plotted above, and the limit is 9.2.

# %%
LIMIT = stats.chi2.ppf(0.99, df=2)
assert abs(stats.chi2.ppf(0.99, df=4) - 13.3) < 0.03 and abs(LIMIT - 9.21) < 0.01


def fit_classes(q, lab):
    mu = np.array([q[lab == c].mean(axis=0) for c in range(len(CLASSES))])
    resid = q - mu[lab]
    return mu, resid.T @ resid / (len(q) - len(CLASSES))


def nearest_d2(q, mu, cov):
    diff = q[:, None, :] - mu[None, :, :]
    return np.einsum('nki,ij,nkj->nk', diff, np.linalg.inv(cov), diff).min(axis=1)


def abstention(y_known, y_unknown, x_known):
    """Leave one day out. Returns: answered (known runs), correct (known runs), rejected (unknown runs)."""
    q, q_u = ratios(y_known), ratios(y_unknown)
    answered = np.zeros(len(q), dtype=bool)
    correct = np.zeros(len(q), dtype=bool)
    rejected = np.zeros(len(q_u), dtype=bool)
    for d in days:
        train, test = day != d, day == d
        mu, cov = fit_classes(q[train], label[train])
        answered[test] = nearest_d2(q[test], mu, cov) <= LIMIT
        correct[test] = knn(x_known[train], label[train], x_known[test]) == label[test]
        rejected[day_u == d] = nearest_d2(q_u[day_u == d], mu, cov) > LIMIT
    return answered, correct, rejected


results = {}
for name, yk, yu, xk in [('with the reference', corrected_y, corrected_u, corrected),
                         ('no correction', y, y_u, pattern)]:
    answered, correct, rejected = abstention(yk, yu, xk)
    results[name] = (answered, correct, rejected)
    print(f'{name:19s} coverage {100 * answered.mean():.0f} %, accuracy when it answers {100 * correct[answered].mean():.0f} %, '
          f'answered correctly {100 * (answered & correct).mean():.0f} % of all runs, '
          f'isopropanol rejected {100 * rejected.mean():.0f} %')
    print(f'{"":19s} coverage by held-out day: {[round(100 * answered[day == d].mean()) for d in days]}')

answered, correct, rejected = results['with the reference']
assert rejected.mean() > 0.85 and 0.80 < answered.mean() < 0.90 and results['no correction'][2].mean() < 0.2

# %% [markdown]
# The picture, with the classes fitted on all six days. Each ellipse is the limit `D2 = 9.2`.

# %%
q, q_u = ratios(corrected_y), ratios(corrected_u)
mu, cov = fit_classes(q, label)
angle = np.linspace(0, 2 * np.pi, 200)
ring = np.sqrt(LIMIT) * np.linalg.cholesky(cov) @ np.array([np.cos(angle), np.sin(angle)])
fig, ax = plt.subplots(figsize=(6.4, 4.8))
for c, name in enumerate(CLASSES):
    ax.plot(q[label == c, 0], q[label == c, 1], 'o', ms=4, color=f'C{c}', alpha=0.6, label=name)
    ax.plot(mu[c, 0] + ring[0], mu[c, 1] + ring[1], color=f'C{c}', lw=1.2)
ax.plot(q_u[:, 0], q_u[:, 1], 'kx', ms=7, mew=1.8, label='isopropanol (never trained)')
ax.set_xlabel('E3 over the pair, reference-corrected')
ax.set_ylabel('E4 over the pair, reference-corrected')
ax.set_title('Synthetic: three known classes and a stranger')
ax.legend()
fig.tight_layout()
plt.show()
# TASK 4: the rule promises to refuse 1 % of genuine runs. Count what it refuses, and on which days.
#         Then fit one covariance per class instead of a pooled one and report coverage, accuracy
#         when it answers, and isopropanol rejected. Which of the three numbers would you give up?

# %% [markdown]
# ## ODK application · O4 · a session the model has not seen
#
# Record the same permitted conditions on at least three days, retaining baseline periods,
# temperature, humidity and session labels. Use your own named features rather than relabelling them
# as the notebook's four film-conductance columns. Fit baseline correction, scaling and model choices
# on the training days, then test the held-out day. **Hand in:** random-split and leave-one-day-out
# scores, a temperature-and-humidity-only baseline and a record of rejected or missing samples. Treat
# performance as discrimination of these recorded conditions, not identification of arbitrary gases.
# See [O4](../../odk-track.md#o4).
