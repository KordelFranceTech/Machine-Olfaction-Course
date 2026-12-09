# %% [markdown]
# # Lab 05 · Array design
#
# Goes with stage B8 of the reference build. You take the response matrix of the four-element
# array, find what each element contributes, predict the error of an unmixed concentration, and
# decide where a redundant element is worth having.
#
# The matrix holds the design values of Module 13 and the data file is synthetic. Nothing here is a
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
# ## 1. The response matrix
#
# Each row is one element, each column one vapour. Entries are the percentage change in film
# conductance per unit of vapour: 1000 ppm of ethanol, 1000 ppm of acetone, 10 % of relative
# humidity. E1 and E2 are the redundant pair. E3 is another liquid. E4 is a thick film read
# 30 s after the step, before it has filled.

# %%
ELEMENTS = ['E1', 'E2', 'E3', 'E4']
VAPOURS = ['ethanol', 'acetone', 'humidity']
UNIT = np.array([1000.0, 1000.0, 10.0])          # ppm, ppm, % RH: what "one unit" of each column means
UNIT_NAME = ['ppm', 'ppm', '% RH']
SIGMA_Y = 0.06                                   # % conductance, independent noise of one element (Module 13)

# Equilibrium response of each film, and how fast each vapour diffuses in it. Placeholders behind the
# stage B8 synthetic data; a bench build measures them.
S_EQ = np.array([[1.0, 1.3, 4.4],                # E1: [EMIM][NTf2], 27 um
                 [1.0, 1.3, 4.4],                # E2: the same
                 [1.5, 1.1, 13.0],               # E3: [EMIM][BF4], 27 um
                 [1.0, 1.3, 4.4]])               # E4: [EMIM][NTf2], 135 um
THICKNESS = np.array([27e-6, 27e-6, 27e-6, 135e-6])            # m
D_VAPOUR = np.array([1.4e-10, 1.9e-10, 3.0e-10])               # m2/s in [EMIM][NTf2]: ethanol, acetone, water
D_SCALE = np.array([1.0, 1.0, 32.5 / 37.0, 1.0])               # [EMIM][BF4] is slightly more viscous
GAS_TRANSIT = 2.0                                              # s from the valve to the films


def filled_fraction(t, thickness, diffusivity, terms=200):
    """Fraction of its final value reached at the electrode plane, a time t after a step at the top
    of the film. Plane sheet on an impermeable base, the model of stage B2."""
    tau = diffusivity * max(t, 0.0) / thickness ** 2
    n = np.arange(terms)
    series = ((-1.0) ** n / (2 * n + 1)) * np.exp(-((2 * n + 1) ** 2) * np.pi ** 2 * tau / 4)
    return float(np.clip(1 - 4 / np.pi * series.sum(), 0, 1)) if t > 0 else 0.0


def response_matrix(read_time=30.0):
    """Response matrix when every element is read `read_time` seconds after the valve opens."""
    frac = np.array([[filled_fraction(read_time - GAS_TRANSIT, THICKNESS[i], D_VAPOUR[j] * D_SCALE[i])
                      for j in range(3)] for i in range(4)])
    return S_EQ * frac


S = response_matrix()
print(pd.DataFrame(S, index=ELEMENTS, columns=VAPOURS).round(3))
assert np.allclose(S[:3], S_EQ[:3], atol=1e-3)                  # the thin films have filled by 30 s
assert np.allclose(S[3], [0.255, 0.495, 2.60], atol=5e-3)       # Module 13: E4 at 30 s

# %% [markdown]
# ## 2. Rank and condition number
#
# The singular values of `S` say how many independent patterns the array has and how unequal they
# are. Leave out one element at a time to see which ones carry the rank.

# %%
def describe(rows, matrix=None):
    m = (S if matrix is None else matrix)[rows]
    sv = np.linalg.svd(m, compute_uv=False)
    rank = int((sv > 1e-6 * sv[0]).sum())
    cond = sv[0] / sv[-1] if rank == min(m.shape) and len(sv) == 3 else np.inf
    return rank, cond, sv


subsets = {'all four': [0, 1, 2, 3], 'without E2': [0, 2, 3], 'without E3': [0, 1, 3], 'without E4': [0, 1, 2]}
for name, rows in subsets.items():
    rank, cond, sv = describe(rows)
    print(f'{name:11s} rank {rank}  singular values {sv.round(3)}  condition number {cond:.0f}')

rank_all, cond_all, sv_all = describe([0, 1, 2, 3])
assert rank_all == 3 and np.allclose(sv_all, [14.9, 1.32, 0.17], atol=0.01) and abs(cond_all - 90) < 1
assert describe([0, 1, 2])[0] == 2 and describe([0, 1, 3])[0] == 2 and describe([0, 2, 3])[0] == 3

