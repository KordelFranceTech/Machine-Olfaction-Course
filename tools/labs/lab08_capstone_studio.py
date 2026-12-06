# %% [markdown]
# # Lab 08 · Capstone studio
#
# Goes with the design dossier and Module 20. This notebook is a small budget calculator. It reads
# a design as a table of values with their sources, carries it from gas to a reported number, and
# checks the result against requirements: signal, noise, detection limit, response time, error and
# running time. You enter your own variant of the reference build as a few changed rows.
#
# Every input is a design value or comes from a synthetic record. Nothing here is a measurement,
# so every result stands on rung 1 of the evidence ladder: a model. Lines marked `# TASK` are yours
# to change; the code runs as it stands.
#
# For an ODK integration, read the application at the end and the
# [ODK data guide](../../odk-data.md). The synthetic values here are not ODK specifications.


# %%
import warnings

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy import stats

warnings.filterwarnings('ignore', message='.*non-interactive.*')   # plt.show() is silent when run as a script
pd.set_option('display.width', 200)
pd.set_option('display.max_columns', 20)
pd.set_option('display.max_colwidth', 70)

# %% [markdown]
# ## 1. The design as a table
#
# Section 4 of the dossier lists every design value with a source and the stage that checks it.
# The calculator reads the same table, so a number without a source has nowhere to hide.

# %%
REFERENCE = pd.DataFrame(
    [('film_volume', 1.0, 'uL', 'dose chosen at stage B0', 'B2'),
     ('wetted_area', 37.0, 'mm2', 'area the drop covers on the chip', 'B2'),
     ('electrode_area', 12.6, 'mm2', '4 mm gold disc', 'B0'),
     ('oxygen_diffusivity', 7.3e-10, 'm2/s', 'Buzzeo et al. 2003, neat liquid', 'B3'),
     ('oxygen_solubility', 3.9, 'mol/m3 per atm', 'assumed; the least certain input', 'B3'),
     ('vapour_diffusivity', 3.0e-10, 'm2/s', 'design value: to confirm by measurement', 'B2'),
     ('noise_per_sample', 0.10, 'uA', 'synthetic blank of stage B3', 'B1, B3'),
     ('sample_interval', 0.2, 's', 'firmware setting', 'B6'),
     ('drift', 0.0006, 'uA/s', 'synthetic blank of stage B3', 'B3'),
     ('full_scale', 100.0, 'uA', 'input range of the readout', 'B1'),
     ('gas_path_time', 0.8, 's', 'Module 07, on bypass', 'B5'),
     ('filter_time', 0.5, 's', 'moving average', 'B6'),
     ('processing_time', 0.5, 's', 'processing and radio', 'B6'),
     ('load_pump', 150.0, 'mW', 'Module 20, example allocation', 'B6'),
     ('load_microcontroller', 18.0, 'mW', 'Module 20, example allocation', 'B6'),
     ('load_potentiostat', 12.0, 'mW', 'Module 20, example allocation', 'B6'),
     ('load_heater', 10.0, 'mW', 'Module 20, example allocation', 'B6'),
     ('load_radio', 7.0, 'mW', 'Module 20, example allocation', 'B6'),
     ('load_humidity_sensor', 3.0, 'mW', 'Module 20, example allocation', 'B6'),
     ('battery', 3.7, 'Wh', '3.7 V, 1 Ah cell', 'B6'),
     ('usable_fraction', 0.8, '-', 'allowance for ageing and cut-off', 'B6'),
     ('error_humidity', 6.0, '%', 'Module 20, example share', 'B3, B5'),
     ('error_recovery', 4.0, '%', 'Module 20, example share', 'B5'),
     ('error_calibration', 4.0, '%', 'Module 20, example share', 'B7'),
     ('error_standard', 3.0, '%', 'Module 20, example share', 'B3, B7'),
     ('error_readout', 2.0, '%', 'Module 20, example share', 'B1')],
    columns=['key', 'value', 'unit', 'source', 'checked at']).set_index('key')
print(REFERENCE.head(8))

# %% [markdown]
# ## 2. From the table to the numbers a requirement names
#
# - **Signal.** The plateau current of oxygen reduction, `i = n F A D S x / L`, with the solubility
#   `S` per atmosphere of oxygen and `x` the oxygen fraction (stage B0, integrated example).
# - **Noise.** White noise averages down and drift does not:
#   `sigma(T) = sqrt(sigma_s**2 * dt / T + (r * T)**2 / 2)` (Module 20).
# - **Detection limit.** `3.3 * sigma(T) / slope`.
# - **Response time.** The film, the gas path, the filter and the processing, added. The film needs
#   `0.30 L**2/D` when the electrode consumes the gas (oxygen) and `1.03 L**2/D` when nothing is
#   consumed (a vapour read by impedance). The requirement binds the slower of the two.
# - **Error and running time.** Root-sum-square of the shares; usable energy over the average load.

