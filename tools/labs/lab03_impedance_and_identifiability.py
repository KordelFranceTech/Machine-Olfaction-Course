# %% [markdown]
# # Lab 03 · Impedance and identifiability
#
# Goes with stage B2 of the reference build. You fit a series resistance and a constant-phase
# element to five film spectra, decide which films pass, and then find out which parameters the
# measured band can fix and which it cannot.
#
# The spectra are SYNTHETIC teaching data shipped with the course (`b2-impedance.csv` and
# `b1-impedance.csv`). Nothing here is a measurement.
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
from scipy.optimize import least_squares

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


films = pd.read_csv(data_dir() / 'build' / 'b2-impedance.csv', comment='#')
films['z'] = films['z_real_ohm'] + 1j * films['z_imag_ohm']
spectra = {name: (g['frequency_hz'].to_numpy(), g['z'].to_numpy()) for name, g in films.groupby('film', sort=False)}
print({name: f.size for name, (f, z) in spectra.items()})

# %% [markdown]
# ## 1. Look before you fit
#
# Plot magnitude and phase against frequency. A film on an interdigitated chip is close to a
# resistor in series with a capacitor: the magnitude should fall with frequency towards a floor,
# the series resistance `R_s`. Check whether the floor is reached inside the band.

# %%
fig, axes = plt.subplots(1, 2, figsize=(10, 3.8))
for name, (f, z) in spectra.items():
    axes[0].loglog(f, np.abs(z), label=name)
    axes[1].semilogx(f, np.degrees(np.angle(z)), label=name)
axes[0].set(xlabel='frequency, Hz', ylabel='|Z|, ohm', title='Synthetic data: five films')
axes[1].set(xlabel='frequency, Hz', ylabel='phase, degrees')
axes[1].axhline(-75, color='k', lw=0.8, ls=':')
axes[0].legend(fontsize=8)
fig.tight_layout()
plt.show()

top = pd.DataFrame([{'film': name, 'abs_z_at_100khz': abs(z[np.argmax(f)]), 'real_z_at_100khz': z[np.argmax(f)].real,
                     'phase_at_100khz_deg': np.degrees(np.angle(z[np.argmax(f)]))} for name, (f, z) in spectra.items()])
print(top.to_string(index=False, float_format=lambda v: f'{v:.1f}'))
# The phase at 100 kHz is still near -45 degrees: the floor has not been reached, so neither column is R_s.

# %% [markdown]
# ## 2. Fit the model
#
# `Z = R_s + 1 / (Q (j w)^alpha)`. The second term is a constant-phase element: a capacitor when
# `alpha = 1`, something less ideal below that. The noise is proportional to `|Z|`, so each residual
# is divided by `|Z|`. Standard errors come from the Jacobian at the best fit.

# %%
def model(params, freq):
    r_s, log_q, alpha = params[:3]
    element = 10 ** log_q * (1j * 2 * np.pi * freq) ** alpha          # admittance of the element
    if len(params) == 4:                                              # optional leak across the element
        element = element + 1 / 10 ** params[3]
    return r_s + 1 / element


def fit(freq, z, start=(10.0, -6.3, 0.9), fixed_leak=None):
    """Weighted complex least squares. Returns parameters, standard errors, covariance, rms residual."""
    def residual(p):
        full = p if fixed_leak is None else [*p, fixed_leak]
        r = (model(full, freq) - z) / np.abs(z)
        return np.concatenate([r.real, r.imag])
    out = least_squares(residual, start, x_scale=(1.0, 0.1, 0.05))
    dof = 2 * freq.size - len(start)
    s2 = 2 * out.cost / dof
    cov = s2 * np.linalg.inv(out.jac.T @ out.jac)
    return out.x, np.sqrt(np.diag(cov)), cov, np.sqrt(s2)


results = {}
rows = []
for name, (f, z) in spectra.items():
    p, se, cov, rms = fit(f, z)
    results[name] = (p, se, cov)
    rows.append({'film': name, 'r_s_ohm': p[0], 'se_r_s': se[0], 'q_s_s^alpha': 10 ** p[1], 'alpha': p[2],
                 'se_alpha': se[2], 'rms_residual_percent': 100 * rms})
fits = pd.DataFrame(rows)
print(fits.to_string(index=False, float_format=lambda v: f'{v:.3g}'))