# %% [markdown]
# The condition number depends on the units of the columns. Rescale them and it changes, although the
# array has not.

# %%
for label, scale in [('1000 ppm, 1000 ppm, 10 % RH', [1, 1, 1]),
                     ('100 ppm, 100 ppm, 10 % RH', [0.1, 0.1, 1]),
                     ('1000 ppm, 1000 ppm, 1 % RH', [1, 1, 0.1])]:
    print(f'columns per {label:28s} condition number {describe([0, 1, 2, 3], S * np.array(scale))[1]:.0f}')
# TASK 1: choose the step of each vapour that matters to you (for example the smallest change you
#         need to see), scale the columns to those steps, and report the condition number.

# %% [markdown]
# ## 3. From noise to concentration error
#
# Least squares gives `c_hat = pinv(S) y`. With independent noise of standard deviation `sigma_y` on
# every element, `Cov(c_hat) = sigma_y^2 inv(S' S)`. The worst-determined blend of vapours is the last
# right singular vector, known to `sigma_y / s_3`.

# %%
def concentration_sd(matrix, noise_cov=None):
    """Standard deviation of each recovered concentration, in ppm, ppm and % RH."""
    pinv = np.linalg.pinv(matrix)
    cov_y = SIGMA_Y ** 2 * np.eye(matrix.shape[0]) if noise_cov is None else noise_cov
    cov_c = pinv @ cov_y @ pinv.T
    return np.sqrt(np.diag(cov_c)) * UNIT, cov_c


sd, cov_c = concentration_sd(S)
corr = cov_c / np.sqrt(np.outer(np.diag(cov_c), np.diag(cov_c)))
worst = np.linalg.svd(S)[2][-1]
print('standard deviation of the estimate:', ', '.join(f'{v:.3g} {u}' for v, u in zip(sd, UNIT_NAME)))
print(f'correlation of the ethanol and acetone errors: {corr[0, 1]:+.2f}')
print(f'worst-determined blend (ethanol, acetone, humidity): {worst.round(2)}, known to {SIGMA_Y / sv_all[-1]:.2f} unit')
sd_sum = np.sqrt(cov_c[0, 0] + cov_c[1, 1] + 2 * cov_c[0, 1]) * 1000
print(f'standard deviation of ethanol plus acetone: {sd_sum:.0f} ppm')
assert abs(sd[0] - 320) < 5 and abs(sd[1] - 170) < 5 and abs(sd[2] - 0.24) < 0.01      # Module 13

# %% [markdown]
# Check the formula by simulation: 20,000 noisy readings of one mixture, unmixed one by one.

# %%
rng = np.random.default_rng(5)
c_true = np.array([2.0, 1.0, 1.0])               # 2000 ppm ethanol, 1000 ppm acetone, +10 % RH
readings = S @ c_true + SIGMA_Y * rng.standard_normal((20000, 4))
estimates = readings @ np.linalg.pinv(S).T
sd_mc = estimates.std(axis=0, ddof=1) * UNIT
print('simulated:', ', '.join(f'{v:.3g} {u}' for v, u in zip(sd_mc, UNIT_NAME)))
assert np.allclose(sd_mc, sd, rtol=0.03)

fig, ax = plt.subplots(figsize=(5.2, 4.2))
ax.plot(estimates[:3000, 0] * 1000, estimates[:3000, 1] * 1000, '.', ms=2, color='tab:blue', alpha=0.4)
ax.plot(c_true[0] * 1000, c_true[1] * 1000, 'k+', ms=12, mew=2)
ax.set_xlabel('estimated ethanol, ppm')
ax.set_ylabel('estimated acetone, ppm')
ax.set_title('Synthetic: the errors trade one vapour for the other')
fig.tight_layout()
plt.show()
# TASK 2: the cloud is long and thin. Along which blend of the two vapours is the array nearly blind?
#         Why is the sum of ethanol and acetone known better than either one?

# %% [markdown]
# ## 4. Make the diverse pair less diverse
#
# E4 is the same liquid as E1. It differs only because it is read before it has filled, and each
# vapour fills it at its own speed. Read it too early and nothing has arrived. Read it too late
# and it has become a copy of E1. Sweep the read time.

# %%
read_times = np.r_[np.arange(6, 60, 2), np.arange(60, 301, 10)].astype(float)
s3 = np.zeros(read_times.size)
sd_ethanol = np.zeros(read_times.size)
e4_fill = np.zeros((read_times.size, 3))
for k, t_read in enumerate(read_times):
    s_t = response_matrix(t_read)
    s3[k] = np.linalg.svd(s_t, compute_uv=False)[-1]
    sd_ethanol[k] = concentration_sd(s_t)[0][0]
    e4_fill[k] = s_t[3] / S_EQ[3]

