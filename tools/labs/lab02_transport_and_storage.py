# %% [markdown]
# # Lab 02 · Transport and storage
#
# Goes with stages B0 and B5 of the reference build. First you solve the diffusion equation in the
# sensing film by finite differences and recover how the response time grows with thickness. Then
# you fit a loss model to a stored test atmosphere and decide how long it can wait.
#
# The film calculations use the design values of the course. The stored-sample readings are
# SYNTHETIC: generated below from invented rate constants plus noise. Nothing is a measurement.
# Lines marked `# TASK` are yours to change; the code runs as it stands.
#
# For an ODK integration, read the application at the end and the
# [ODK data guide](../../odk-data.md). The synthetic values here are not ODK specifications.


# %%
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script

A_WELL = 37e-6            # m2
D_OXYGEN = 7.3e-10        # m2/s, oxygen in [EMIM][NTf2] (Buzzeo et al. 2003)
D_VAPOUR = 3.0e-10        # m2/s, design value for water and organic vapours, to confirm by measurement
VOLUMES_UL = np.array([1.0, 2.0, 3.0, 5.0])
THICKNESS = VOLUMES_UL * 1e-9 / A_WELL        # m: 27, 54, 81 and 135 micrometres

# %% [markdown]
# ## 1. A finite-difference film
#
# The film runs from the gold at `x = 0` to the gas at `x = L`. Inside it `dc/dt = D d2c/dx2`.
# The gas side is held at the level `top(t)`, in units of its final value. At the gold there are
# two cases.
#
# - `sink`: every molecule that arrives is consumed, `c = 0`. The signal is the flux into the gold,
#   which is the current of amperometry.
# - `blocked`: nothing crosses, `dc/dx = 0`. The signal is the concentration at the gold, which is
#   what an impedance reading follows.
#
# The explicit scheme replaces each node by a weighted mean of itself and its neighbours:
# `c_new[j] = c[j] + r (c[j+1] - 2 c[j] + c[j-1])`, with `r = D dt / dx^2`.

# %%
def simulate(thickness, diffusivity, base='blocked', cells=40, r=0.4, t_end=None, top=lambda t: 1.0):
    """Return time (s) and the signal, scaled so that it ends at 1."""
    dx = thickness / cells
    dt = r * dx ** 2 / diffusivity
    if t_end is None:
        t_end = 2.2 * thickness ** 2 / diffusivity
    steps = int(np.ceil(t_end / dt))
    time = np.arange(steps + 1) * dt
    c = np.zeros(cells + 1)
    signal = np.zeros(steps + 1)
    for k in range(steps):
        new = c.copy()
        new[1:-1] = c[1:-1] + r * (c[2:] - 2 * c[1:-1] + c[:-2])
        if base == 'blocked':
            new[0] = c[0] + 2 * r * (c[1] - c[0])          # mirror image: no flux through the gold
        else:
            new[0] = 0.0                                   # consumed on arrival
        new[-1] = top(time[k + 1])
        c = new
        if base == 'blocked':
            signal[k + 1] = c[0]
        else:                                              # slope at the gold, times L: 1 at steady state
            signal[k + 1] = (-3 * c[0] + 4 * c[1] - c[2]) / (2 * dx) * thickness
    return time, signal


def time_to(level, time, signal):
    """First time the signal crosses `level`, by linear interpolation."""
    k = int(np.argmax(signal >= level))
    return time[k - 1] + (level - signal[k - 1]) * (time[k] - time[k - 1]) / (signal[k] - signal[k - 1])


L1 = THICKNESS[0]
factors = {}
for base, diffusivity in (('sink', D_OXYGEN), ('blocked', D_VAPOUR)):
    t, s = simulate(L1, diffusivity, base)
    t90 = time_to(0.9, t, s)
    factors[base] = t90 * diffusivity / L1 ** 2
    print(f'{base:8s} 27 um film, D = {diffusivity:.1e} m2/s: t90 = {t90:.2f} s = {factors[base]:.3f} L^2/D')