p1, se1, cov1 = results['film_1']
element_1hz = 1 / (10 ** p1[1] * (2 * np.pi) ** p1[2])
f_floor = (1 / (10 ** p1[1] * p1[0])) ** (1 / p1[2]) / (2 * np.pi)
print(f'film_1: element is {element_1hz / 1e3:.0f} kohm at 1 Hz and equals R_s at {f_floor / 1e3:.0f} kHz')
assert abs(p1[0] - 11.1) < 0.2 and abs(p1[2] - 0.90) < 0.005        # Module 06: 11.1 ohm, alpha 0.90
assert abs(element_1hz - 425e3) < 10e3                               # Module 06: 425 kohm at 1 Hz
# TASK 1: plot the residuals of one fit against frequency, real and imaginary parts separately.
#         A good model leaves no pattern in them.

# %% [markdown]
# ## 3. Decide which films pass
#
# `R_s` is contacts plus film. The contacts were measured at stage B1 with a shorting chip in place
# of the electrode. Stage B2 passes a film whose resistance is within 15 % of 9.0 ohm and whose
# phase at 1 Hz is below -75 degrees.

# %%
dummy = pd.read_csv(data_dir() / 'build' / 'b1-impedance.csv', comment='#')
short = dummy[(dummy['case'] == 'shorting_chip') & (dummy['frequency_hz'] <= 1e3)]
r_contact = short['z_real_ohm'].mean()
R_FILM_PREDICTED = 8.16 / 0.91            # cell constant over conductivity: 9.0 ohm
print(f'contact resistance from the shorting chip: {r_contact:.2f} ohm; predicted film resistance {R_FILM_PREDICTED:.2f} ohm')

verdict = []
for name, (p, se, cov) in results.items():
    r_film = p[0] - r_contact
    phase = np.degrees(np.angle(model(p, np.array([1.0]))[0]))
    ok_r = abs(r_film / R_FILM_PREDICTED - 1) <= 0.15
    ok_phase = phase < -75
    verdict.append({'film': name, 'r_film_ohm': r_film, 'deviation_percent': 100 * (r_film / R_FILM_PREDICTED - 1),
                    'phase_1hz_deg': phase, 'resistance_ok': ok_r, 'phase_ok': ok_phase, 'pass': ok_r and ok_phase})
verdict = pd.DataFrame(verdict)
print(verdict.to_string(index=False, float_format=lambda v: f'{v:.1f}'))
assert verdict['pass'].tolist() == [True, True, True, False, False]
# TASK 2: repeat the resistance test with |Z| at 100 kHz in place of the fitted R_s. Which good films now fail?
#         Then match each film that fails the proper test to a row of the "When it fails" table of stage B2.

# %% [markdown]
# ## 4. Cut the top of the band
#
# A fit always returns a number. To see whether the data could have fixed it, simulate the same
# film many times with fresh noise, fit each copy, and look at the spread. Do this with the top of
# the band cut lower and lower.
#
# The noise matters as much as the band. The data file has noise of 1 % in the magnitude only,
# which leaves the phase exact. The second column spreads the same 1 % over the real and imaginary
# parts independently. The third is what the Jacobian of the one real spectrum reports.

# %%
rng = np.random.default_rng(3)
freq_full = spectra['film_1'][0]
truth = p1


def spread(f_low, f_high, noise='magnitude', copies=200):
    """Central 90 % of fitted R_s and alpha over simulated spectra restricted to [f_low, f_high]."""
    f = freq_full[(freq_full >= f_low) & (freq_full <= f_high)]
    clean = model(truth, f)
    fitted = []
    for _ in range(copies):
        if noise == 'magnitude':                       # as in the data file
            noisy = clean * (1 + 0.01 * rng.standard_normal(f.size))
        else:                                          # the same size, independent on the two parts
            noisy = clean + np.abs(clean) * 0.01 / np.sqrt(2) * (rng.standard_normal(f.size)
                                                                  + 1j * rng.standard_normal(f.size))
        fitted.append(fit(f, noisy, start=truth)[0])
    lo, hi = np.percentile(np.array(fitted), [5, 95], axis=0)
    return f.size, lo, hi


rows = []
for f_high in (1e5, 1e4, 1e3, 1e2):
    n, lo, hi = spread(1.0, f_high)
    lo_b, hi_b = spread(1.0, f_high, noise='both')[1:]
    keep = freq_full <= f_high
    se_real = fit(freq_full[keep], spectra['film_1'][1][keep], start=truth)[1]
    rows.append({'top_of_band_hz': f_high, 'points': n, 'r_s_5': lo[0], 'r_s_95': hi[0],
                 'r_s_half_width': (hi[0] - lo[0]) / 2, 'half_width_noise_on_both_parts': (hi_b[0] - lo_b[0]) / 2,
                 'jacobian_1.645_se': 1.645 * se_real[0]})
