# %% [markdown]
# # Lab 01 · Units and measurement
#
# Goes with stage B0 of the reference build. You convert the build's test gases between amount
# fraction, partial pressure and concentration, count the oxygen molecules that arrive at the film,
# predict the oxygen current, and find which input limits that prediction.
#
# Every number here is computed from the design values of the course. Nothing is a measurement.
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

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script

R = 8.314462618        # J/(mol K)
F = 96485.33212        # C/mol
N_A = 6.02214076e23    # 1/mol
T0 = 298.15            # K, 25 C
P0 = 101325.0          # Pa, one standard atmosphere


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
# ## 1. Four ways to state an amount
#
# For an ideal gas, an amount fraction `x` at total pressure `P` and temperature `T` gives the partial
# pressure `p = x P`, the concentration `c = x P / (R T)`, the mass concentration `c M` and the number
# density `c N_A`. Relative humidity is the water partial pressure over its saturation value, taken
# here from the Magnus form used in Module 08.

# %%
def p_sat_water(t_celsius):
    """Saturation vapour pressure of water in Pa (Magnus form, as in Module 08)."""
    return 610.94 * np.exp(17.625 * t_celsius / (t_celsius + 243.04))


def state(x, molar_mass, pressure=P0, temperature=T0):
    """Partial pressure (Pa), concentration (mol/m3), mass concentration (mg/m3), molecules per cm3."""
    p = x * pressure
    c = p / (R * temperature)
    return p, c, c * molar_mass * 1e3, c * N_A * 1e-6


x_water = 0.50 * p_sat_water(25.0) / P0            # room air at 50 % relative humidity
gases = [                                           # name, amount fraction, molar mass in g/mol
    ('oxygen in air, 21 %', 0.21, 32.00),
    ('carbon dioxide, 5 %', 0.05, 44.01),
    ('water, 50 % RH at 25 C', x_water, 18.02),
    ('ethanol, 100 ppm', 100e-6, 46.07),
    # TASK 1: add acetone at 100 ppm (58.08 g/mol) and isopropanol at 100 ppm (60.10 g/mol).
]
table = pd.DataFrame(
    [(name, x * 100, *state(x, m)) for name, x, m in gases],
    columns=['gas', 'fraction_percent', 'partial_pressure_pa', 'mol_per_m3', 'mg_per_m3', 'molecules_per_cm3'])
print(table.to_string(index=False, float_format=lambda v: f'{v:.4g}'))

c_o2 = state(0.21, 32.00)[1]
assert abs(c_o2 - 8.58) < 0.01                      # Module 01: 8.58 mol/m3
assert abs(state(1e-6, 46.07)[1] - 4.09e-5) < 1e-7  # one ppm is 4.09e-5 mol/m3
assert abs(state(1e-6, 46.07)[2] - 1.88) < 0.01     # and 1.88 mg/m3 of ethanol
assert abs(x_water - 0.016) < 0.001                 # 1.6 % water by volume

# %% [markdown]
# The film responds to concentration, not to fraction. The same 21 % gives fewer molecules per
# volume at lower pressure or higher temperature.

# %%
for label, pressure, temperature in [('25 C, 101.3 kPa', P0, T0), ('25 C, 84 kPa', 84e3, T0),
                                     ('35 C, 101.3 kPa', P0, 308.15)]:
    c = state(0.21, 32.00, pressure, temperature)[1]
    print(f'21 % oxygen at {label}: {c:.2f} mol/m3, {100 * (c / c_o2 - 1):+.1f} % against the reference')
# TASK 1 (continued): what does a sensor calibrated at sea level read, in percent, for 21 % oxygen at 84 kPa?

# %% [markdown]
# ## 2. Wet and dry basis
#
# Adding water at constant total pressure dilutes everything else: `x_wet = x_dry (1 - x_water)`.

# %%
rh = 0.75                                           # the humidity jar of stage B2
x_w = rh * p_sat_water(25.0) / P0
x_o2_wet = 0.21 * (1 - x_w)
print(f'water at {rh:.0%} RH and 25 C: {100 * x_w:.2f} % by volume')
print(f'oxygen falls from 21.00 % (dry basis) to {100 * x_o2_wet:.2f} % (wet basis), '
      f'{state(x_o2_wet, 32.00)[1]:.2f} mol/m3')
assert abs(100 * x_o2_wet - 20.51) < 0.02
# TASK 2: repeat for simulated breath at 34 C and 90 % relative humidity. How much oxygen signal does dilution cost?

# %% [markdown]
# ## 3. From a concentration to molecules arriving
#
# Four rates, all in mol/s, for oxygen in air over the build's film.
#
# - **Striking the film.** Kinetic theory gives a wall-collision flux `c v / 4`, with mean speed
#   `v = sqrt(8 R T / (pi M))`.
# - **Crossing still gas.** Diffusion across a layer `delta` thick supplies at most `D_g c / delta`.
# - **Delivered by the flow.** `Q c`.
# - **Consumed by the electrode.** `i / (n F)` at the predicted plateau.