best = read_times[np.argmin(sd_ethanol)]
ok = read_times[sd_ethanol < 500]
print(f'best read time {best:.0f} s: ethanol to {sd_ethanol.min():.0f} ppm')
print(f'ethanol error below 500 ppm for read times from {ok.min():.0f} to {ok.max():.0f} s')
for t_read in (10, 30, 120, 300):
    k = int(np.argmin(np.abs(read_times - t_read)))
    print(f'  read at {t_read:3d} s: E4 filled to {e4_fill[k].round(2)} of plateau, s3 = {s3[k]:.3f}, '
          f'ethanol to {sd_ethanol[k]:.0f} ppm')
assert 30 <= best <= 50 and abs(sd_ethanol[read_times == 30][0] - 320) < 5

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for j, name in enumerate(VAPOURS):
    axes[0].plot(read_times, e4_fill[:, j], label=name)
axes[0].axvline(30, color='k', lw=1, ls=':')
axes[0].set_xscale('log')
axes[0].set_xlabel('read time after the valve opens, s')
axes[0].set_ylabel('E4 response, fraction of plateau')
axes[0].set_title('Design values: how far E4 has filled')
axes[0].legend()
axes[1].plot(read_times, sd_ethanol, color='tab:red')
axes[1].axvline(30, color='k', lw=1, ls=':')
axes[1].set_xscale('log')
axes[1].set_yscale('log')
axes[1].set_xlabel('read time after the valve opens, s')
axes[1].set_ylabel('standard deviation of ethanol, ppm')
axes[1].set_title('Design values: error against read time')
fig.tight_layout()
plt.show()

# %% [markdown]
# The same loss, without the physics: slide E4's row a fraction `theta` of the way to E1's row.

# %%
for theta in (0.0, 0.5, 0.9):
    s_alike = S.copy()
    s_alike[3] = (1 - theta) * S[3] + theta * S[0]
    rank, cond, _ = describe([0, 1, 2, 3], s_alike)
    print(f'theta {theta:.1f}: condition number {cond:5.0f}, ethanol to {concentration_sd(s_alike)[0][0]:5.0f} ppm')
# TASK 3: do the same for E3 (slide its row toward E1's). How alike can the two liquids be before the
#         acetone error doubles? Which of the two diverse elements can the array least afford to lose?

# %% [markdown]
# ## 5. Where to spend a twin
#
# A twin adds no rank. With independent noise it averages, and how much that helps depends on which
# element it copies.

# %%
layouts = {'E1 E3 E4 (no twin)': [0, 2, 3], 'twin of E1 (the build)': [0, 1, 2, 3],
           'twin of E3': [0, 2, 2, 3], 'twin of E4': [0, 2, 3, 3]}
for name, rows in layouts.items():
    sd_layout = concentration_sd(S[rows])[0]
    print(f'{name:24s} ethanol {sd_layout[0]:4.0f} ppm, acetone {sd_layout[1]:4.0f} ppm, humidity {sd_layout[2]:.2f} % RH')
gain_e1 = concentration_sd(S[[0, 2, 3]])[0][0] / concentration_sd(S)[0][0]
gain_e4 = concentration_sd(S[[0, 2, 3]])[0][0] / concentration_sd(S[[0, 2, 3, 3]])[0][0]
assert 1.01 < gain_e1 < 1.03 and 1.30 < gain_e4 < 1.40
# TASK 4: the build twins E1, where the twin helps the unmixing least. What does the pair E1, E2 give
#         you that a twin of E4 would not? (Stage B8, step 6.)

# %% [markdown]
# ## 6. What the twins share
#
# Day 1 of the stage B8 file (synthetic) has 27 single-vapour steps. Fit each element's response
# against level through the origin, then look at what is left over.

# %%
features = pd.read_csv(data_dir() / 'build' / 'b8-array-features.csv', comment='#')
day1 = features[(features['day'] == 1) & (features['role'] == 'step')]
y_cols = ['y_e1_pct', 'y_e2_pct', 'y_e3_pct', 'y_e4_pct']
S_day1 = np.zeros((4, 3))
residual = []
for j, vapour in enumerate(VAPOURS):
    rows = day1[day1['vapour'] == vapour]
    x = rows['level'].to_numpy() / UNIT[j]
    y = rows[y_cols].to_numpy()
    S_day1[:, j] = (x[:, None] * y).sum(axis=0) / (x ** 2).sum()
    residual.append(y - np.outer(x, S_day1[:, j]))
residual = np.vstack(residual)

