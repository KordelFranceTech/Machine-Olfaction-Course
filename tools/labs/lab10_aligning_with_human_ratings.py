# %% [markdown]
# # Lab 10: aligning with human ratings
#
# **Everything here is invented.** The "panel" is a random-number generator, its ratings were made up for
# this exercise and are taken from no panel study, and the array responses come from the course's
# placeholder response matrix. Nothing below says how ethanol, acetone or isopropanol smell to anyone, or
# what any sensor does. The notebook teaches a method: representational similarity analysis.
#
# The question: does an array order the differences between six stimuli as a panel does, and how far can
# the answer be trusted?
#
# The notebook carries out the six-stimulus test of Module 18 and starts from the same random seed, so its
# first numbers are the ones printed there. Lines marked `# TASK` are yours to change.
#
# For an ODK integration, read the application at the end and the
# [ODK data guide](../../odk-data.md). The synthetic values here are not ODK specifications.


# %%
import itertools
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import rankdata, spearmanr

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script

# %% [markdown]
# ## 1. Six stimuli, two invented data sets
#
# The stimuli are ethanol, acetone, isopropanol and their three equal mixtures, 2000 ppm in total.
#
# **Panel side.** Twenty simulated raters score each stimulus on five descriptors from 0 to 100. Each
# rater scales and shifts an invented "true" profile and adds noise. A mixture's profile is the mean of
# its components, except that the sharper component dominates the "sharp" rating.
#
# **Array side.** Four elements, six runs per stimulus. The response is linear in composition with the
# matrix `S` (ethanol and acetone columns from Module 13; the isopropanol column is invented). Each run
# is scaled to unit length, as at stage B8.

# %%
STIMULI = ['E', 'A', 'I', 'E+A', 'E+I', 'A+I']            # ethanol, acetone, isopropanol, equal mixtures
COMPOSITION = 2.0 * np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1],
                              [.5, .5, 0], [.5, 0, .5], [0, .5, .5]])    # units of 1000 ppm
DESCRIPTORS = ['alcoholic', 'sweet', 'fruity', 'sharp', 'medicinal']
PURE_RATING = np.array([[70., 35., 20., 25., 30.],        # ethanol      (invented)
                        [15., 45., 50., 70., 20.],        # acetone      (invented)
                        [60., 20., 10., 45., 65.]])       # isopropanol  (invented)
S = np.array([[1.00, 1.30, 1.20],                         # E1  % conductance change per 1000 ppm
              [1.00, 1.30, 1.20],                         # E2, the twin of E1
              [1.50, 1.10, 1.30],                         # E3
              [0.255, 0.495, 0.22]])                      # E4
SIGMA_Y = 0.055                                           # % per element per run (stage B8, synthetic)


def true_profiles():
    frac = COMPOSITION / COMPOSITION.sum(axis=1, keepdims=True)
    truth = frac @ PURE_RATING
    sharp = DESCRIPTORS.index('sharp')
    truth[:, sharp] = 0.75 * np.where(frac > 0, PURE_RATING[:, sharp], 0).max(axis=1) + 0.25 * truth[:, sharp]
    return truth


def make_panel(rng, n_raters=20, noise=26.0):
    """Ratings with shape (raters, stimuli, descriptors)."""
    truth = true_profiles()
    gain = rng.normal(1.0, 0.25, (n_raters, 1, 1))        # how much of the scale a rater uses
    offset = rng.normal(0.0, 8.0, (n_raters, 1, 1))       # where on the scale a rater sits
    return np.clip(gain * truth + offset + rng.normal(0, noise, (n_raters,) + truth.shape), 0, 100)


def make_runs(rng, n_repeats=6):
    """Raw array responses with shape (repeats, stimuli, elements), in % conductance change."""
    clean = COMPOSITION @ S.T
    return clean + rng.normal(0, SIGMA_Y, (n_repeats,) + clean.shape)


def unit_length(raw, elements=(0, 1, 2, 3)):
    """Keep the listed elements and scale every run to unit length."""
    kept = raw[..., list(elements)]
    return kept / np.linalg.norm(kept, axis=-1, keepdims=True)


rng = np.random.default_rng(18)
ratings = make_panel(rng)
raw_runs = make_runs(rng)
runs = unit_length(raw_runs)
print('ratings', ratings.shape, ' runs', runs.shape)
print(pd.DataFrame(ratings.mean(axis=0), index=STIMULI, columns=DESCRIPTORS).round(0).to_string())

