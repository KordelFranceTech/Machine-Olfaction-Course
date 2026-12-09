# %% [markdown]
# # Lab 04 · Calibration and uncertainty
#
# Goes with stage B7 of the reference build. You test the blanks, fit the oxygen calibration,
# compute a critical value and a detection limit with an interval, show why two concentrations and
# a t-test give neither, write an uncertainty budget at two levels, and judge the day-2 check.
#
# The readings are SYNTHETIC teaching data shipped with the course (`b7-oxygen.csv`), and the
# repeated experiments in section 4 are simulated from them. Nothing here is a measurement.
# Lines marked `# TASK` are yours to change; the code runs as it stands.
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


LEVEL, ZERO, SAMPLE = 'oxygen_percent', 'zero_ua', 'sample_ua'      # synthetic reference-build columns; see the ODK application at the end
data = pd.read_csv(data_dir() / 'build' / 'b7-oxygen.csv', comment='#')
data['net'] = data[SAMPLE] - data[ZERO]          # one reading: sample minus its own zero
day1, day2 = data[data['day'] == 1], data[data['day'] == 2]
print(data.groupby(['day', 'kind']).size().unstack(fill_value=0))

# %% [markdown]
# ## 1. Blanks
#
# A blank is a whole exposure with no oxygen in it. Its scatter decides everything about detection,
# so test it first: no trend against run order, and a shape close to normal.

# %%
blanks = day1[day1['kind'] == 'blank']
n_b = len(blanks)
mean_b, s_b = blanks['net'].mean(), blanks['net'].std(ddof=1)
trend = stats.linregress(blanks['run'], blanks['net'])
shapiro = stats.shapiro(blanks['net'])
print(f'{n_b} blanks: mean {mean_b:+.4f} uA, standard deviation {s_b:.4f} uA')
print(f'trend against run order: {trend.slope * 1e3:+.2f} nA per run, p = {trend.pvalue:.2f}')
print(f'Shapiro-Wilk test of normality: p = {shapiro.pvalue:.2f}')
assert n_b == 20 and abs(s_b - 0.044) < 0.001            # stage B7: 0.044 uA

fig, axes = plt.subplots(1, 2, figsize=(10, 3.4))
axes[0].plot(blanks['run'], blanks['net'], 'o')
axes[0].axhline(mean_b, color='k', lw=0.8)
axes[0].set(xlabel='run order', ylabel='net reading, uA', title='Synthetic data: day-1 blanks')
(osm, osr), (slope_q, icpt_q, r_q) = stats.probplot(blanks['net'])
axes[1].plot(osm, osr, 'o')
axes[1].plot(osm, icpt_q + slope_q * osm, 'k-', lw=0.8)
axes[1].set(xlabel='normal quantile', ylabel='net reading, uA', title='Normal probability plot')
fig.tight_layout()
plt.show()
# TASK 1: repeat the two tests on the raw column `sample_ua` instead of `net`. What does pairing with the zero remove?

# %% [markdown]
# ## 2. The calibration line
#
# Fit `y = b + s c` to the fifteen calibration readings. Look at the residuals before anything else.

# %%
cal = day1[day1['kind'] == 'cal']
fit = stats.linregress(cal[LEVEL], cal['net'])
slope, intercept = fit.slope, fit.intercept
n_cal = len(cal)
residual = cal['net'] - (intercept + slope * cal[LEVEL])
s_y = np.sqrt((residual ** 2).sum() / (n_cal - 2))
c_bar, s_xx = cal[LEVEL].mean(), ((cal[LEVEL] - cal[LEVEL].mean()) ** 2).sum()
print(f'slope {slope:.4f} +/- {fit.stderr:.4f} uA per %; intercept {intercept:+.3f} +/- {fit.intercept_stderr:.3f} uA; '
      f'R^2 = {fit.rvalue ** 2:.5f}')
print(f'residual standard deviation s_y = {s_y:.4f} uA; blank standard deviation s_B = {s_b:.4f} uA')
by_level = cal.assign(residual=residual).groupby(LEVEL)['residual'].agg(['mean', 'std'])
print(by_level.round(3))
assert abs(slope - 1.279) < 0.001 and abs(s_y - 0.061) < 0.001                  # stage B7 and Module 11
assert abs(intercept - mean_b) < 2 * fit.intercept_stderr                        # the B7 intercept check

fig, ax = plt.subplots(figsize=(6.5, 3.4))
ax.plot(cal[LEVEL], residual, 'o')
ax.axhline(0, color='k', lw=0.8)
ax.set(xlabel='oxygen, %', ylabel='residual, uA', title='Synthetic data: residuals of the line')
fig.tight_layout()
plt.show()
# TASK 2: weight each point by 1 / (s_B^2 + (k c)^2), with k chosen so that the weights match the scatter at
#         15 and 21 %, and refit with np.polyfit(..., w=1/sigma). How far do slope and intercept move?