# %%
FARADAY = 96485.0


def noise(v, averaging_s):
    """Standard deviation of a T-second average, uA."""
    return np.sqrt(v['noise_per_sample'] ** 2 * v['sample_interval'] / averaging_s + (v['drift'] * averaging_s) ** 2 / 2)


def budget(design):
    v = design['value']
    thickness = v['film_volume'] * 1e-9 / (v['wetted_area'] * 1e-6)                                      # m
    slope = FARADAY * v['electrode_area'] * 1e-6 * v['oxygen_diffusivity'] * v['oxygen_solubility'] / 100 / thickness * 1e6
    best_time = (v['noise_per_sample'] ** 2 * v['sample_interval'] / v['drift'] ** 2) ** (1 / 3)
    film_vapour = 1.03 * thickness ** 2 / v['vapour_diffusivity']
    load = v[[k for k in v.index if k.startswith('load_')]].sum()
    return pd.Series({
        'film thickness (um)': thickness * 1e6,
        'current in air (uA)': 21 * slope,
        'slope (uA per % oxygen)': slope,
        'share of input range used': 21 * slope / v['full_scale'],
        'noise of a 1 s average (uA)': noise(v, 1.0),
        'detection limit at 1 s (% oxygen)': 3.3 * noise(v, 1.0) / slope,
        'best averaging time (s)': best_time,
        'detection limit there (% oxygen)': 3.3 * noise(v, best_time) / slope,
        'detection limit at 100 s (% oxygen)': 3.3 * noise(v, 100.0) / slope,
        'film, oxygen (s)': 0.30 * thickness ** 2 / v['oxygen_diffusivity'],
        'film, vapour (s)': film_vapour,
        'response time (s)': film_vapour + v['gas_path_time'] + v['filter_time'] + v['processing_time'],
        'combined error (%)': np.sqrt((v[[k for k in v.index if k.startswith('error_')]] ** 2).sum()),
        'average load (mW)': load,
        'running time (h)': v['battery'] * v['usable_fraction'] / load * 1000,
    })


reference = budget(REFERENCE)
print(reference.round(3).to_string())
# The numbers the course quotes for the reference build (stage B0, integrated example, Module 20).
assert abs(reference['film thickness (um)'] - 27.0) < 0.05
assert abs(reference['current in air (uA)'] - 26.9) < 0.1 and abs(reference['slope (uA per % oxygen)'] - 1.28) < 0.01
assert abs(reference['detection limit at 1 s (% oxygen)'] - 0.12) < 0.006
assert abs(reference['best averaging time (s)'] - 17.7) < 0.2 and abs(reference['detection limit there (% oxygen)'] - 0.034) < 0.001
assert abs(reference['detection limit at 100 s (% oxygen)'] - 0.11) < 0.003
assert abs(reference['film, oxygen (s)'] - 0.30) < 0.005 and abs(reference['film, vapour (s)'] - 2.5) < 0.02
assert abs(reference['response time (s)'] - 4.3) < 0.02 and abs(reference['combined error (%)'] - 9.0) < 1e-9
assert abs(reference['average load (mW)'] - 200) < 1e-9 and abs(reference['running time (h)'] - 14.8) < 0.01

# %% [markdown]
# ## 3. Requirements a test can fail
#
# A requirement names a quantity, a limit, the conditions and a test. The first four are the
# examples of Module 20. The fifth comes from the integrated example, where a reading above 95 % of
# the input range is reported as invalid.

# %%
REQUIREMENTS = pd.DataFrame(
    [('R1', 'Reading reaches 90 % of a step at the inlet within 6 s, at 20-30 C', 'response time (s)', '<=', 6.0, 'B2, B5'),
     ('R2', 'Oxygen from 5 to 21 % reported with a relative standard uncertainty of 10 % or less', 'combined error (%)', '<=', 10.0, 'B3, B5, B7'),
     ('R3', 'Detection limit, 3.3 sigma over slope with 1 s averaging, below 0.5 % oxygen', 'detection limit at 1 s (% oxygen)', '<=', 0.5, 'B7'),
     ('R4', 'Eight hours of logging on one charge', 'running time (h)', '>=', 8.0, 'B6'),
     ('R5', 'The current in air stays below 95 % of the input range', 'share of input range used', '<=', 0.95, 'B1')],
    columns=['id', 'requirement', 'quantity', 'sense', 'limit', 'tested at']).set_index('id')