all_day1 = features[features['day'] == 1]
sigma_pair = (all_day1['y_e1_pct'] - all_day1['y_e2_pct']).std(ddof=1) / np.sqrt(2)    # the stage B8 definition
sigma_run = residual[:, :2].std(axis=0, ddof=1)
rho = np.corrcoef(residual[:, 0], residual[:, 1])[0, 1]
sigma_mean = residual[:, :2].mean(axis=1).std(ddof=1)
print('measured S on day 1:\n', S_day1.round(3))
print(f'noise judged from E1 - E2: {sigma_pair:.3f} %')
print(f'scatter of E1 and of E2 about their own lines: {sigma_run[0]:.3f} % and {sigma_run[1]:.3f} %')
print(f'correlation of the two residuals: {rho:.2f}')
print(f'scatter of the pair mean: {sigma_mean:.3f} %; formula sigma sqrt((1 + rho) / 2): '
      f'{sigma_run.mean() * np.sqrt((1 + rho) / 2):.3f} %')
assert np.allclose(np.linalg.svd(S_day1, compute_uv=False), [14.8, 1.34, 0.17], atol=0.05)     # stage B8
assert abs(sigma_pair - 0.055) < 0.003 and 0.85 < rho < 0.95 and sigma_mean > 0.9 * sigma_run.mean()

fig, ax = plt.subplots(figsize=(4.6, 4.2))
ax.plot(residual[:, 0], residual[:, 1], 'o', color='tab:blue')
lim = 1.15 * np.abs(residual[:, :2]).max()
ax.plot([-lim, lim], [-lim, lim], 'k:', lw=1)
ax.set_xlabel('E1 residual, % conductance')
ax.set_ylabel('E2 residual, % conductance')
ax.set_title('Synthetic: the twins err together')
ax.set_aspect('equal')
fig.tight_layout()
plt.show()

# %% [markdown]
# The mean of `n` twins with error correlation `rho` has standard deviation
# `sigma sqrt((1 + (n - 1) rho) / n)`. It stops falling at `sigma sqrt(rho)`.

# %%
n_twins = np.arange(1, 9)
fig, ax = plt.subplots(figsize=(6, 3.6))
for r in (0.0, 0.3, 0.6, round(float(rho), 2)):
    ax.plot(n_twins, np.sqrt((1 + (n_twins - 1) * r) / n_twins), 'o-', label=f'rho = {r:.2f}')
ax.set_xlabel('number of identical elements averaged')
ax.set_ylabel('noise of the mean (one element = 1)')
ax.set_ylim(0, 1.05)
ax.legend()
ax.set_title('Formula: averaging removes only what is not shared')
fig.tight_layout()
plt.show()
assert abs(np.sqrt((1 + 3 * 0.6) / 4) - 0.84) < 0.005 and abs(np.sqrt(0.5) - 0.71) < 0.005     # Module 13

# %% [markdown]
# ## 7. A shared error in the unmixing
#
# Shift all four readings by the same 0.1 % of conductance, as a small change in cell temperature
# or flow would. The pair cannot see it. The unmixing reports it as vapour.

# %%
shift = 0.1 * np.ones(4)
bias = np.linalg.pinv(S) @ shift * UNIT
print('a shared +0.1 % reads as:', ', '.join(f'{v:+.3g} {u}' for v, u in zip(bias, UNIT_NAME)))
print(f'and E1 - E2 changes by {shift[0] - shift[1]:.1f} %')
assert abs(bias[0] + 315) < 5 and abs(bias[1] - 238) < 5 and abs(bias[2] - 0.24) < 0.01

sigma_shared = 0.06                              # % conductance, common to every element
for n in (1, 2, 4, 8):
    rows = [0] * n + [2, 3]
    cov_y = SIGMA_Y ** 2 * np.eye(len(rows)) + sigma_shared ** 2 * np.ones((len(rows), len(rows)))
    print(f'{n} copies of E1, shared error {sigma_shared} %: ethanol to {concentration_sd(S[rows], cov_y)[0][0]:.0f} ppm')
# TASK 5: you may add one more channel to the array. Compare a third copy of E1, a twin of E4, and a
#         cell-temperature reading that removes the shared error (set sigma_shared to zero). Decide.

# %% [markdown]
# ## ODK application · O4 · information across ODK outputs
#
# Build one feature vector per repeat from the channels actually exported by your ODK, retaining their
# units and the temperature and humidity context. Fit any scaling on training sessions only, then
# inspect correlations and singular values. Label trials by the condition you arranged; an ambient
# recording is not a labelled gas mixture. **Hand in:** your feature map, singular values and a
# held-out comparison with a temperature-and-humidity-only baseline. Multiple named compound outputs
# do not establish independent physical sensing elements. The concentration-unmixing tasks above
# remain synthetic unless independent reference concentrations are available. See
# [O4](../../odk-track.md#o4).