top_table = pd.DataFrame(rows)
print(top_table.to_string(index=False, float_format=lambda v: f'{v:.3g}'))
tolerance = 0.15 * R_FILM_PREDICTED
print(f'the 15 % test needs R_s to better than {tolerance:.2f} ohm')
assert top_table['r_s_half_width'].iloc[0] < 0.15          # Module 06: 11.1 +/- 0.1 ohm over the full band
assert 0.18 < top_table['r_s_half_width'].iloc[1] < 0.35   # about 0.25 ohm when the band stops at 10 kHz
assert 2.2 < top_table['r_s_half_width'].iloc[2] < 3.5     # about 2.8 ohm when it stops at 1 kHz
assert 0.5 < top_table['half_width_noise_on_both_parts'].iloc[1] / top_table['jacobian_1.645_se'].iloc[1] < 1.5

fig, ax = plt.subplots(figsize=(6.5, 3.8))
ax.errorbar(top_table['top_of_band_hz'], (top_table['r_s_5'] + top_table['r_s_95']) / 2,
            yerr=top_table['r_s_half_width'], fmt='o', capsize=4)
ax.axhline(truth[0], color='k', lw=0.8)
ax.axhspan(truth[0] - tolerance, truth[0] + tolerance, color='tab:orange', alpha=0.25, label='15 % of the film resistance')
ax.set_xscale('log')
ax.set(xlabel='top of the band, Hz (bottom fixed at 1 Hz)', ylabel='fitted R_s, ohm (central 90 %)',
       title='Synthetic data: what a shorter band does to R_s')
ax.legend()
fig.tight_layout()
plt.show()
# TASK 3: explain why the first Monte Carlo column is narrower than the Jacobian's figure and the second is not.
#         State how high the band must reach for the 15 % test to mean anything, for each kind of noise.

# %% [markdown]
# ## 5. Cut the bottom of the band
#
# Cutting the bottom barely widens `alpha`. What it removes is the evidence that the model still
# holds lower down. Put a resistor `R_leak` in parallel with the element. It matters only where the
# element's impedance has risen to meet it. Fix `R_leak` at a series of values, refit the other
# three parameters, and find the smallest leak that the data cannot exclude.

# %%
NOISE = 0.01 / np.sqrt(2)          # 1 % noise on |Z| is 0.707 % on each of the real and imaginary parts


def leak_bound(freq, z, leaks=np.logspace(9, 4, 41)):
    """Scan from a large leak resistance downwards; return the last value that fits as well as no leak (95 %)."""
    def chi2(leak):
        rms = fit(freq, z, start=p1, fixed_leak=np.log10(leak))[3]
        return (rms / NOISE) ** 2 * (2 * freq.size - 3)
    reference = chi2(1e12)
    excess = np.array([chi2(leak) - reference for leak in leaks])
    first_bad = int(np.argmax(excess > 3.84))
    return leaks[first_bad - 1], leaks, excess


f1, z1 = spectra['film_1']
rows = []
for f_low in (1.0, 10.0, 100.0):
    keep = f1 >= f_low
    bound, leaks, excess = leak_bound(f1[keep], z1[keep])
    element = 1 / (10 ** p1[1] * (2 * np.pi * f_low) ** p1[2])
    n, lo, hi = spread(f_low, 1e5)
    rows.append({'bottom_of_band_hz': f_low, 'element_at_bottom_ohm': element, 'smallest_leak_not_excluded_ohm': bound,
                 'alpha_half_width': (hi[2] - lo[2]) / 2})
    if f_low == 1.0:
        profile = (leaks, excess)
bottom_table = pd.DataFrame(rows)
print(bottom_table.to_string(index=False, float_format=lambda v: f'{v:.3g}'))
shift_40M = abs(1 / (1 / element_1hz + 1 / 40e6) - element_1hz) / element_1hz
f_needed = (1 / (10 ** p1[1] * 0.01 * 1e9)) ** (1 / p1[2]) / (2 * np.pi)      # where the element reaches 10 Mohm
print(f'a 40 Mohm leak moves |Z| at 1 Hz by {100 * shift_40M:.1f} %, the size of the noise')
print(f'to see a 1 Gohm leak at the 1 % level the band must reach down to about {f_needed:.3f} Hz')
assert abs(f_needed - 0.030) < 0.003
assert abs(100 * shift_40M - 1.0) < 0.3                    # Module 06: 40 Mohm shifts Z at 1 Hz by 1 %
assert 10e6 < bottom_table['smallest_leak_not_excluded_ohm'].iloc[0] < 300e6