# The series solutions give 0.3035 and 1.0311 (Module 03 quotes 0.30 and 1.03).
exact = {'sink': np.log(20) / np.pi ** 2, 'blocked': 4 / np.pi ** 2 * np.log(40 / np.pi)}
assert abs(factors['sink'] - exact['sink']) < 0.003 and abs(factors['blocked'] - exact['blocked']) < 0.003
assert abs(0.30 * L1 ** 2 / D_OXYGEN - 0.30) < 0.01      # 0.3 s for oxygen by amperometry
assert abs(1.03 * L1 ** 2 / D_VAPOUR - 2.5) < 0.05       # 2.5 s for a vapour by impedance

# %% [markdown]
# A numerical answer is only worth as much as its convergence check. Halve the grid spacing and see
# how far the answer moves. Then break the scheme on purpose: above `r = 0.5` the weight on the node
# itself, `1 - 2r`, is negative and errors grow at every step.

# %%
rows = []
for cells in (5, 10, 20, 40, 80):
    row = {'cells': cells}
    for base in ('sink', 'blocked'):
        t, s = simulate(1.0, 1.0, base, cells=cells)       # dimensionless: L = 1, D = 1
        row[base + '_error_percent'] = 100 * (time_to(0.9, t, s) / exact[base] - 1)
    rows.append(row)
convergence = pd.DataFrame(rows)
print(convergence.to_string(index=False, float_format=lambda v: f'{v:+.3f}'))
assert abs(convergence['blocked_error_percent'].iloc[-2]) < 0.2

t, s = simulate(1.0, 1.0, 'blocked', cells=20, r=0.6, t_end=0.5)
print(f'r = 0.6: largest value of the signal in the first half time unit = {np.abs(s).max():.3g}')
assert np.abs(s).max() > 10
# TASK 1: find by trial the largest r for which the signal stays between 0 and 1. Report the time
#         step that this allows for a 27 um film on 40 cells, for oxygen.

# %% [markdown]
# ## 2. Thickness series
#
# Run the four films of stage B2 and plot the time to 90 % against thickness on logarithmic axes.

# %%
series = []
curves = {}
for volume, thickness in zip(VOLUMES_UL, THICKNESS):
    t_s, s_s = simulate(thickness, D_OXYGEN, 'sink')
    t_b, s_b = simulate(thickness, D_VAPOUR, 'blocked')
    curves[volume] = (t_b, s_b)
    series.append({'volume_ul': volume, 'thickness_um': thickness * 1e6,
                   't90_amperometry_s': time_to(0.9, t_s, s_s), 't90_impedance_s': time_to(0.9, t_b, s_b)})
series = pd.DataFrame(series)
slope_amp = np.polyfit(np.log(series['thickness_um']), np.log(series['t90_amperometry_s']), 1)[0]
slope_imp = np.polyfit(np.log(series['thickness_um']), np.log(series['t90_impedance_s']), 1)[0]
print(series.to_string(index=False, float_format=lambda v: f'{v:.3g}'))
print(f'slope of log t90 against log L: amperometry {slope_amp:.3f}, impedance {slope_imp:.3f}')
assert abs(slope_amp - 2) < 0.01 and abs(slope_imp - 2) < 0.01

fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for volume, (t_b, s_b) in curves.items():
    axes[0].plot(t_b, s_b, label=f'{volume:g} uL')
axes[0].axhline(0.9, color='k', lw=0.8, ls=':')
axes[0].set(xlim=(0, 80), xlabel='time after the step, s', ylabel='concentration at the gold',
            title='Blocked base, D = 3e-10 m2/s (computed)')