# %% [markdown]
# ## 3. Critical value and detection limit
#
# With `n` blanks, the critical value is `y_C = mean + t s_B sqrt(1 + 1/n)` and the detection limit is
# `c_D = 2 (y_C - mean) / s`, for false-positive and false-negative rates of 5 % each. The standard
# deviation of twenty blanks is itself uncertain, and a chi-squared interval says by how much.

# %%
t95 = stats.t.ppf(0.95, n_b - 1)
y_c = mean_b + t95 * s_b * np.sqrt(1 + 1 / n_b)
c_c = (y_c - mean_b) / slope
c_d = 2 * c_c
low = day1[day1['kind'] == 'low']
detected = int((low['net'] > y_c).sum())
print(f't = {t95:.3f}; y_C = {y_c:.4f} uA, which is {c_c:.3f} % oxygen; c_D = {c_d:.3f} % oxygen')
print(f'low-level standard at {low[LEVEL].iloc[0]} %: {detected} of {len(low)} above y_C; scatter {low["net"].std(ddof=1):.4f} uA')

nu = n_b - 1
s_low, s_high = s_b * np.sqrt(nu / stats.chi2.ppf(0.95, nu)), s_b * np.sqrt(nu / stats.chi2.ppf(0.05, nu))
print(f'90 % interval for the blank standard deviation: {s_low:.3f} to {s_high:.3f} uA, '
      f'so c_D lies between {c_d * s_low / s_b:.2f} and {c_d * s_high / s_b:.2f} %')
print(f'for comparison, 3.3 s_y / slope from the residuals of the whole line: {3.3 * s_y / slope:.2f} %')
assert abs(t95 - 1.729) < 0.001 and abs(c_c - 0.061) < 0.001 and abs(c_d - 0.12) < 0.005     # stage B7
assert detected == 19
# TASK 3: how many blanks would bring the upper end of that interval within 20 % of c_D?

# %% [markdown]
# ## 4. Two concentrations and a t-test
#
# The shortcut: expose the sensor to a blank and to one low level, run a t-test, and call the low
# level "detectable" if `p < 0.05`. Simulate it on a sensor with this blank scatter and slope, at a
# level of a quarter of the detection limit.

# %%
rng = np.random.default_rng(4)
level = 0.03                                             # % oxygen: a quarter of c_D
n_each = 30
blank_set = rng.normal(0.0, s_b, n_each)
sample_set = rng.normal(slope * level, s_b, n_each)
p_value = stats.ttest_ind(sample_set, blank_set).pvalue
single = 1 - stats.norm.cdf((y_c - mean_b - slope * level) / s_b)
print(f'{n_each} blanks against {n_each} readings at {level} %: p = {p_value:.4f}')
print(f'readings in that set above y_C: {int((sample_set > y_c - mean_b).sum())} of {n_each}; '
      f'expected for one reading: {single:.0%}')

trials = 2000
significant = np.mean([stats.ttest_ind(rng.normal(slope * level, s_b, n_each), rng.normal(0.0, s_b, n_each)).pvalue < 0.05
                       for _ in range(trials)])
print(f'over {trials} repeats of the experiment the t-test says "different" {significant:.0%} of the time')

n_grid = np.arange(3, 101)
smallest = stats.t.ppf(0.975, 2 * n_grid - 2) * s_b * np.sqrt(2 / n_grid) / slope
for n in (3, 30, 100):
    print(f'n = {n:3d} per level: smallest level the test calls significant is about {smallest[n - 3]:.3f} %')
assert significant > 0.85 and single < 0.25

fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.plot(n_grid, smallest, label='smallest "significant" level')
ax.axhline(c_d, color='tab:orange', label='detection limit')
ax.axhline(c_c, color='tab:orange', ls=':', label='critical value')
ax.set(xlabel='readings per level', ylabel='oxygen, %', yscale='log',
       title='Simulated: the t-test "limit" follows the number of readings')
ax.legend()
fig.tight_layout()
plt.show()
# TASK 4: change `level` to c_D and to c_D / 10. For each, compare the t-test's verdict with the
#         chance that one reading is detected. Which number would you put on a datasheet?

# %% [markdown]
# ## 5. An uncertainty budget
#
# One reading `y0` inverts to `c = (y0 - b) / s`. Four inputs contribute: the scatter of the reading,
# the calibration line, the standards (two flow meters, each good to 2 %), and the change of
# sensitivity from day to day, taken from the day-2 check standard as a rectangular distribution.