# TASK 1: rewrite this table for your project. Keep at least one limit your variant could fail,
#         and fix every limit before you run the next cell.


def check(result, requirements=REQUIREMENTS):
    rows = []
    for rid, r in requirements.iterrows():
        value = result[r['quantity']]
        ok = value <= r['limit'] if r['sense'] == '<=' else value >= r['limit']
        margin = (r['limit'] - value) / r['limit'] if r['sense'] == '<=' else (value - r['limit']) / r['limit']
        rows.append((rid, r['quantity'], round(float(value), 3), r['sense'], r['limit'], 'pass' if ok else 'FAIL', f'{100 * margin:+.0f} %'))
    return pd.DataFrame(rows, columns=['id', 'quantity', 'value', '', 'limit', 'verdict', 'margin']).set_index('id')


print(check(reference))
assert (check(reference)['verdict'] == 'pass').all()

# %% [markdown]
# ## 4. Variants
#
# A variant is a few changed rows, each with its own source. Three examples follow. Where a value
# is not known, the source says so, and the dossier carries it as a risk.
#
# - **Through the dryer.** The gas path of Module 07 with the dryer in line.
# - **Gel film.** A film about 6 um thick, the thickness Lee et al. (2020) cast. The diffusion
#   coefficients in a gel are not known here, so the neat-liquid values stay in as placeholders.
# - **Warm film.** The film held at 50 C. Module 10 estimates diffusion 2.3 times faster. A warm
#   film dissolves less gas, by an amount this table does not know.

# %%
def variant(changes):
    design = REFERENCE.copy()
    for key, (value, source) in changes.items():
        design.loc[key, 'value'] = value
        design.loc[key, 'source'] = source
    return design


UNKNOWN = 'to confirm by measurement'
VARIANTS = {
    'reference': {},
    'through the dryer': {'gas_path_time': (3.8, 'Module 07, through the dryer')},
    'gel film, 6 um': {'film_volume': (6e-3 * 37.0, 'about 6 um over 37 mm2 (Lee et al. 2020)'),
                       'oxygen_diffusivity': (7.3e-10, f'neat-liquid value; in a gel, {UNKNOWN}'),
                       'vapour_diffusivity': (3.0e-10, f'neat-liquid value; in a gel, {UNKNOWN}')},
    'warm film, 50 C': {'oxygen_diffusivity': (2.3 * 7.3e-10, f'Module 10 estimate at 50 C; {UNKNOWN}'),
                        'vapour_diffusivity': (2.3 * 3.0e-10, f'Module 10 estimate at 50 C; {UNKNOWN}'),
                        'oxygen_solubility': (3.9, f'value at 25 C; lower when warm, {UNKNOWN}'),
                        'load_heater': (60.0, f'placeholder; {UNKNOWN}')},
    # TASK 2: add your own variant here. Give every changed value a source: a paper, a datasheet,
    #         a derivation, an earlier lab, or UNKNOWN.
}

designs = {name: variant(changes) for name, changes in VARIANTS.items()}
results = pd.DataFrame({name: budget(d) for name, d in designs.items()})
print(results.round(3).to_string())
verdicts = pd.DataFrame({name: check(results[name])['verdict'] for name in results})
print()
print(verdicts.to_string())
for name, d in designs.items():
    open_values = int(d['source'].str.contains(UNKNOWN).sum())
    print(f'{name:18s} fails {list(verdicts.index[verdicts[name] == "FAIL"])}; {open_values} values still {UNKNOWN}')

assert abs(results.loc['response time (s)', 'through the dryer'] - 7.3) < 0.02                       # Module 20
assert verdicts.loc['R1', 'through the dryer'] == 'FAIL' and verdicts.loc['R5', 'gel film, 6 um'] == 'FAIL'
assert (verdicts['warm film, 50 C'] == 'pass').all()

# %%
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2))
parts = ['film_vapour', 'gas_path_time', 'filter_time', 'processing_time']
labels = ['film', 'gas path', 'filter', 'processing']
left = np.zeros(len(designs))
for part, label in zip(parts, labels):
    width = np.array([results.loc['film, vapour (s)', n] if part == 'film_vapour' else d.loc[part, 'value']
                      for n, d in designs.items()])
    axes[0].barh(list(designs), width, left=left, label=label)
    left += width