axes[0].legend(title='film volume')
axes[1].loglog(series['thickness_um'], series['t90_amperometry_s'], 'o-', label='amperometry, oxygen')
axes[1].loglog(series['thickness_um'], series['t90_impedance_s'], 's-', label='impedance, vapour')
axes[1].set(xlabel='film thickness, um', ylabel='time to 90 %, s', title='Slope 2 on logarithmic axes')
axes[1].legend()
fig.tight_layout()
plt.show()
# TASK 2: the instrument must answer within 5 s by impedance. What is the largest film volume?

# %% [markdown]
# ## 3. A step that is not a step
#
# The gas above the film never changes instantly. A stirred volume `V` flushed at flow `Q` rises as
# `1 - exp(-t / tau)` with `tau = V / Q`: 3 s for the 5 mL dryer of stage B5 at 100 mL/min. Feed
# that to the top of the film and repeat the thickness series.

# %%
def slope_with_inlet(tau):
    """Slope of log t90 against log L for the blocked base when the gas side rises with time constant tau."""
    t90 = []
    for thickness in THICKNESS:
        top = (lambda t: 1.0) if tau == 0 else (lambda t: 1.0 - np.exp(-t / tau))
        t, s = simulate(thickness, D_VAPOUR, 'blocked', cells=30,
                        t_end=2.2 * thickness ** 2 / D_VAPOUR + 6 * tau, top=top)
        t90.append(time_to(0.9, t, s))
    return np.polyfit(np.log(THICKNESS), np.log(t90), 1)[0], t90


inlet = []
for tau in (0.0, 0.3, 1.0, 3.0):
    slope, t90 = slope_with_inlet(tau)
    inlet.append({'tau_s': tau, 'slope': slope, 't90_27um_s': t90[0], 't90_135um_s': t90[-1]})
inlet = pd.DataFrame(inlet)
print(inlet.to_string(index=False, float_format=lambda v: f'{v:.3g}'))
assert inlet['slope'].iloc[0] > 1.99 and inlet['slope'].iloc[-1] < 1.8
# TASK 3: stage B2 passes a slope between 1.8 and 2.2. Find the largest tau that still passes.
#         Can a film read through the dryer pass? Through the bypass, which adds about 0.8 s?

# %% [markdown]
# ## 4. A stored test atmosphere
#
# Stage B5 makes each test atmosphere in a 3 L bag and uses it the same day. The model is two
# first-order processes: loss to the wall at rate `k_wall`, and permeation through the wall at rate
# `k_perm` towards the concentration outside,
#
# `dc/dt = -k_wall c - k_perm (c - c_outside)`.
#
# Ethanol is absent outside, so it decays as `exp(-(k_wall + k_perm) t)`. The readings below are
# synthetic: three bags per holding time, each read once, for two wall thicknesses. Permeation is
# taken as inversely proportional to wall thickness and wall loss as independent of it.

# %%
K_WALL, K_PERM = 0.005, 0.010          # per hour. INVENTED values for a synthetic exercise.
rng = np.random.default_rng(2)
hold_h = np.repeat([0.0, 0.5, 1.0, 2.0, 4.0, 8.0, 24.0], 3)
bags = []
for wall, k_true in (('single', K_WALL + K_PERM), ('double', K_WALL + K_PERM / 2)):
    recovery = np.exp(-k_true * hold_h) * (1 + 0.015 * rng.standard_normal(hold_h.size))
    bags.append(pd.DataFrame({'wall': wall, 'hold_h': hold_h, 'recovery': recovery}))
bags = pd.concat(bags, ignore_index=True)      # SYNTHETIC teaching data. Not a measurement.
print(bags.groupby(['wall', 'hold_h'])['recovery'].mean().unstack(0).round(3))


def fit_rate(frame):
    """Least squares on ln(recovery) = a - k t. Returns k and its standard error, per hour."""
    t, y = frame['hold_h'].to_numpy(), np.log(frame['recovery'].to_numpy())
    design = np.column_stack([np.ones_like(t), -t])
    coef, res, *_ = np.linalg.lstsq(design, y, rcond=None)
    s2 = res[0] / (t.size - 2)
    cov = s2 * np.linalg.inv(design.T @ design)
    return coef[1], np.sqrt(cov[1, 1])