# %%
check = day2[day2['kind'] == 'check']
check_read = (check['net'] - intercept) / slope
shift = 1 - check_read.mean() / check[LEVEL].iloc[0]
print(f'day-2 check standard at {check[LEVEL].iloc[0]} %: read {check_read.round(2).tolist()}, a shift of {shift:.1%}')


def budget(c, s_reading, readings=1, u_flow=0.02, day_shift=shift):
    """Standard uncertainty of one result near level c, in % oxygen, term by term."""
    terms = {
        'repeatability': s_reading / slope / np.sqrt(readings),
        'calibration line': s_y / slope * np.sqrt(1 / n_cal + (c - c_bar) ** 2 / s_xx),
        'standards': (1 - c / 21) * np.sqrt(2) * u_flow * c,
        'day to day': day_shift / np.sqrt(3) * c,
    }
    terms['combined'] = np.sqrt(sum(v ** 2 for v in terms.values()))
    return pd.Series(terms)


table = pd.DataFrame({'at 10 %': budget(10.0, s_y), 'at 1 %': budget(1.0, s_b)})
print(table.round(3))
u10 = table['at 10 %']
u_day1_only = np.sqrt(u10['repeatability'] ** 2 + u10['calibration line'] ** 2 + u10['standards'] ** 2)
print(f'expanded uncertainty (k = 2) at 10 %: {2 * u10["combined"]:.2f} %; without the day-to-day term {2 * u_day1_only:.2f} %')
print(f'expanded uncertainty (k = 2) at 1 %: {2 * table["at 1 %"]["combined"]:.2f} %')
assert abs(u10['combined'] - 0.39) < 0.005 and abs(2 * u_day1_only - 0.31) < 0.005        # Module 11 and stage B7
# TASK 5: average nine readings instead of one (readings=9) at each level. Where does it help, and why?

# %% [markdown]
# ## 6. Day 2, and what a count can prove
#
# Apply the day-1 line and the day-1 critical value, unchanged, to the day-2 readings. Then ask how
# sharp the three counting tests of stage B7 are.

# %%
blank2, low2 = day2[day2['kind'] == 'blank'], day2[day2['kind'] == 'low']
rows = [
    ('low level, day 1', f'{detected} of {len(low)} above y_C', detected >= 17),
    ('blanks, day 2', f'{int((blank2["net"] > y_c).sum())} of {len(blank2)} above y_C', (blank2['net'] > y_c).sum() <= 2),
    ('low level, day 2', f'{int((low2["net"] > y_c).sum())} of {len(low2)} above y_C', (low2['net'] > y_c).sum() >= 8),
    ('check standard, day 2', f'largest error {abs(check_read - 10).max():.2f} % against U = {2 * u_day1_only:.2f} %',
     abs(check_read - 10).max() <= 2 * u_day1_only),
]
print(pd.DataFrame(rows, columns=['check', 'result', 'pass']).to_string(index=False))
assert [r[2] for r in rows] == [True, True, True, False]

fail_by_chance = {
    'fewer than 17 of 20 detected': stats.binom.cdf(16, 20, 0.95),
    'more than 2 of 10 blanks above': stats.binom.sf(2, 10, 0.05),
    'fewer than 8 of 10 detected': stats.binom.cdf(7, 10, 0.95),
}
for name, prob in fail_by_chance.items():
    print(f'a sound instrument fails "{name}" with probability {prob:.3f}')
weak = stats.binom.sf(16, 20, 0.80)
print(f'an instrument that detects only 80 % at this level still passes 17 of 20 with probability {weak:.2f}')
assert max(fail_by_chance.values()) < 0.02 and abs(weak - 0.41) < 0.01
# TASK 6: find the number of low-level readings n and the pass mark k for which a sound instrument (95 %)
#         passes at least 95 % of the time and an 80 % instrument passes at most 10 % of the time.

# %% [markdown]
# ## ODK application · O2–O3 · repeatability before calibration
#
# First estimate baseline scatter and repeatability in the original ODK output units, using
# [O2](../../odk-track.md#o2) and [O3](../../odk-track.md#o3). Complete the calibration tasks above on
# the labelled synthetic data. A measured ODK concentration calibration additionally needs
# independently known reference levels, blanks, interferent checks and a held-out day. Nominal liquid
# additions to a box are not verified gas standards. **Hand in:** separate tables for the measured
# repeatability and synthetic calibration; leave the measured detection limit unestablished when no
# reference exists. Do not put ODK readings into columns labelled oxygen percent or microamps.