axes[0].axvline(6.0, color='k', ls='--')
axes[0].text(6.1, -0.4, 'limit 6 s')
axes[0].set(xlabel='time to 90 % of a step (s)', title='Model: where the response time goes')
axes[0].invert_yaxis()
axes[0].legend()
T = np.logspace(-0.7, 2.5, 200)
for name, d in designs.items():
    axes[1].loglog(T, 3.3 * noise(d['value'], T) / results.loc['slope (uA per % oxygen)', name], label=name)
axes[1].axhline(0.5, color='k', ls='--')
axes[1].set(xlabel='averaging time (s)', ylabel='detection limit (% oxygen)', title='Model: detection limit against averaging time')
axes[1].legend()
fig.tight_layout()
plt.show()

# %% [markdown]
# ## 5. What must stay true
#
# A pass with a wide margin is cheap to defend. A pass with a narrow one needs a tolerance: how far
# may an input move before the requirement fails? Invert the binding relation.

# %%
v = REFERENCE['value']
film_allowance = 6.0 - (v['gas_path_time'] + v['filter_time'] + v['processing_time'])                # s left for the film
thickest = np.sqrt(film_allowance * v['vapour_diffusivity'] / 1.03)                                    # m
slowest = 1.03 * (reference['film thickness (um)'] * 1e-6) ** 2 / film_allowance                       # m2/s
largest_load = v['battery'] * v['usable_fraction'] / 8.0 * 1000                                        # mW
thinnest = reference['film thickness (um)'] * reference['share of input range used'] / 0.95            # um
print(f'R1 leaves {film_allowance:.1f} s for the film: at most {thickest * 1e6:.1f} um, a dose of '
      f'{thickest * v["wetted_area"] * 1e-6 * 1e9:.2f} uL; or a vapour diffusivity of at least {slowest:.2e} m2/s')
print(f'R4 allows an average load of {largest_load:.0f} mW')
print(f'R5 allows a film no thinner than {thinnest:.1f} um on this input range')
assert abs(thickest * 1e6 - 35.0) < 0.1 and abs(slowest - 1.79e-10) < 0.01e-10 and abs(largest_load - 370) < 0.01
# TASK 3: find the tolerance on the one input that decides your variant's narrowest margin.

# %% [markdown]
# ## 6. Replace design values with measured ones
#
# After a stage, a measured value replaces the design value and the claim moves up a rung. Stage B7
# computes its detection limit from 20 blanks with false-positive and false-negative rates of 5 %.
# The inputs below are the stage's synthetic record, so the rung is still 1. Note that the factor
# is 3.54 and not 3.3: compare definitions before numbers.

# %%
def detection_limit(blank_sd, slope, n_blanks=20):
    """Stage B7's definition: alpha = beta = 0.05, blank scatter from n blanks."""
    return 2 * stats.t.ppf(0.95, n_blanks - 1) * blank_sd * np.sqrt(1 + 1 / n_blanks) / slope


oxygen = detection_limit(blank_sd=0.044, slope=1.279)          # uA, uA per %: synthetic record of stage B7
ethanol = detection_limit(blank_sd=5.2e-3, slope=89e-6)        # ohm, ohm per ppm: synthetic record of stage B7
print(f'factor {2 * stats.t.ppf(0.95, 19) * np.sqrt(1.05):.2f}; oxygen {oxygen:.2f} %; ethanol {ethanol:.0f} ppm')
assert abs(oxygen - 0.12) < 0.005 and abs(ethanol - 207) < 1

EVIDENCE = pd.DataFrame(
    [('R3', 'detection limit 0.12 % oxygen', 1, 'synthetic record of stage B7', 'b7-oxygen.csv'),
     ('R1', 'response time 4.3 s by budget', 1, 'this notebook', '-')],
    columns=['test', 'result', 'rung', 'devices and days', 'data file'])
print(EVIDENCE.to_string(index=False))
# TASK 4: fill this table for your project, one row per test, pass or fail. Take results from your
#         earlier labs and stages. A simulated or synthetic result is rung 1, whatever its size.

# %% [markdown]
# ## ODK application · O7 · an ODK application with evidence
#
# Build the capstone around a local recording workflow, a held-out condition classifier, a robot
# integration, or a comparison with the app's edge OVLM. Use the [design dossier](../../design-studio.md)
# and [O7](../../odk-track.md#o7). **Hand in:** versioned inputs, a simple baseline, held-out results,
# one tested failure path and your limits of interpretation. The calculator above models the optional
# reference build; its film dimensions, microamp values and detection limits are not ODK parameters.
# Use a separate budget in your actual units. A measured concentration detection limit remains
# unestablished without reference standards.