k1, se1 = fit_rate(bags[bags['wall'] == 'single'])
hold95 = -np.log(0.95) / k1
hold95_safe = -np.log(0.95) / (k1 + 2 * se1)
print(f'single wall: k = {k1:.4f} +/- {se1:.4f} per hour; 95 % kept for {hold95:.1f} h '
      f'({hold95_safe:.1f} h with k two standard errors high); {100 * np.exp(-8 * k1):.0f} % left after 8 h')
assert abs(k1 - 0.015) < 0.0015 and abs(-np.log(0.95) / 0.015 - 3.4) < 0.05      # Module 09: 3.4 h

fig, ax = plt.subplots(figsize=(6.5, 3.8))
for wall, marker in (('single', 'o'), ('double', 's')):
    part = bags[bags['wall'] == wall]
    ax.plot(part['hold_h'], part['recovery'], marker, alpha=0.6, label=f'{wall} wall')
grid = np.linspace(0, 24, 100)
ax.plot(grid, np.exp(-k1 * grid), 'k-', lw=1)
ax.axhline(0.95, color='k', lw=0.8, ls=':')
ax.set(xlabel='time in the bag, h', ylabel='ethanol recovered', title='Synthetic data: stored ethanol')
ax.legend()
fig.tight_layout()
plt.show()
# TASK 4: the bag is filled to 1 L instead of 3 L. Both rates scale as wall area over gas volume.
#         What is the holding time now?

# %% [markdown]
# ## 5. What one decay cannot tell you
#
# One curve gives only the sum `k_wall + k_perm`. The second wall thickness changes one term and
# not the other, so the two fits together separate them.

# %%
k2, se2 = fit_rate(bags[bags['wall'] == 'double'])
k_perm, se_perm = 2 * (k1 - k2), 2 * np.hypot(se1, se2)
k_wall, se_wall = 2 * k2 - k1, np.hypot(2 * se2, se1)
print(f'double wall: k = {k2:.4f} +/- {se2:.4f} per hour')
print(f'permeation {k_perm:.4f} +/- {se_perm:.4f} per hour; wall loss {k_wall:.4f} +/- {se_wall:.4f} per hour')
assert abs(k_perm - K_PERM) < 3 * se_perm and abs(k_wall - K_WALL) < 3 * se_wall

# %% [markdown]
# Permeation runs both ways. A bag of dry air in a room at 50 % relative humidity takes up water
# even while it loses ethanol. Stage B5 compares paths in dry air on purpose, so a bag that is no
# longer dry spoils the comparison before the ethanol is lost.

# %%
K_PERM_WATER = 0.05                    # per hour. INVENTED value for a synthetic exercise.
room_rh = 50.0
hours = np.linspace(0, 8, 161)
bag_rh = room_rh * (1 - np.exp(-K_PERM_WATER * hours))
t_wet = -np.log(1 - 5.0 / room_rh) / K_PERM_WATER
print(f'a dry bag passes 5 % relative humidity after {t_wet:.1f} h; ethanol is still at '
      f'{100 * np.exp(-k1 * t_wet):.0f} %')
assert abs(t_wet - 2.1) < 0.05
# TASK 5: write the holding time you would put in the procedure, and the one change to the bag
#         that would lengthen it most: thicker wall, different lining, or a fuller bag?

# %% [markdown]
# ## ODK application · O3 · response and recovery
#
# Use a repeated recording from [O3](../../odk-track.md#o3) to compare response and recovery between
# sessions, alongside temperature and humidity. Keep the storage-loss tasks above on their synthetic
# data unless a supervised experiment also measures the inlet concentration and has controls for
# leaks, adsorption and instrument drift. A declining ODK output in a box alone cannot identify sample
# loss. **Hand in:** the observed time course, repeatability and at least two competing explanations.