# %% [markdown]
# ## 2. Task 1: two dissimilarity matrices
#
# The panel gives five numbers per stimulus and the array four. They share no axes, so compare distances
# inside each space: $D_{ij} = \lVert \mathbf m_i - \mathbf m_j \rVert$ between mean vectors.

# %%
PAIRS = list(itertools.combinations(range(6), 2))         # the 15 pairs with i < j


def rdm(points):
    """Euclidean dissimilarity matrix between the rows of points."""
    diff = points[:, None, :] - points[None, :, :]
    return np.sqrt((diff ** 2).sum(axis=-1))


def upper(matrix):
    """The entries above the diagonal, in the order of itertools.combinations."""
    m = matrix.shape[0]
    return np.array([matrix[i, j] for i, j in itertools.combinations(range(m), 2)])


D_panel = rdm(ratings.mean(axis=0))
D_array = rdm(runs.mean(axis=0))

fig, axes = plt.subplots(1, 2, figsize=(9, 4))
fig.suptitle('Synthetic data: dissimilarity between stimuli, scaled to the largest entry')
for ax, D, title in ((axes[0], D_panel, 'Panel (invented ratings)'), (axes[1], D_array, 'Array (synthetic responses)')):
    shown = D / D.max()
    ax.imshow(shown, cmap='viridis', vmin=0, vmax=1)
    ax.set_xticks(range(6), STIMULI)
    ax.set_yticks(range(6), STIMULI)
    ax.set_title(title)
    for i in range(6):
        for j in range(6):
            if i != j:
                ax.text(j, i, f'{shown[i, j]:.2f}', ha='center', va='center', fontsize=8,
                        color='k' if shown[i, j] > 0.6 else 'w')
plt.show()

# TASK 1: which pair of pure vapours does each space put farthest apart? After Task 2, replace the
# Euclidean distance in rdm() by one minus the Pearson correlation between profiles (1 - np.corrcoef(points))
# and score again. Which metric would you have chosen before seeing either score?

# %% [markdown]
# ## 3. Task 2: score, then test by relabelling
#
# The score $\rho_{SH}$ is the Spearman rank correlation over the 15 pairs. The pairs share stimuli, so
# they are not 15 independent points. The test relabels the six stimuli of one matrix in all
# $6! = 720$ ways and asks how often a relabelled matrix scores at least as high.

# %%
def relabel_table(m):
    """For each permutation of m stimuli, where each pair's entry comes from in the upper triangle."""
    pairs = list(itertools.combinations(range(m), 2))
    index = {pair: k for k, pair in enumerate(pairs)}
    return np.array([[index[tuple(sorted((p[i], p[j])))] for i, j in pairs]
                     for p in itertools.permutations(range(m))])


TABLES = {m: relabel_table(m) for m in (4, 5, 6)}


def relabelling_test(Da, Db):
    """Spearman score between two dissimilarity matrices, its exact p-value, and the null scores."""
    a, b = rankdata(upper(Da)), rankdata(upper(Db))
    a, b = (a - a.mean()) / a.std(), (b - b.mean()) / b.std()
    score = float(np.mean(a * b))
    null = (a[TABLES[Da.shape[0]]] * b).mean(axis=1)      # every relabelling of the first matrix
    return score, float(np.mean(null >= score - 1e-12)), null


rho_sh, p_exact, null = relabelling_test(D_array, D_panel)
print(f'score {rho_sh:.2f}; exact p = {p_exact:.4f} = {round(p_exact * len(null))}/{len(null)}')
print(f'p-value from a correlation table, which treats the 15 pairs as independent: '
      f'{spearmanr(upper(D_array), upper(D_panel))[1] / 2:.4f} (one-sided)')
assert round(rho_sh, 2) == 0.67 and round(p_exact * 720) == 1          # the numbers printed in Module 18

fig, axes = plt.subplots(1, 2, figsize=(9, 3.8))
axes[0].scatter(upper(D_array) / D_array.max(), upper(D_panel) / D_panel.max(), s=40)
for (i, j), x, y in zip(PAIRS, upper(D_array) / D_array.max(), upper(D_panel) / D_panel.max()):
    if j < 3:                                             # label the three pairs of pure vapours
        axes[0].annotate(f'{STIMULI[i]}–{STIMULI[j]}', (x, y), xytext=(5, -3), textcoords='offset points', fontsize=8)