fig, ax = plt.subplots(figsize=(6.5, 3.6))
ax.semilogx(profile[0], profile[1], 'o-')
ax.axhline(3.84, color='k', lw=0.8, ls=':')
ax.set_yscale('symlog', linthresh=10)
ax.set(xlabel='assumed leak resistance, ohm', ylabel='increase in chi-squared',
       title='Synthetic data: the band bounds a leak from below only')
fig.tight_layout()
plt.show()

# %% [markdown]
# Now the failure this allows. A smear of ionic liquid between the pads is a leak of about
# 2.2 megohm (Module 09). Simulate that film, measure it only from 100 Hz upwards, fit the model
# without a leak, and extrapolate the phase to 1 Hz.

# %%
leaky_truth = [*p1, np.log10(2.2e6)]
band = f1[f1 >= 100.0]
z_leaky = model(leaky_truth, band) * (1 + 0.01 * rng.standard_normal(band.size))
p_cut, se_cut, cov_cut, rms_cut = fit(band, z_leaky)
phase_extrapolated = np.degrees(np.angle(model(p_cut, np.array([1.0]))[0]))
phase_true = np.degrees(np.angle(model(leaky_truth, np.array([1.0]))[0]))
print(f'fit from 100 Hz up: rms residual {100 * rms_cut:.2f} %, extrapolated phase at 1 Hz {phase_extrapolated:.1f} degrees')
print(f'phase the instrument would have read at 1 Hz: {phase_true:.1f} degrees')
assert phase_extrapolated < -75 < phase_true and abs(phase_true + 70.5) < 0.5
# TASK 4: the extrapolation passes the -75 degree test and the film fails it. Write the rule that
#         prevents this, in one sentence, for the build log.

# %% [markdown]
# ## 6. What no band can fix
#
# Split `R_s` into two resistors in series, contacts and film. The spectrum depends only on their
# sum, at every frequency, so the Jacobian loses a rank and no amount of data separates them.

# %%
def residual_two_resistors(p, freq=freq_full, z=spectra['film_1'][1]):
    r = (model([p[0] + p[1], p[2], p[3]], freq) - z) / np.abs(z)
    return np.concatenate([r.real, r.imag])


start = np.array([2.0, p1[0] - 2.0, p1[1], p1[2]])
jac = np.array([(residual_two_resistors(start + step) - residual_two_resistors(start - step)) / 2e-6
                for step in 1e-6 * np.eye(4)]).T
rank = np.linalg.matrix_rank(jac, tol=1e-6)
print('parameters: 4; rank of the Jacobian:', rank)
assert rank == 3

# %% [markdown]
# **Wet film or leaky film?** The film left in room air has a phase of -72 degrees at 1 Hz. A leak
# across a dry film also pulls the phase up. The two explanations predict different spectra, and
# here the band is wide enough to choose.

# %%
fa, za = spectra['film_left_in_room_air']
p_wet, se_wet, cov_wet, rms_wet = fit(fa, za)


def residual_dry_leak(p):
    r = (model([p[0], p[1], 0.90, p[2]], fa) - za) / np.abs(za)
    return np.concatenate([r.real, r.imag])


out = least_squares(residual_dry_leak, [9.0, -6.3, 6.0], x_scale=(1.0, 0.1, 0.1))
rms_leak = np.sqrt(2 * out.cost / (2 * fa.size - 3))
print(f'wet film (alpha free, no leak): rms residual {100 * rms_wet:.2f} %')
print(f'dry film with a leak (alpha fixed at 0.90): rms residual {100 * rms_leak:.1f} %, leak {10 ** out.x[2] / 1e3:.0f} kohm')
assert rms_leak > 5 * rms_wet
# TASK 5: which explanation do the data support? Name the independent measurement that separates
#         contacts from film, and the one that would confirm water in the film.

# %% [markdown]
# ## ODK application · What a fit can identify
#
# Complete the synthetic impedance tasks above. The ODK course route uses documented exported
# readings; it does not require access to impedance spectra or internal electrode parameters. **Hand
# in:** the existing fit results and one example of a claim an ODK output alone cannot establish.
# Apply that distinction to [O2](../../odk-track.md#o2).