# %%
A_WELL = 37e-6          # m2, film surface
A_DISC = 12.6e-6        # m2, working electrode of the three-electrode chip
L_FILM = 1.0e-9 / A_WELL   # m, one microlitre spread over the well
D_FILM = 7.3e-10        # m2/s, oxygen in [EMIM][NTf2] (Buzzeo et al. 2003)
S_O2 = 3.9              # mol/m3 under one atmosphere of oxygen (assumed, second-hand)
D_GAS = 2e-5            # m2/s, small molecules in air
DELTA = 1e-3            # m, still gas above the film
Q = 100e-6 / 60         # m3/s, 100 mL/min

K = S_O2 / (P0 / (R * T0))                           # partition coefficient, film over gas
c_film = K * c_o2                                    # mol/m3 at the top of the film
i_ss = F * A_DISC * D_FILM * c_film / L_FILM         # A, one electron per molecule

mean_speed = np.sqrt(8 * R * T0 / (np.pi * 0.032))
rates = {
    'strikes the film surface': c_o2 * mean_speed / 4 * A_WELL,
    'can cross 1 mm of still gas': D_GAS * c_o2 / DELTA * A_DISC,
    'delivered by 100 mL/min': Q * c_o2,
    'consumed at the electrode': i_ss / F,
}
for name, rate in rates.items():
    print(f'{name:30s} {rate:9.2e} mol/s   {rate * N_A:9.2e} molecules/s')
held = c_film * A_WELL * L_FILM
print(f'held in the film at equilibrium: {held:.2e} mol, {held * N_A:.1e} molecules, '
      f'{held / rates["consumed at the electrode"]:.1f} s of consumption')

assert abs(K - 0.095) < 0.001 and abs(c_film - 0.82) < 0.005
assert abs(mean_speed - 444) < 1
assert abs(rates['delivered by 100 mL/min'] - 1.43e-5) < 1e-7
assert abs(rates['consumed at the electrode'] - 2.8e-10) < 1e-11

fig, ax = plt.subplots(figsize=(7.5, 3.2))
ax.barh(list(rates), list(rates.values()), color='tab:blue')
ax.set_xscale('log')
ax.invert_yaxis()
ax.set_xlabel('oxygen, mol/s')
ax.set_title('Supply and consumption of oxygen (computed from design values)')
fig.tight_layout()
plt.show()

# %% [markdown]
# The fraction of the delivered oxygen that the electrode consumes is a property of the design,
# not of the concentration: `A D K / (L Q)`.

# %%
capture = A_DISC * D_FILM * K / (L_FILM * Q)
print(f'capture fraction at 100 mL/min: {capture:.2e}')
assert abs(capture - rates['consumed at the electrode'] / rates['delivered by 100 mL/min']) < 1e-9
# TASK 3: at what flow, in mL/min, would the electrode consume 1 % of what is delivered?
#         Below that flow the current starts to depend on the pump.

# %% [markdown]
# ## 4. Predict the film concentration and the current
#
# The inputs and their ranges are those of stage B0. Each range bounds the central 95 % of what is
# plausible. They are judgements, to be replaced by measurements.

# %%
inputs = pd.read_csv(data_dir() / 'build' / 'b0-inputs.csv', comment='#').set_index('symbol')
print(inputs[['unit', 'nominal', 'low', 'high', 'distribution']])


def oxygen_current(n=1.0, A=12.6, D=7.3e-10, S=3.9, x=0.21, P=101.325, V=1.0, A_well=37.0):
    """Plateau current in microamps. Units as in b0-inputs.csv: mm2, m2/s, mol/m3, kPa, microlitres."""
    thickness = V * 1e-9 / (A_well * 1e-6)                      # m
    c_top = S * x * P * 1e3 / P0                                # mol/m3, Henry's law
    return n * F * A * 1e-6 * D * c_top / thickness * 1e6


nominal = {sym: float(row['nominal']) for sym, row in inputs.iterrows()}
i_nominal = oxygen_current(**nominal)
thickness_um = nominal['V'] / nominal['A_well'] * 1e3
print(f'film thickness {thickness_um:.1f} um; film concentration {c_film:.2f} mol/m3; '
      f'plateau {i_nominal:.1f} uA; {i_nominal / 21:.2f} uA per percent; '
      f'L^2/D = {(thickness_um * 1e-6) ** 2 / nominal["D"]:.2f} s')
assert abs(i_nominal - 26.9) < 0.1 and abs(i_nominal - i_ss * 1e6) < 0.05      # canon: about 27 uA
assert abs((thickness_um * 1e-6) ** 2 / nominal['D'] - 1.0) < 0.01               # canon: 1.0 s
# TASK 4: enter the film thickness in micrometres instead of metres and see what the model returns.
#         Then write one assert that would have caught the mistake.

# %% [markdown]
# ## 5. Sensitivity
#
# The model is a product of powers, so its logarithm is a sum. Each input contributes its own
# relative uncertainty times an exponent of +1 or -1. Convert every 95 % range to a standard
# deviation of the logarithm, then add variances.