axes[0].set(xlabel='array dissimilarity (scaled)', ylabel='panel dissimilarity (scaled)',
            title=f'Synthetic data: 15 pairs, score {rho_sh:.2f}')
axes[1].hist(null, bins=30, color='0.6')
axes[1].axvline(rho_sh, color='tab:red')
axes[1].set(xlabel='score after relabelling', ylabel='relabellings out of 720', title='All 720 relabellings (red: the true one)')
plt.show()

# TASK 2: hand in the score, the exact p-value and the histogram. What is the smallest p-value this test
# could ever return for six stimuli? For four?

# %% [markdown]
# ## 4. Task 3: baselines
#
# A score needs something to beat. The first baseline uses no sensor at all: the distance between what
# was put in each bottle.

# %%
D_composition = rdm(COMPOSITION)
rho_comp, p_comp, _ = relabelling_test(D_composition, D_panel)
print(f'composition alone: score {rho_comp:.2f}; exact p = {p_comp:.4f} = {round(p_comp * 720)}/720; '
      f'from a correlation table {spearmanr(upper(D_composition), upper(D_panel))[1] / 2:.4f}')
assert round(rho_comp, 2) == 0.70

# TASK 3: score the array again without E3, then without E4, then with the twins alone. The elements are
# numbered from zero, so unit_length(raw_runs, elements=(0, 1, 3)) drops E3. Which element carries the
# agreement, and does the array beat the composition baseline? Why can the composition score never have
# a p-value below 6/720?

# %% [markdown]
# ## 5. Task 4: the noise ceiling
#
# Neither matrix is exact. Split each side's repeats into two halves, build a matrix from each half and
# correlate them: $r_{hh}$. The Spearman–Brown step $R = 2r_{hh}/(1 + r_{hh})$ estimates the reliability of
# the full set, and noise alone caps the score at $\sqrt{R_S R_H}$. One split can flatter or punish, so
# Module 18 averages $R$ over many random splits.

# %%
def reliability(repeats, first, second):
    """Split-half reliability of a dissimilarity matrix, stepped up to the full number of repeats."""
    r_hh = spearmanr(upper(rdm(repeats[first].mean(axis=0))), upper(rdm(repeats[second].mean(axis=0))))[0]
    return 2 * r_hh / (1 + r_hh)


# One split: raters 0, 2, 4, ... against raters 1, 3, 5, ..., and runs 0, 2, 4 against runs 1, 3, 5.
one_panel = reliability(ratings, np.arange(0, 20, 2), np.arange(1, 20, 2))
one_array = reliability(runs, [0, 2, 4], [1, 3, 5])
print(f'odd-even split:     panel {one_panel:.2f}, array {one_array:.2f}, ceiling {np.sqrt(one_panel * one_array):.2f}')

# A thousand random splits, as in Module 18. Column 0 is the panel, column 1 the array.
split_rng = np.random.default_rng(1818)
splits = []
for _ in range(1000):
    a, b = split_rng.permutation(20), split_rng.permutation(6)
    splits.append((reliability(ratings, a[:10], a[10:]), reliability(runs, b[:3], b[3:])))
splits = np.array(splits)
R_panel, R_array = splits.mean(axis=0)
ceiling = np.sqrt(R_panel * R_array)
print(f'1000 random splits: panel {R_panel:.2f}, array {R_array:.2f}, ceiling {ceiling:.2f}')
assert (round(R_panel, 2), round(R_array, 2), round(ceiling, 2)) == (0.85, 0.95, 0.90)   # as in Module 18

# Two checks that only invented data allow, because here the noise-free answer is known.
D_truth = rdm(true_profiles())
D_clean = rdm(unit_length(COMPOSITION @ S.T))
print(f'panel matrix against its own noise-free version: {spearmanr(upper(D_panel), upper(D_truth))[0]:.2f} '
      f'(estimated from the splits: {np.sqrt(R_panel):.2f})')
print(f'noise-free array against noise-free panel: {spearmanr(upper(D_clean), upper(D_truth))[0]:.2f}')

# The formula of Module 18, from the correlation between single raters.
single = np.corrcoef(ratings.reshape(20, -1))[np.triu_indices(20, 1)].mean()