# %%
exponent = {'A': 1, 'D': 1, 'S': 1, 'P': 1, 'V': -1, 'A_well': 1}
rows = []
for sym, power in exponent.items():
    row = inputs.loc[sym]
    low_i = oxygen_current(**{**nominal, sym: float(row['low'])})
    high_i = oxygen_current(**{**nominal, sym: float(row['high'])})
    if row['distribution'] == 'lognormal':
        sigma_log = np.log(float(row['high']) / float(row['nominal'])) / 1.96
    else:
        sigma_log = (float(row['high']) / float(row['nominal']) - 1) / 1.96
    rows.append((sym, power, min(low_i, high_i), max(low_i, high_i), sigma_log))
sens = pd.DataFrame(rows, columns=['input', 'exponent', 'current_low_ua', 'current_high_ua', 'sigma_log'])
sens['variance_share_percent'] = 100 * sens['sigma_log'] ** 2 / (sens['sigma_log'] ** 2).sum()
sens = sens.sort_values('variance_share_percent', ascending=False)
print(sens.to_string(index=False, float_format=lambda v: f'{v:.3g}'))

sigma_total = np.sqrt((sens['sigma_log'] ** 2).sum())
low90, high90 = i_nominal * np.exp(-1.645 * sigma_total), i_nominal * np.exp(1.645 * sigma_total)
print(f'combined: a factor of {np.exp(1.645 * sigma_total):.2f} either way; 90 % interval {low90:.0f} to {high90:.0f} uA')
share_SD = sens.set_index('input').loc[['S', 'D'], 'variance_share_percent'].sum()
assert 96 < share_SD < 98                           # stage B0: solubility and diffusion carry 97 %
assert abs(low90 - 14) < 1 and abs(high90 - 53) < 1

# %% [markdown]
# Check the algebra by Monte Carlo: draw every input from its range and evaluate the model.

# %%
rng = np.random.default_rng(1)
draws = 20000
sample = {}
for sym, row in inputs.iterrows():
    nom, high = float(row['nominal']), float(row['high'])
    if row['distribution'] == 'fixed':
        sample[sym] = np.full(draws, nom)
    elif row['distribution'] == 'normal':
        sample[sym] = nom + (high - nom) / 1.96 * rng.standard_normal(draws)
    else:
        sample[sym] = nom * np.exp(np.log(high / nom) / 1.96 * rng.standard_normal(draws))
current = oxygen_current(**sample)
p5, p50, p95 = np.percentile(current, [5, 50, 95])
inside = np.mean((current > i_nominal / 2) & (current < i_nominal * 2))
print(f'Monte Carlo: median {p50:.1f} uA, 5th to 95th percentile {p5:.1f} to {p95:.1f} uA, '
      f'{inside:.0%} within a factor of two of {i_nominal:.1f} uA')
assert abs(p5 - low90) < 1 and abs(p95 - high90) < 1.5 and 0.88 < inside < 0.92

fig, axes = plt.subplots(1, 2, figsize=(10, 3.6))
order = sens.iloc[::-1]
axes[0].barh(order['input'], order['current_high_ua'] - order['current_low_ua'], left=order['current_low_ua'],
             color='tab:blue')
axes[0].axvline(i_nominal, color='k', lw=1)
axes[0].set_xlabel('predicted current, uA')
axes[0].set_title('One input at a time, across its range')
axes[1].hist(current, bins=np.logspace(np.log10(5), np.log10(150), 60), color='tab:blue')
axes[1].axvspan(i_nominal / 2, i_nominal * 2, color='tab:orange', alpha=0.2, label='factor of two')
axes[1].set_xscale('log')
axes[1].set_xlabel('predicted current, uA')
axes[1].set_title('All inputs at once (model output, not data)')
axes[1].legend()
fig.tight_layout()
plt.show()

# %% [markdown]
# ## 6. What is worth measuring first

# %%
# TASK 5: suppose you measure the solubility yourself to within 20 % (95 % range). Replace its
#         sigma_log below and report the new 90 % interval. Then do the same for the film volume
#         measured to within 2 % by mass. Which measurement is worth making?
sigma = sens.set_index('input')['sigma_log'].copy()
sigma['S'] = np.log(2.0) / 1.96        # baseline: a factor of two. Change this line.
total = np.sqrt((sigma ** 2).sum())
print(f'90 % interval: {i_nominal * np.exp(-1.645 * total):.0f} to {i_nominal * np.exp(1.645 * total):.0f} uA')

# %% [markdown]
# ## ODK application · O1 · units and exported fields
#
# Inspect one app export using the [ODK data guide](../../odk-data.md). List the compound labels and
# their documented units beside temperature and relative humidity. Redo Task 1 only for a channel
# whose amount-fraction unit is confirmed; use an independently measured pressure, or label 101.325
# kPa as an assumption. Pressure is not required to be present in an ODK record. **Hand in:** the
# field map, a unit conversion and the effect of the assumed pressure. Continue at
# [O1](../../odk-track.md#o1).