def formula_ceiling(n, rho=single):
    return np.sqrt(n * rho / (1 + (n - 1) * rho))


print(f'two raters correlate at {single:.2f}; the formula gives r_20 = {formula_ceiling(20):.2f}')

# TASK 4: the odd-even split is one split of many. Plot a histogram of splits[:, 0] and mark the odd-even
# value on it. Hand in the range of the single-split values and the share of them at or above the odd-even
# value. Why does the array side vary less?

# %% [markdown]
# ## 6. Task 5: how many raters, how many stimuli
#
# The score above is one draw. Redraw the whole experiment many times with panels of different sizes.
# The truth does not change; only the noise does.

# %%
def experiment(rng, n_raters):
    panel = make_panel(rng, n_raters)
    D_s, D_h = rdm(unit_length(make_runs(rng)).mean(axis=0)), rdm(panel.mean(axis=0))
    score, p, _ = relabelling_test(D_s, D_h)
    half = rng.permutation(n_raters)
    r_panel = reliability(panel, half[:n_raters // 2], half[n_raters // 2:])
    return score, p, r_panel


rng = np.random.default_rng(1018)
rows = []
for n_raters in (5, 10, 20, 55):
    draws = np.array([experiment(rng, n_raters) for _ in range(400)])
    rows.append(dict(raters=n_raters, median_score=np.median(draws[:, 0]),
                     low=np.percentile(draws[:, 0], 5), high=np.percentile(draws[:, 0], 95),
                     share_significant=np.mean(draws[:, 1] <= 0.05),
                     panel_ceiling_from_splits=np.sqrt(max(np.median(draws[:, 2]), 0)),
                     ceiling_from_formula=formula_ceiling(n_raters)))
by_raters = pd.DataFrame(rows)
print(by_raters.round(2).to_string(index=False))

fig, ax = plt.subplots(figsize=(7, 4))
ax.errorbar(by_raters.raters, by_raters.median_score, yerr=[by_raters.median_score - by_raters.low,
            by_raters.high - by_raters.median_score], marker='o', capsize=4, label='score: median, 5th to 95th percentile')
ax.plot(by_raters.raters, by_raters.panel_ceiling_from_splits, 's--', color='tab:orange', label='panel ceiling, from split halves')
ax.axhline(spearmanr(upper(D_clean), upper(D_truth))[0], color='0.5', ls=':', label='score with no noise at all')
ax.set(xscale='log', xticks=by_raters.raters, xticklabels=by_raters.raters, ylim=(-0.2, 1.05),
       xlabel='raters in the panel', ylabel='Spearman score', title='Synthetic data: 400 redrawn experiments per panel size')
ax.legend(fontsize=8, loc='lower right')
plt.show()

# %% [markdown]
# Now the stimuli. Keep the first experiment's data and score every subset of four and of five stimuli.

# %%
rows = []
for m in (4, 5, 6):
    scores, ps = [], []
    for subset in itertools.combinations(range(6), m):
        idx = np.ix_(subset, subset)
        score, p, null = relabelling_test(D_array[idx], D_panel[idx])
        scores.append(score)
        ps.append(p)
    rows.append(dict(stimuli=m, pairs=m * (m - 1) // 2, relabellings=len(null), smallest_p=1 / len(null),
                     subsets=len(scores), lowest_score=min(scores), highest_score=max(scores),
                     significant=int(np.sum(np.array(ps) <= 0.05))))
by_stimuli = pd.DataFrame(rows)
print(by_stimuli.round(3).to_string(index=False))

# TASK 5: hand in both tables and the plot. Then decide: how many raters and how many stimuli would you
# require before reporting an alignment score, and what would you report with it?

# %% [markdown]
# ## ODK application · O7 · what an olfactory representation means
#
# Use the synthetic exercise to learn how to compare representations and account for noise. An ODK
# extension needs repeated recordings of permitted stimuli and a compatible public ratings dataset
# with the same stimulus identities and conditions; unmatched labels cannot establish perceptual
# agreement. **Hand in:** the stimulus match, baselines and noise ceiling, or a clear statement that
# the comparison remains synthetic. The app's OVLM can be evaluated in [O7](../../odk-track.md#o7),
# but its descriptions are predictions rather than human ratings or chemical ground truth. This lab
# does not ask students to expose a human panel.
