"""Two figures for each of the eleven lab pages, two for the ODK data guide and one for the benchmark card.

Run from the repository root:

    python3 tools/figures/labs_gallery.py            # everything
    python3 tools/figures/labs_gallery.py lab07 odk_data benchmark   # only the groups named

Every lab figure is drawn from the lab's own code. Each `tools/labs/labNN_*.py` is run unchanged and
the figure reads the variables and functions it leaves behind, so a plot here shows what the notebook
computes. All of it is synthetic or computed from design values; nothing is a measurement. The ODK
figures read the shipped synthetic example through `tools/odk/inspect_recording.py`. The benchmark
example writes its own invented trials to docs/assets/data/learning/ before plotting them.
"""
import contextlib
import io
import itertools
import json
import os
import runpy
import sys

import numpy as np
import pandas as pd
from style import figure, save, plt, ROOT, DATA, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

LABS = ROOT / 'tools' / 'labs'
LEARNING = DATA / 'learning'
DASH = (0, (5, 3))
SMALL = 10.5                                        # annotation size used across the course figures
SUPERSCRIPT = str.maketrans('-0123456789', '⁻⁰¹²³⁴⁵⁶⁷⁸⁹')


def run_lab(name):
    """Run a lab script as it stands and return its namespace. Its own plots are discarded."""
    here = os.getcwd()
    os.chdir(ROOT)                                  # the labs find the data folder from the working directory
    try:
        with contextlib.redirect_stdout(io.StringIO()):
            ns = runpy.run_path(str(LABS / f'{name}.py'))
    finally:
        os.chdir(here)
    plt.close('all')
    return ns


def sci(value, digits=1):
    """3.5e-2 -> '3.5 × 10⁻²', in plain characters so the label survives a font fallback."""
    mantissa, exponent = f'{value:.{digits}e}'.split('e')
    return f'{mantissa} × 10{str(int(exponent)).translate(SUPERSCRIPT)}'


def minus(value, digits):
    """A number with a true minus sign."""
    return f'{value:.{digits}f}'.replace('-', '−')


def grid(ax, **kw):
    ax.grid(True, alpha=0.35, **kw)


# ---------------------------------------------------------------- Lab 01
def lab01():
    ns = run_lab('lab01_units_and_measurement')
    rates, capture = ns['rates'], ns['capture']
    order = sorted(rates, key=rates.get, reverse=True)
    assert order[-1] == 'consumed at the electrode' and order[1] == 'delivered by 100 mL/min'
    span = rates[order[0]] / rates[order[-1]], rates[order[2]] / rates[order[-1]]
    assert 7.5 < np.log10(span[0]) < 8.5 and 3.5 < np.log10(span[1]) < 4.5      # 'four to eight orders'
    assert abs(capture - 2e-5) < 1e-6

    fig, ax = figure(size=(10.5, 4.6))
    floor = 1e-11
    for k, name in enumerate(order):
        y = len(order) - 1 - k
        color = ORANGE if name.startswith('consumed') else TEAL
        ax.plot([floor, rates[name]], [y, y], color=color, lw=6, alpha=0.35, solid_capstyle='butt')
        ax.plot(rates[name], y, 'o', color=color, ms=11, mec=BG)
        ax.text(floor * 1.5, y + 0.2, name, color=FG, fontsize=11.5, va='bottom', ha='left')
        ax.text(rates[name] * 2.2, y, f'{sci(rates[name])} mol/s', color=color, fontsize=11.5, va='center', ha='left')
    used, delivered = rates[order[-1]], rates[order[1]]
    ax.annotate('', xy=(delivered, -0.42), xytext=(used, -0.42), arrowprops=dict(arrowstyle='<->', color=MUTED, lw=1.3))
    ax.text(np.sqrt(used * delivered), -0.52, f'the electrode takes {sci(capture, 0)} of what the flow delivers',
            color=MUTED, fontsize=SMALL, ha='center', va='top')
    ax.set(xscale='log', xlim=(floor, 30), ylim=(-0.95, len(order) - 0.35), yticks=[],
           xlabel='oxygen, mol per second (logarithmic scale)',
           title='Oxygen supplied to the film, and oxygen the electrode consumes')
    grid(ax, axis='x')
    save(fig, 'lab01-supply-and-demand', 'Lab 01: four rates of oxygen supply and consumption on one logarithmic axis',
         'Computed from the design values of the reference build for 21 percent oxygen at 25 degrees Celsius. '
         f'Oxygen molecules strike the film surface at {sci(rates[order[0]])} moles per second. A flow of 100 millilitres '
         f'per minute delivers {sci(rates[order[1]])}. Diffusion across 1 millimetre of still gas can supply '
         f'{sci(rates[order[2]])}. The electrode consumes {sci(rates[order[3]])}: about {sci(capture, 0)} of what the flow '
         'delivers, so supply exceeds demand by four to eight orders of magnitude.')

    # Task 5: what each proposed measurement does to the 90 % interval of the predicted current.
    inputs, sens, i_nominal = ns['inputs'], ns['sens'], ns['i_nominal']
    sigma = sens.set_index('input')['sigma_log']

    def interval(**replace):
        s = sigma.copy()
        for sym, new in replace.items():
            s[sym] = new
        total = np.sqrt((s ** 2).sum())
        return i_nominal * np.exp(-1.645 * total), i_nominal * np.exp(1.645 * total)

    assert inputs.loc['S', 'distribution'] == 'lognormal' and inputs.loc['V', 'distribution'] == 'normal'
    cases = [('as filed at stage B0:\nsolubility known to a factor of two', interval(), MUTED),
             ('solubility measured\nto within 20 %', interval(S=np.log(1.2) / 1.96), TEAL),
             ('film volume measured\nto within 2 %', interval(V=0.02 / 1.96), ORANGE)]
    assert abs(cases[0][1][0] - ns['low90']) < 1e-9 and abs(cases[0][1][1] - ns['high90']) < 1e-9
    assert round(cases[1][1][0]) == 18 and round(cases[1][1][1]) == 40          # the lab page: 18 to 40 uA
    assert abs(cases[2][1][0] - cases[0][1][0]) < 0.3 and abs(cases[2][1][1] - cases[0][1][1]) < 0.8
    share = sens.set_index('input')['variance_share_percent']

    fig, ax = figure(size=(10.5, 4.3))
    for k, (label, (lo, hi), color) in enumerate(cases):
        y = len(cases) - 1 - k
        ax.plot([lo, hi], [y, y], color=color, lw=9, solid_capstyle='butt')
        ax.text(lo / 1.04, y, f'{lo:.0f}', color=color, fontsize=12, ha='right', va='center')
        ax.text(hi * 1.04, y, f'{hi:.0f} µA', color=color, fontsize=12, ha='left', va='center')
        ax.text(5.6, y, label, color=FG, fontsize=11.5, ha='left', va='center', linespacing=1.25)
    ax.plot([i_nominal, i_nominal], [-0.45, len(cases) - 0.3], color=FG, lw=1.4)
    ax.text(i_nominal * 1.03, len(cases) - 0.52, f'prediction {i_nominal:.0f} µA', color=FG, fontsize=SMALL, va='center')
    ax.text(5.6, -0.78, f'Share of the variance: solubility {share["S"]:.0f} %, diffusion coefficient {share["D"]:.0f} %, '
            f'film volume {share["V"]:.1f} %.', color=MUTED, fontsize=SMALL, ha='left', va='center')
    ax.set(xscale='log', xlim=(5.3, 80), ylim=(-1.05, len(cases) - 0.3), yticks=[],
           xlabel='predicted oxygen current, 90 % interval (µA)', title='Which measurement is worth making first?')
    ax.set_xticks([10, 20, 30, 50, 80], labels=['10', '20', '30', '50', '80'])
    ax.minorticks_off()
    grid(ax, axis='x')
    save(fig, 'lab01-what-to-measure', 'Lab 01: the 90 percent interval of the predicted current under three states of knowledge',
         'Computed from the design values and assumed ranges of stage B0; a model output, not data. With the solubility '
         f'known only to a factor of two, the 90 percent interval of the predicted current is {cases[0][1][0]:.0f} to '
         f'{cases[0][1][1]:.0f} microamps around {i_nominal:.0f}. Measuring the solubility to within 20 percent narrows it '
         f'to {cases[1][1][0]:.0f} to {cases[1][1][1]:.0f} microamps. Measuring the film volume to within 2 percent leaves it '
         f'at {cases[2][1][0]:.0f} to {cases[2][1][1]:.0f} microamps, because solubility carries {share["S"]:.0f} percent of '
         f'the variance and film volume {share["V"]:.1f} percent.')


# ---------------------------------------------------------------- Lab 02
def lab02():
    ns = run_lab('lab02_transport_and_storage')
    simulate, time_to, factors = ns['simulate'], ns['time_to'], ns['factors']
    bags, k1, k2, hold95 = ns['bags'], ns['k1'], ns['k2'], ns['hold95']

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8))
    for base, color, label in (('sink', TEAL, 'current into the gold\n(amperometry)'),
                               ('blocked', ORANGE, 'concentration at the gold\n(impedance)')):
        t, s = simulate(1.0, 1.0, base)                       # dimensionless: time in units of L²/D
        t90 = time_to(0.9, t, s)
        assert abs(t90 - factors[base]) < 0.003
        ax.plot(t, s, color=color)
        ax.plot([t90, t90], [0, 0.9], color=color, lw=1.2, ls=DASH)
        ax.text(t90 + 0.03, 0.06 if base == 'sink' else 0.3, f'90 % at\n{t90:.2f} L²/D', color=color, fontsize=SMALL,
                va='bottom', ha='left')
        ax.text(*((0.42, 1.02) if base == 'sink' else (1.1, 0.72)), label, color=color, fontsize=SMALL,
                va='bottom' if base == 'sink' else 'top', ha='left')
    ax.axhline(0.9, color=MUTED, lw=1.0, ls=DASH)
    ax.set(xlim=(0, 2.0), ylim=(0, 1.22), xlabel='time after a step in the gas, in units of L²/D',
           ylabel='signal (final value = 1)', title='Model 1: diffusion through the film')
    grid(ax)

    hours = np.linspace(0, 24, 200)
    for wall, k, color, marker in (('single', k1, TEAL, 'o'), ('double', k2, BLUE, 's')):
        part = bags[bags['wall'] == wall]
        bx.plot(part['hold_h'], 100 * part['recovery'], marker, color=color, ms=6, mec=BG, ls='none')
        bx.plot(hours, 100 * np.exp(-k * hours), color=color, lw=1.8)
        bx.text(24.4, 100 * np.exp(-k * 24), f'{wall} wall\nk = {k:.3f} /h', color=color, fontsize=SMALL, va='center')
    bx.axhline(95, color=MUTED, lw=1.0, ls=DASH)
    bx.plot([hold95, hold95], [60, 95], color=MUTED, lw=1.0, ls=(0, (1, 2)))
    bx.text(hold95 + 0.5, 62, f'single wall keeps\n95 % for {hold95:.1f} h', color=MUTED, fontsize=SMALL, va='bottom')
    bx.set(xlim=(-0.8, 33.5), ylim=(60, 106), xlabel='time in the bag (h)', ylabel='ethanol recovered (%)',
           title='Model 2: loss from a stored sample')
    bx.set_xticks([0, 4, 8, 12, 16, 20, 24])
    grid(bx)
    save(fig, 'lab02-film-and-bag', 'Lab 02: the response of a film to a step, and the decay of ethanol in a storage bag',
         'Two panels. Left, computed by the finite-difference solver of the lab: after a step in the gas, the current '
         f'into a consuming electrode reaches 90 percent of its final value at {factors["sink"]:.2f} times L squared over D, '
         f'and the concentration at a blocked electrode at {factors["blocked"]:.2f} times L squared over D. Right, synthetic '
         'readings generated from invented rate constants: ethanol recovered from a single-wall and a double-wall bag over '
         f'24 hours, with fitted decay rates of {k1:.3f} and {k2:.3f} per hour. The single-wall bag keeps 95 percent for '
         f'{hold95:.1f} hours.')

    # Task 3: a stirred volume ahead of the film hides the thin films first.
    slope_with_inlet, thickness = ns['slope_with_inlet'], ns['THICKNESS'] * 1e6
    shown = {tau: slope_with_inlet(tau) for tau in (0.0, 0.3, 1.0, 3.0)}
    for tau, expected in ((0.0, 2.00), (0.3, 1.92), (1.0, 1.70), (3.0, 1.28)):          # the table on the lab page
        assert abs(shown[tau][0] - expected) < 0.006, (tau, shown[tau][0])
    taus = np.array([0.0, 0.15, 0.3, 0.45, 0.6, 0.8, 1.0, 1.5, 2.0, 2.5, 3.0])
    slopes = np.array([shown[t][0] if t in shown else slope_with_inlet(t)[0] for t in taus])
    largest = float(np.interp(-1.8, -slopes, taus))                                      # where the slope leaves 1.8
    assert 0.6 < largest < 0.7, largest

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8))
    for (tau, (slope, t90)), color in zip(shown.items(), (TEAL, BLUE, PURPLE, ORANGE)):
        ax.loglog(thickness, t90, 'o-', color=color, ms=6, mec=BG, lw=2)
        ax.text(thickness[0] / 1.07, t90[0], 'ideal step' if tau == 0 else f'τ = {tau:g} s', color=color, fontsize=SMALL,
                ha='right', va='center')
    ax.set(xlim=(15, 165), ylim=(1.6, 110), xlabel='film thickness (µm)', ylabel='time to 90 % (s)',
           title='The thin films are hidden first')
    ax.set_xticks(thickness, labels=[f'{v:.0f}' for v in thickness])
    ax.set_yticks([2, 5, 10, 20, 50, 100], labels=['2', '5', '10', '20', '50', '100'])
    ax.minorticks_off()
    grid(ax)
    bx.axhspan(1.8, 2.2, color=TEAL, alpha=0.13, lw=0)
    bx.text(2.95, 2.17, 'stage B2 passes a slope of 1.8 to 2.2', color=TEAL, fontsize=SMALL, ha='right', va='top')
    bx.plot(taus, slopes, color=FG, lw=2)
    for (tau, (slope, _)), color in zip(shown.items(), (TEAL, BLUE, PURPLE, ORANGE)):
        bx.plot(tau, slope, 'o', color=color, ms=9, mec=BG)
        bx.text(tau + 0.08, slope + 0.03, f'{slope:.2f}', color=color, fontsize=SMALL, ha='left', va='bottom')
    bx.plot([largest, largest], [1.1, 1.8], color=MUTED, lw=1.0, ls=(0, (1, 2)))
    bx.text(largest + 0.07, 1.14, 'leaves the band\nbetween 0.6 and 0.7 s', color=MUTED, fontsize=SMALL, va='bottom')
    bx.set(xlim=(-0.1, 3.4), ylim=(1.1, 2.3), xlabel='time constant τ of the volume ahead of the film (s)',
           ylabel='slope of log time against log thickness', title='A sound film fails the slope test')
    grid(bx)
    save(fig, 'lab02-inlet-hides-slope', 'Lab 02: a slow inlet lowers the slope of response time against film thickness',
         'Two panels computed by the finite-difference solver of the lab for films of 27, 54, 81 and 135 micrometres read '
         'by impedance. Left: time to 90 percent against thickness on logarithmic axes. With an ideal step the points lie '
         'on a line of slope 2. When the gas side rises with a time constant of 0.3, 1 or 3 seconds, the thin films appear '
         f'slower: the 27 micrometre film takes {shown[3.0][1][0]:.1f} seconds instead of {shown[0.0][1][0]:.1f} behind a '
         f'3 second volume. Right: the fitted slope falls from {shown[0.0][0]:.2f} to {shown[0.3][0]:.2f}, {shown[1.0][0]:.2f} '
         f'and {shown[3.0][0]:.2f}, and leaves the band of 1.8 to 2.2 that stage B2 accepts between 0.6 and 0.7 seconds.')


# ---------------------------------------------------------------- Lab 03
FILM_STYLE = {'film_1': ('film 1', TEAL), 'film_2': ('film 2', TEAL), 'film_3': ('film 3', TEAL),
              'film_left_in_room_air': ('left in room air', ORANGE), 'film_dewetted': ('dewetted', RED)}


def lab03():
    ns = run_lab('lab03_impedance_and_identifiability')
    spectra, model, results = ns['spectra'], ns['model'], ns['results']
    verdict, top = ns['verdict'].set_index('film'), ns['top'].set_index('film')
    r_contact, r_pred, p1 = ns['r_contact'], ns['R_FILM_PREDICTED'], ns['p1']
    assert list(spectra) == list(FILM_STYLE)

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    for name, (f, z) in spectra.items():
        label, color = FILM_STYLE[name]
        ax.loglog(f, np.abs(z), color=color, lw=1.8, alpha=0.9)
        bx.semilogx(f, np.degrees(np.angle(z)), color=color, lw=1.8, alpha=0.9)
    ax.axhline(p1[0], color=FG, lw=1.2, ls=DASH)
    ax.text(1.3, p1[0] * 1.25, f'fitted series resistance of film 1: {p1[0]:.1f} Ω', color=FG, fontsize=SMALL, va='bottom')
    z_top = top.loc['film_1', 'abs_z_at_100khz']
    ax.annotate(f'still {z_top:.1f} Ω at 100 kHz: no point\non the curve is the resistance', xy=(1e5, z_top),
                xytext=(1.5, 75), color=MUTED, fontsize=SMALL, ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0, shrinkA=6))
    ax.text(1.6, 9e3, 'films 1 to 3', color=TEAL, fontsize=SMALL, ha='left', va='top')
    ax.text(30, 1.9e5, 'dewetted', color=RED, fontsize=SMALL, ha='left', va='bottom')
    ax.annotate('left in room air', xy=(3e4, 110), xytext=(2.5e3, 1.2e4), color=ORANGE, fontsize=SMALL, ha='left',
                va='bottom', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.0))
    ax.set(xlim=(1, 1e5), ylim=(5, 3e6), xlabel='frequency (Hz)', ylabel='|Z| (Ω)', title='Magnitude: five films')
    grid(ax)
    bx.axhline(-75, color=FG, lw=1.2, ls=DASH)
    bx.text(1.3, -74.3, 'stage B2 passes a phase below −75° at 1 Hz', color=FG, fontsize=SMALL, va='bottom')
    phase_1hz = {name: float(np.degrees(np.angle(z[np.argmin(f)]))) for name, (f, z) in spectra.items()}
    bx.text(1.3, phase_1hz['film_left_in_room_air'] + 2.2, 'left in room air', color=ORANGE, fontsize=SMALL, va='bottom')
    bx.text(40, phase_1hz['film_dewetted'] + 0.4, 'dewetted', color=RED, fontsize=SMALL, va='bottom')
    bx.text(1.3, -84.6, 'films 1 to 3', color=TEAL, fontsize=SMALL, va='top')
    bx.set(xlim=(1, 1e5), ylim=(-90, -35), xlabel='frequency (Hz)', ylabel='phase (degrees)', title='Phase')
    grid(bx)
    save(fig, 'lab03-five-spectra', 'Lab 03: magnitude and phase of five synthetic film spectra from 1 hertz to 100 kilohertz',
         'Synthetic data. Left: impedance magnitude against frequency on logarithmic axes for five films. All fall with '
         f'frequency and none has levelled off at 100 kilohertz, where film 1 still reads {z_top:.1f} ohms against a fitted '
         f'series resistance of {p1[0]:.1f} ohms. The dewetted film lies above the others. Right: phase against frequency. '
         'Films 1 to 3 and the dewetted film stay below minus 75 degrees at 1 hertz; the film left in room air sits at '
         f'{phase_1hz["film_left_in_room_air"]:.0f} degrees. Every phase rises toward minus 45 degrees at the top of the band.')

    # Tasks 2 and 4: the two checks of stage B2, the shortcut, and a band that starts too high.
    lo, hi = 0.85 * r_pred, 1.15 * r_pred
    shortcut = {name: top.loc[name, 'abs_z_at_100khz'] - r_contact for name in ('film_1', 'film_2', 'film_3')}
    high = [100 * (v / r_pred - 1) for v in shortcut.values()]
    assert verdict['pass'].tolist() == [True, True, True, False, False]
    assert all(v > hi for v in shortcut.values()) and 55 < min(high) < 62 and 90 < max(high) < 97   # page: 59 to 94 %
    leaky, p_cut, band, z_leaky = ns['leaky_truth'], ns['p_cut'], ns['band'], ns['z_leaky']
    ext, true = ns['phase_extrapolated'], ns['phase_true']

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9))
    ax.add_patch(plt.Rectangle((lo, -90), hi - lo, 15, facecolor=TEAL, alpha=0.14, edgecolor='none'))
    ax.axhline(-75, color=MUTED, lw=1.0, ls=DASH)
    ax.text((lo + hi) / 2, -88.6, 'pass', color=TEAL, fontsize=12, ha='center', va='bottom', fontweight='bold')
    for name, row in verdict.iterrows():
        label, color = FILM_STYLE[name]
        ax.plot(row['r_film_ohm'], row['phase_1hz_deg'], 'o', color=color, ms=10, mec=BG)
    for name, r in shortcut.items():
        ax.plot(r, verdict.loc[name, 'phase_1hz_deg'], 'o', mfc='none', mec=MUTED, ms=10, mew=1.6)
    ax.annotate('', xy=(min(shortcut.values()) - 0.5, -81.4), xytext=(hi + 0.2, -81.4),
                arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.2))
    ax.text(14.2, -84.0, f'|Z| at 100 kHz in place of the fit:\nthe good films read {min(high):.0f} to {max(high):.0f} % high',
            color=MUTED, fontsize=SMALL, ha='left', va='top')
    ax.text(lo - 0.4, -80.2, 'films\n1 to 3', color=TEAL, fontsize=SMALL, ha='right', va='center')
    row = verdict.loc['film_left_in_room_air']
    ax.text(row['r_film_ohm'] + 0.7, row['phase_1hz_deg'], f'left in room air: {minus(row["deviation_percent"], 0)} %,\nfails both checks',
            color=ORANGE, fontsize=SMALL, va='center')
    row = verdict.loc['film_dewetted']
    ax.text(row['r_film_ohm'], row['phase_1hz_deg'] + 1.0, f'dewetted:\n{row["r_film_ohm"]:.1f} Ω', color=RED, fontsize=SMALL,
            ha='center', va='bottom')
    ax.text(25.6, -74.6, 'phase limit −75°', color=MUTED, fontsize=SMALL, ha='right', va='bottom')
    ax.set(xlim=(4, 26), ylim=(-90, -66), xlabel='film resistance: fitted value minus contacts (Ω)',
           ylabel='phase at 1 Hz (degrees)', title='Which films pass')
    grid(ax)

    f_all = np.logspace(0, 5, 200)
    bx.semilogx(f_all, np.degrees(np.angle(model(leaky, f_all))), color=RED, lw=2.2)
    bx.semilogx(f_all[f_all <= 100], np.degrees(np.angle(model(p_cut, f_all[f_all <= 100]))), color=TEAL, lw=2, ls=DASH)
    bx.semilogx(band, np.degrees(np.angle(z_leaky)), 'o', color=FG, ms=5, mec=BG)
    bx.axhline(-75, color=MUTED, lw=1.0, ls=DASH)
    bx.axvspan(100, 1e5, color=TEAL, alpha=0.08, lw=0)
    bx.text(3e3, -88.2, 'measured band', color=TEAL, fontsize=SMALL, ha='center', va='bottom')
    bx.plot(1, true, 'o', color=RED, ms=9, mec=BG, clip_on=False, zorder=5)
    bx.plot(1, ext, 'o', color=TEAL, ms=9, mec=BG, clip_on=False, zorder=5)
    bx.text(1.5, true + 1.0, f'film with a 2.2 MΩ leak:\n{minus(true, 1)}° at 1 Hz, fails', color=RED, fontsize=SMALL, va='bottom')
    bx.text(1.5, ext - 1.2, f'fit from 100 Hz up, extended:\n{minus(ext, 0)}° at 1 Hz, "passes"', color=TEAL, fontsize=SMALL, va='top')
    bx.set(xlim=(1, 1e5), ylim=(-90, -35), xlabel='frequency (Hz)', ylabel='phase (degrees)',
           title='A check at 1 Hz needs a point at 1 Hz')
    grid(bx)
    save(fig, 'lab03-pass-or-fail', 'Lab 03: which films pass the two checks of stage B2, and how a cut band hides a leak',
         'Synthetic data. Left: each film plotted by its film resistance, the fitted series resistance minus 2.0 ohms of '
         'contacts, and its phase at 1 hertz. The pass region is within 15 percent of 9.0 ohms and below minus 75 degrees. '
         'Films 1 to 3 lie inside it. The film left in room air is 21 percent low at minus 72 degrees and fails both checks. '
         f'The dewetted film, at {verdict.loc["film_dewetted", "r_film_ohm"]:.1f} ohms, fails on resistance alone. Open '
         f'circles show the three good films if the magnitude at 100 kilohertz replaces the fit: they read {min(high):.0f} to '
         f'{max(high):.0f} percent high and all fail. Right: phase against frequency for a simulated film with a 2.2 megohm '
         'leak. Measured only from 100 hertz upward, a fit without a leak matches every point and extrapolates to '
         f'{ext:.0f} degrees at 1 hertz, a pass; the film itself reads {true:.1f} degrees there and fails.')


# ---------------------------------------------------------------- Lab 04
def lab04():
    from scipy import stats
    ns = run_lab('lab04_calibration_and_uncertainty')
    blanks, mean_b, s_b, y_c, slope = ns['blanks'], ns['mean_b'], ns['s_b'], ns['y_c'], ns['slope']
    c_d, s_low, s_high, trend, n_b = ns['c_d'], ns['s_low'], ns['s_high'], ns['trend'], ns['n_b']

    n = np.arange(5, 121)
    nu = n - 1
    limit = 2 * stats.t.ppf(0.95, nu) * s_b * np.sqrt(1 + 1 / n) / slope       # the lab's c_D for n blanks of this scatter
    lower, upper = limit * np.sqrt(nu / stats.chi2.ppf(0.95, nu)), limit * np.sqrt(nu / stats.chi2.ppf(0.05, nu))
    at = int(np.where(n == n_b)[0][0])
    assert abs(limit[at] - c_d) < 1e-12 and abs(lower[at] - c_d * s_low / s_b) < 1e-12
    assert abs(upper[at] - c_d * s_high / s_b) < 1e-12
    enough = int(n[np.argmax(upper / limit <= 1.2)])                            # blanks that bring the upper end within 20 %
    assert 45 <= enough <= 55, enough                                           # the lab page: about fifty

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8))
    ax.axhspan(mean_b - s_b, mean_b + s_b, color=MUTED, alpha=0.12, lw=0)
    ax.axhline(mean_b, color=MUTED, lw=1.2)
    ax.axhline(y_c, color=RED, lw=1.4, ls=DASH)
    ax.plot(blanks['run'], blanks['net'], 'o', color=FG, ms=7, mec=BG)
    ax.text(blanks['run'].max() + 0.6, y_c + 0.004, f'critical value {y_c:.3f} µA', color=RED, fontsize=SMALL, ha='right', va='bottom')
    ax.text(blanks['run'].min() - 0.4, -0.118, f'standard deviation {s_b:.3f} µA (band)\nno trend with run order, p = {trend.pvalue:.2f}',
            color=MUTED, fontsize=SMALL, va='bottom', ha='left')
    above = int((blanks['net'] > y_c).sum())
    ax.set(xlim=(blanks['run'].min() - 1, blanks['run'].max() + 1), ylim=(-0.125, 0.125), xlabel='run order on day 1',
           ylabel='blank: sample minus its own zero (µA)', title='Twenty blanks decide the limit')
    grid(ax)
    bx.fill_between(n, lower, upper, color=TEAL, alpha=0.22, lw=0)
    bx.plot(n, limit, color=TEAL)
    bx.plot([n_b, n_b], [lower[at], upper[at]], color=FG, lw=1.6)
    bx.plot(n_b, c_d, 'o', color=FG, ms=8, mec=BG)
    bx.text(n_b + 3, upper[at] + 0.003, f'20 blanks: {c_d:.2f} %,\nbetween {lower[at]:.2f} and {upper[at]:.2f} %', color=FG,
            fontsize=SMALL, va='bottom', ha='left')
    k = int(np.where(n == enough)[0][0])
    bx.plot([enough, enough], [0.06, upper[k]], color=MUTED, lw=1.0, ls=(0, (1, 2)))
    bx.text(enough + 2, 0.066, f'{enough} blanks: upper end\nwithin 20 %', color=MUTED, fontsize=SMALL, va='bottom', ha='left')
    bx.text(118, limit[-1] - 0.012, 'detection limit\nwith 90 % interval', color=TEAL, fontsize=SMALL, ha='right', va='top')
    bx.set(xlim=(5, 120), ylim=(0.06, 0.26), xlabel='number of blanks', ylabel='detection limit (% oxygen)',
           title='How well twenty blanks fix it')
    bx.set_yticks([0.10, 0.15, 0.20, 0.25])
    grid(bx)
    save(fig, 'lab04-blanks-and-limit', 'Lab 04: twenty day-1 blanks, and how the number of blanks fixes the detection limit',
         'Left, synthetic data: the net reading of twenty blanks against run order on day 1. They scatter about zero with a '
         f'standard deviation of {s_b:.3f} microamps and no trend; {above} of the twenty lies above the critical value of '
         f'{y_c:.3f} microamps. '
         'Right, computed from that scatter and the calibration slope: the detection limit against the number of blanks, '
         f'with the 90 percent interval that follows from the chi-squared uncertainty of a standard deviation. Twenty blanks '
         f'give {c_d:.2f} percent oxygen, between {lower[at]:.2f} and {upper[at]:.2f}. About {enough} blanks are needed to '
         'bring the upper end within 20 percent of the estimate.')

    # Tasks 5 and 6: where the uncertainty of a reported value comes from, and what a count can prove.
    table = ns['table']
    terms = ['repeatability', 'calibration line', 'standards', 'day to day']
    colors = {'repeatability': BLUE, 'calibration line': PURPLE, 'standards': TEAL, 'day to day': ORANGE}
    assert abs(table['at 10 %']['combined'] - 0.39) < 0.005 and abs(table['at 1 %']['combined'] - 0.060) < 0.001
    binom = stats.binom
    weak, sound = ns['weak'], 1 - ns['fail_by_chance']['fewer than 17 of 20 detected']
    plan = next((m, k) for m in range(20, 80) for k in range(m, 0, -1)
                if binom.sf(k - 1, m, 0.95) >= 0.95 and binom.sf(k - 1, m, 0.80) <= 0.10)
    assert plan == (38, 34), plan                                               # the lab page: 38 readings, pass mark 34
    p = np.linspace(0.5, 1.0, 251)

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8), gridspec_kw={'width_ratios': [1.15, 1]})
    for row, col in enumerate(('at 1 %', 'at 10 %')):
        share = 100 * table[col][terms] ** 2 / table[col]['combined'] ** 2
        left = 0.0
        for term in terms:
            ax.barh(row, share[term], left=left, height=0.5, color=colors[term], alpha=0.85, edgecolor=BG, linewidth=1.2)
            if share[term] > 9:
                ax.text(left + share[term] / 2, row, f'{share[term]:.0f} %', color=BG, fontsize=SMALL, ha='center',
                        va='center', fontweight='bold')
            left += share[term]
        expanded = 2 * table[col]['combined']
        ax.text(0, row + 0.33, f'reading near {col[3:]} oxygen: U = {expanded:.{1 if expanded > 0.5 else 2}f} % oxygen (k = 2)',
                color=FG, fontsize=11, ha='left', va='bottom')
    for x, term in zip((0.5, 25.5, 55.5, 77), terms):
        ax.text(x, -0.62, '■ ' + term, color=colors[term], fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(0, 100), ylim=(-0.85, 1.75), yticks=[], xlabel='share of the combined variance (%)',
           title='What limits a reported value')
    grid(ax, axis='x')
    bx.plot(p, binom.sf(16, 20, p), color=ORANGE, label='at least 17 of 20')
    bx.plot(p, binom.sf(plan[1] - 1, plan[0], p), color=TEAL, label=f'at least {plan[1]} of {plan[0]}')
    bx.plot([0.80, 0.95], [weak, sound], 'o', color=ORANGE, ms=8, mec=BG)
    bx.text(0.79, weak + 0.02, f'detects 80 %:\npasses {weak:.2f}', color=ORANGE, fontsize=SMALL, ha='right', va='bottom')
    bx.text(0.895, 0.955, f'detects 95 %:\npasses {sound:.2f}', color=ORANGE, fontsize=SMALL, ha='right', va='center')
    bx.text(0.865, 0.3, f'{plan[1]} of {plan[0]}', color=TEAL, fontsize=SMALL, ha='left', va='center')
    bx.text(0.69, 0.14, '17 of 20', color=ORANGE, fontsize=SMALL, ha='right', va='center')
    bx.set(xlim=(0.5, 1.0), ylim=(0, 1.04), xlabel='true chance of detecting the low-level standard',
           ylabel='chance of passing the count', title='What a count can prove')
    grid(bx)
    save(fig, 'lab04-budget-and-count', 'Lab 04: uncertainty budgets at two oxygen levels, and the sharpness of a counting test',
         'Left, from the synthetic record of stage B7: the share of the combined variance from repeatability, the '
         'calibration line, the standards and the day-to-day change of sensitivity, for one reading near 1 percent and one '
         f'near 10 percent oxygen. Near 10 percent the day-to-day term carries '
         f'{100 * table["at 10 %"]["day to day"] ** 2 / table["at 10 %"]["combined"] ** 2:.0f} percent and the expanded '
         f'uncertainty is {2 * table["at 10 %"]["combined"]:.1f} percent oxygen. Near 1 percent the four terms are '
         f'comparable and it is {2 * table["at 1 %"]["combined"]:.2f}. Right, binomial probabilities: the chance of passing '
         f'"at least 17 of 20 detected" against the true detection rate. A sound instrument at 95 percent passes with '
         f'probability {sound:.2f}; one that detects only 80 percent still passes with probability {weak:.2f}. A test of '
         f'{plan[1]} of {plan[0]} separates the two.')


# ---------------------------------------------------------------- Lab 05
def lab05():
    ns = run_lab('lab05_array_design')
    estimates, c_true, sd, cov_c, corr, sd_sum = (ns[k] for k in ('estimates', 'c_true', 'sd', 'cov_c', 'corr', 'sd_sum'))
    assert abs(sd[0] - 321) < 2 and abs(sd[1] - 171) < 2 and abs(corr[0, 1] + 0.96) < 0.005 and abs(sd_sum - 166) < 2
    points = estimates[:2000, :2] * 1000                                   # ppm of ethanol and of acetone
    truth = c_true[:2] * 1000
    values, vectors = np.linalg.eigh(cov_c[:2, :2] * 1e6)
    angle = np.linspace(0, 2 * np.pi, 200)
    ring = truth[:, None] + vectors @ (np.sqrt(5.99 * values)[:, None] * np.array([np.cos(angle), np.sin(angle)]))

    fig, ax = figure(size=(10.5, 5.6))
    ax.plot(points[:, 0], points[:, 1], '.', color=BLUE, ms=3, alpha=0.45)
    ax.plot(ring[0], ring[1], color=FG, lw=1.3)
    ax.plot(*truth, '+', color=ORANGE, ms=16, mew=2.5)
    ax.text(truth[0] + 45, truth[1] + 40, 'the mixture delivered:\n2000 ppm ethanol,\n1000 ppm acetone', color=ORANGE,
            fontsize=SMALL, ha='left', va='bottom')
    y0, x0 = 380, 880
    ax.plot([truth[0] - sd[0], truth[0] + sd[0]], [y0, y0], color=TEAL, lw=4, solid_capstyle='butt')
    ax.text(truth[0], y0 + 25, f'ethanol ± {sd[0]:.0f} ppm', color=TEAL, fontsize=SMALL, ha='center', va='bottom')
    ax.plot([x0, x0], [truth[1] - sd[1], truth[1] + sd[1]], color=TEAL, lw=4, solid_capstyle='butt')
    ax.text(x0 + 25, truth[1], f'acetone\n± {sd[1]:.0f} ppm', color=TEAL, fontsize=SMALL, ha='left', va='center')
    ax.text(3160, 1640, f'the two errors correlate at {minus(corr[0, 1], 2)}:\nthe array trades one vapour for the other',
            color=FG, fontsize=SMALL, ha='right', va='top')
    ax.text(3160, 1440, f'their sum is known to ± {sd_sum:.0f} ppm,\nbetter than either alone', color=MUTED, fontsize=SMALL,
            ha='right', va='top')
    edge = truth - np.sign(vectors[1, 0]) * vectors[:, 0] * np.sqrt(5.99 * values[0])       # lower side of the ellipse
    ax.annotate('ellipse: 95 % of estimates', xy=edge, xytext=(1120, 640), color=FG, fontsize=SMALL, ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.set(xlim=(820, 3200), ylim=(330, 1680), aspect='equal', xlabel='estimated ethanol (ppm)',
           ylabel='estimated acetone (ppm)', title='One mixture, unmixed 2000 times with fresh noise')
    grid(ax)
    save(fig, 'lab05-error-cloud', 'Lab 05: estimates of ethanol and acetone from the four-element array form a thin diagonal streak',
         'Synthetic data from the design response matrix with 0.06 percent of noise on each element. Two thousand noisy '
         'readings of one mixture, 2000 parts per million of ethanol with 1000 of acetone, are unmixed one by one. The '
         f'estimates scatter by {sd[0]:.0f} parts per million in ethanol and {sd[1]:.0f} in acetone, along a thin diagonal '
         f'streak: the two errors correlate at {corr[0, 1]:.2f}, so an estimate high in ethanol is low in acetone. The sum of '
         f'the two is known to {sd_sum:.0f} parts per million, better than either alone.')

    # Task 3: the diverse element E4 differs from E1 only by when it is read.
    read_times, sd_ethanol, e4_fill, best, ok = (ns[k] for k in ('read_times', 'sd_ethanol', 'e4_fill', 'best', 'ok'))
    at30 = float(sd_ethanol[read_times == 30][0])
    late = float(sd_ethanol[read_times == 120][0])
    early = float(sd_ethanol[read_times == 10][0])
    assert (ok.min(), ok.max(), best) == (18, 80, 38) and abs(sd_ethanol.min() - 309) < 1.5      # the lab page

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8))
    for j, (name, color) in enumerate(zip(ns['VAPOURS'], (TEAL, ORANGE, BLUE))):
        ax.plot(read_times, e4_fill[:, j], color=color)
    for y, text, color in ((0.36, 'humidity fills it first,', BLUE), (0.26, 'then acetone,', ORANGE), (0.16, 'then ethanol', TEAL)):
        ax.text(280, y, text, color=color, fontsize=SMALL, ha='right', va='center')
    ax.axvline(30, color=FG, lw=1.2, ls=DASH)
    ax.text(28.5, 1.03, 'the build reads at 30 s', color=FG, fontsize=SMALL, ha='right', va='bottom')
    ax.set(xscale='log', xlim=(6, 300), ylim=(0, 1.12), xlabel='read time after the valve opens (s)',
           ylabel='E4 response, fraction of its plateau', title='How far the thick film has filled')
    ax.set_xticks([10, 30, 100, 300], labels=['10', '30', '100', '300'])
    grid(ax)
    bx.axvspan(ok.min(), ok.max(), color=TEAL, alpha=0.13, lw=0)
    bx.axhline(500, color=MUTED, lw=1.0, ls=DASH)
    bx.plot(read_times, sd_ethanol, color=ORANGE)
    bx.plot(30, at30, 'o', color=FG, ms=8, mec=BG)
    bx.text(30, at30 / 1.12, f'30 s: {at30:.0f} ppm', color=FG, fontsize=SMALL, ha='center', va='top')
    bx.text(np.sqrt(ok.min() * ok.max()), 5200, f'under 500 ppm\nfrom {ok.min():.0f} to {ok.max():.0f} s', color=TEAL,
            fontsize=SMALL, ha='center', va='center')
    bx.text(11.5, early, f'10 s: nothing has\nreached the electrode', color=MUTED, fontsize=SMALL, ha='left', va='bottom')
    bx.text(285, 290, 'by 300 s E4 is a\nthird copy of E1', color=MUTED, fontsize=SMALL, ha='right', va='center')
    bx.set(xscale='log', yscale='log', xlim=(6, 300), ylim=(200, 20000), xlabel='read time after the valve opens (s)',
           ylabel='standard deviation of ethanol (ppm)', title='Ethanol error against read time')
    bx.set_xticks([10, 30, 100, 300], labels=['10', '30', '100', '300'])
    bx.set_yticks([300, 1000, 3000, 10000], labels=['300', '1000', '3000', '10 000'])
    bx.minorticks_off()
    grid(bx)
    save(fig, 'lab05-read-time', 'Lab 05: how the read time of the thick film sets the error of the unmixed ethanol',
         'Computed from design values. Left: the response of the thick element E4 as a fraction of its plateau against '
         'the time at which it is read. Humidity fills it first, then acetone, then ethanol; at 30 seconds it has reached '
         f'{e4_fill[read_times == 30][0][2]:.2f}, {e4_fill[read_times == 30][0][1]:.2f} and {e4_fill[read_times == 30][0][0]:.2f} '
         'of plateau for the three. Right: the standard deviation of the ethanol estimate against read time on logarithmic '
         f'axes. It is lowest, {sd_ethanol.min():.0f} parts per million, at {best:.0f} seconds, and {at30:.0f} at the 30 '
         f'seconds the build uses. It stays under 500 from {ok.min():.0f} to {ok.max():.0f} seconds, is {early:.0f} at 10 '
         f'seconds and {late:.0f} at 120 seconds, and rises without limit as the thick film fills and becomes a copy of E1.')


# ---------------------------------------------------------------- Lab 06
def lab06():
    ns = run_lab('lab06_drift_and_validation')
    gain, days, by_day = ns['gain'], ns['days'], ns['by_day']
    ok_random, ok_by_day, ok_ref, ok_live, forward = (ns[k] for k in ('ok_random', 'ok_by_day', 'ok_by_day_ref', 'ok_live', 'forward'))
    held_out = by_day(ok_by_day)
    assert held_out == [96, 100, 33, 68, 67, 63] and round(100 * ok_random.mean()) == 99      # the lab page

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8))
    series = [('E1 and E2, the pair', gain[:, :2].mean(axis=1), TEAL), ('E3', gain[:, 2], BLUE), ('E4', gain[:, 3], ORANGE)]
    for name, values, color in series:
        ax.plot(days, values, 'o-', color=color, ms=7, mec=BG)
    ax.axhline(1.0, color=MUTED, lw=1.0, ls=DASH)
    ax.text(5.1, gain[4, 3] + 0.03, f'E4: up to {gain[:, 3].max():.2f}', color=ORANGE, fontsize=SMALL, ha='right', va='bottom')
    ax.text(4.15, gain[3, 2] - 0.05, f'E3: down to {gain[:, 2].min():.2f}', color=BLUE, fontsize=SMALL, ha='left', va='top')
    ax.text(3.1, gain[2, :2].mean() - 0.06, 'E1 and E2, the pair', color=TEAL, fontsize=SMALL, ha='right', va='top')
    ax.annotate('day 3: the pair falls,\nE3 and E4 rise', xy=(3, gain[2, 3] + 0.03), xytext=(1.9, 1.62), color=MUTED,
                fontsize=SMALL, ha='center', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.set(xlim=(0.7, 6.3), ylim=(0.55, 1.9), xlabel='day', ylabel='gain against day 1, from the reference steps',
           title='The elements drift apart')
    grid(ax)
    bx.bar(days, held_out, width=0.62, color=BLUE, alpha=0.85)
    for d, v in zip(days, held_out):
        bx.text(d, v - 3, f'{v}', color=BG, fontsize=11, ha='center', va='top', fontweight='bold')
    bx.axhline(100 * ok_random.mean(), color=TEAL, lw=1.6, ls=DASH)
    bx.text(6.45, 100 * ok_random.mean() + 1.5, f'random split of the same runs: {100 * ok_random.mean():.0f} %', color=TEAL,
            fontsize=SMALL, ha='right', va='bottom')
    bx.axhline(100 * ok_by_day.mean(), color=ORANGE, lw=1.6, ls=DASH)
    bx.text(6.45, 100 * ok_by_day.mean() + 1.5, f'all held-out days: {100 * ok_by_day.mean():.0f} %', color=ORANGE,
            fontsize=SMALL, ha='right', va='bottom')
    bx.set(xlim=(0.4, 6.6), ylim=(0, 112), xlabel='day held out of training', ylabel='runs classified correctly (%)',
           title='The score on a day not seen')
    bx.set_yticks([0, 20, 40, 60, 80, 100])
    grid(bx, axis='y')
    save(fig, 'lab06-drift-by-day', 'Lab 06: gain of each array element by day, and accuracy on each held-out day',
         'Synthetic data from the six-day record of stage B8. Left: the gain of each element against day 1, measured by '
         f'the daily reference steps. The redundant pair stays between {gain[:, :2].min():.2f} and {gain[:, :2].max():.2f}, '
         f'element E3 ranges from {gain[:, 2].min():.2f} to {gain[:, 2].max():.2f} and element E4 from {gain[:, 3].min():.2f} '
         f'to {gain[:, 3].max():.2f}. Right: the share of runs a nearest-neighbour classifier labels correctly when each '
         f'day in turn is left out of training: {", ".join(str(v) for v in held_out)} percent, {100 * ok_by_day.mean():.0f} '
         f'percent overall. A random five-fold split of the same runs scores {100 * ok_random.mean():.0f} percent.')

    # Tasks 3 and 4: what a reference step restores, and what the classifier says to a stranger.
    rows = [('nothing', 100 * ok_by_day.mean(), 100 * forward['no correction']),
            ('the opening reference step', 100 * ok_live.mean(), 100 * forward['opening reference only']),
            ('both reference steps', 100 * ok_ref.mean(), 100 * forward['both reference steps'])]
    assert [(round(a), round(b)) for _, a, b in rows] == [(71, 46), (94, 91), (96, 92)]         # the lab page
    q, q_u, mu, ring, label, classes = (ns[k] for k in ('q', 'q_u', 'mu', 'ring', 'label', 'CLASSES'))
    refused = ns['results']['with the reference'][2]
    refused_raw = ns['results']['no correction'][2]
    forced = ns['forced']
    assert refused.size == 36 and round(100 * refused.mean()) == 92 and refused_raw.sum() == 0 and (forced == 0).all()

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9), gridspec_kw={'width_ratios': [1, 1.12]})
    for k, (name, lodo, fwd) in enumerate(rows):
        y = len(rows) - 1 - k
        ax.plot([fwd, lodo], [y, y], color=GRID, lw=3)
        ax.plot(lodo, y, 'o', color=TEAL, ms=11, mec=BG)
        ax.plot(fwd, y, 's', color=ORANGE, ms=10, mec=BG)
        ax.text(lodo + 2.5, y, f'{lodo:.0f}', color=TEAL, fontsize=SMALL, ha='left', va='center')
        ax.text(fwd - 2.5, y, f'{fwd:.0f}', color=ORANGE, fontsize=SMALL, ha='right', va='center')
        ax.text(22, y + 0.24, name, color=FG, fontsize=11, ha='left', va='bottom')
    ax.text(22, -0.72, '● leave one day out', color=TEAL, fontsize=SMALL, ha='left', va='center')
    ax.text(22, -0.98, '■ train on days 1 to 3, test on days 4 to 6', color=ORANGE, fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(20, 105), ylim=(-1.2, len(rows) - 0.35), yticks=[], xlabel='runs classified correctly (%)',
           title='Given from the test day')
    grid(ax, axis='x')
    for c, (name, color) in enumerate(zip(classes, (TEAL, ORANGE, BLUE))):
        bx.plot(q[label == c, 0], q[label == c, 1], 'o', color=color, ms=4.5, alpha=0.6, mec='none')
        bx.plot(mu[c, 0] + ring[0], mu[c, 1] + ring[1], color=color, lw=1.4)
    bx.plot(q_u[:, 0], q_u[:, 1], 'x', color=FG, ms=7, mew=1.8)
    top, bottom = ring[1].argmax(), ring[1].argmin()
    for c, color in ((0, TEAL), (1, ORANGE)):
        bx.text(mu[c, 0] + ring[0, top], mu[c, 1] + ring[1, top] + 0.02, classes[c], color=color, fontsize=SMALL,
                ha='center', va='bottom')
    bx.text(mu[2, 0] + ring[0, bottom], mu[2, 1] + ring[1, bottom] - 0.02, classes[2], color=BLUE, fontsize=SMALL,
            ha='center', va='top')
    bx.text(0.025, 0.975, f'× isopropanol, never trained: {int(refused.sum())} of {refused.size} refused\n'
            f'without the correction: {int(refused_raw.sum())} refused, all called ethanol',
            transform=bx.transAxes, color=FG, fontsize=SMALL, ha='left', va='top')
    bx.set(xlabel='E3 over the pair, reference-corrected', ylabel='E4 over the pair, reference-corrected',
           title='A vapour it was never taught')
    bx.set_ylim(top=mu[2, 1] + ring[1].max() + 0.3)
    grid(bx)
    save(fig, 'lab06-unknown-vapour', 'Lab 06: what a daily reference step restores, and how a distance limit refuses an unknown vapour',
         'Synthetic data. Left: accuracy of the same classifier under two tests, by what it was given from the test day. '
         f'With nothing, leaving one day out scores {rows[0][1]:.0f} percent and training on days 1 to 3 then testing on days '
         f'4 to 6 scores {rows[0][2]:.0f}. With the opening reference step the scores are {rows[1][1]:.0f} and '
         f'{rows[1][2]:.0f}; with both reference steps, {rows[2][1]:.0f} and {rows[2][2]:.0f}. Right: every run as two '
         'reference-corrected ratios, with an ellipse around each of the three known classes at the distance limit, here '
         'fitted to all six days. Invented isopropanol runs, marked with crosses, fall outside the ellipses: scored with a '
         f'day held out, the rule refuses {int(refused.sum())} of {refused.size}. Without the reference correction it refuses '
         'none, and a classifier with no limit calls all of them ethanol.')


# ---------------------------------------------------------------- Lab 07
def lab07():
    ns = run_lab('lab07_plume_and_timing')
    conc, y_a, y_b, y_c, t_fast, t = (ns[k] for k in ('conc', 'y_a', 'y_b', 'y_c', 't_fast', 't'))
    lags, cc_raw, cc_rise, lag_raw, lag_rise, true_lag = (ns[k] for k in ('lags', 'cc_raw', 'cc_rise', 'lag_raw', 'lag_rise', 'true_lag'))
    assert abs(lag_rise - 1.04) < 0.006 and abs(lag_raw - 1.05) < 0.006 and true_lag == 1.0      # the lab page
    t0, t1 = 66.0, 86.0
    fast, slow = (t_fast >= t0) & (t_fast < t1), (t >= t0) & (t < t1)

    fig = plt.figure(figsize=(10.5, 5.6), layout='constrained')
    axes = fig.subplot_mosaic([['air', 'xc'], ['log', 'xc']], width_ratios=[1.75, 1])
    ax = axes['air']
    ax.plot(t_fast[fast] - t0, conc[fast, 0], color=BLUE, lw=1.0)
    ax.plot(t_fast[fast] - t0, conc[fast, 1], color=ORANGE, lw=1.0, alpha=0.8)
    top = conc[fast].max()
    ax.text(4.4, 0.97 * top, 'upwind inlet', color=BLUE, fontsize=SMALL, va='top')
    ax.text(7.1, 0.97 * top, '0.40 m downwind', color=ORANGE, fontsize=SMALL, va='top')
    ax.set(xlim=(0, t1 - t0), ylim=(-0.03 * top, 1.05 * top), ylabel='concentration\n(arbitrary units)',
           title='What the air carries, and what the units log')
    ax.tick_params(labelbottom=False)
    grid(ax)
    ax = axes['log']
    for y, color, name in ((y_a, BLUE, 'unit A, upwind'), (y_b, ORANGE, 'unit B, downwind'), (y_c, PURPLE, 'unit C: thicker film, longer tube')):
        ax.plot(t[slow] - t0, y[slow], color=color, lw=1.8)
    peak = max(y_a[slow].max(), y_b[slow].max())
    ax.text(0.2, 1.17 * peak, 'unit A', color=BLUE, fontsize=SMALL, va='top')
    ax.text(2.6, 1.17 * peak, 'unit B', color=ORANGE, fontsize=SMALL, va='top')
    ax.text(5.0, 1.17 * peak, 'unit C: thicker film, longer tube', color=PURPLE, fontsize=SMALL, va='top')
    ax.set(xlim=(0, t1 - t0), ylim=(min(y_a[slow].min(), y_c[slow].min()) - 0.03, 1.2 * peak), xlabel='time (s)',
           ylabel='reading\n(same units)')
    grid(ax)
    ax = axes['xc']
    ax.plot(lags, cc_raw, color=MUTED, lw=1.8)
    ax.plot(lags, cc_rise, color=TEAL, lw=2.4)
    ax.axvline(true_lag, color=FG, lw=1.2, ls=DASH)
    ax.text(true_lag + 0.2, 1.1, f'boom / wind\n= {true_lag:.2f} s', color=FG, fontsize=SMALL, ha='left', va='center')
    ax.text(-2.85, 0.8, 'raw readings:\nbroad peak', color=MUTED, fontsize=SMALL, ha='left', va='center')
    ax.text(2.2, 0.55, f'rising rates:\npeak at {lag_rise:.2f} s', color=TEAL, fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(-3, 5), ylim=(-0.2, 1.25), xlabel='lag of unit B behind unit A (s)', ylabel='cross-correlation',
           title='The second between them')
    grid(ax)
    save(fig, 'lab07-two-units', 'Lab 07: a synthetic plume at two inlets, the readings of three units, and the lag between two of them',
         'Synthetic data from the toy plume of the lab. Top left: twenty seconds of concentration at two inlets 0.40 '
         'metres apart along a 0.40 metre per second wind. Both show the same short whiffs, one second apart. Bottom left: '
         'what three units log from them. Units A and B, built alike, turn the whiffs into slow swells; unit C, with a '
         'thicker film and a longer tube, lags further and reads lower. Right: the cross-correlation of units A and B over '
         f'240 seconds. Raw readings give a broad peak at {lag_raw:.2f} seconds; the rising rates give a narrower one at '
         f'{lag_rise:.2f} seconds, against a true transit time of {true_lag:.2f} second.')

    # Tasks 3 and 4: a mismatched pair misreads the wind; filtering each record with the other unit's response repairs it.
    volumes, sweep, apparent, table = ns['VOLUMES'], ns['sweep'], ns['apparent'], ns['table']
    within = volumes[np.abs(apparent / true_lag - 1) < 0.25]
    assert (within.min(), within.max()) == (0.8, 1.3) or (within.min(), within.max()) == (0.7, 1.3)
    assert [round(v, 2) for v in table['a_c']] == [1.96, 1.94, 1.88]                              # the lab page
    assert [round(v, 2) for v in table['a_c_matched']] == [0.99, 0.99, 0.90]

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.8), gridspec_kw={'width_ratios': [1.15, 1]})
    ax.axhspan(0.75 * true_lag, 1.25 * true_lag, color=TEAL, alpha=0.13, lw=0)
    ax.axhline(true_lag, color=FG, lw=1.2, ls=DASH)
    ax.errorbar(volumes, apparent, yerr=sweep.std(axis=0), color=ORANGE, marker='o', ms=7, mec=BG, capsize=3, lw=2)
    ax.text(0.58, 1.27 * true_lag, 'within 25 % of the true 1.0 s', color=TEAL, fontsize=SMALL, ha='left', va='bottom')
    ax.annotate(f'1.5 µL downwind: {apparent[volumes == 1.5][0]:.2f} s,\nthe wind reads {0.4 / apparent[volumes == 1.5][0]:.2f} m/s',
                xy=(1.5, apparent[volumes == 1.5][0]), xytext=(1.42, 0.52), color=MUTED, fontsize=SMALL, ha='left', va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.set(xlim=(0.5, 2.1), ylim=(0.3, 2.0), xlabel='film on the downwind unit (µL); upwind unit holds 1.0 µL',
           ylabel='lag at the correlation peak (s)', title='A thicker film reads as a slower wind')
    grid(ax)
    bx.axhspan(0.75 * true_lag, 1.25 * true_lag, color=TEAL, alpha=0.13, lw=0)
    bx.axhline(true_lag, color=FG, lw=1.2, ls=DASH)
    stations = table.index.to_numpy()
    for column, color, marker in (('a_b', BLUE, 'o'), ('a_c', ORANGE, 's'), ('a_c_matched', TEAL, 'D')):
        bx.plot(stations, table[column], marker, color=color, ms=10, mec=BG, ls='none')
    bx.text(3.35, table['a_c'].iloc[-1], 'A then C,\nas logged', color=ORANGE, fontsize=SMALL, ha='left', va='center')
    bx.text(3.35, 1.13, 'A then B,\nbuilt alike', color=BLUE, fontsize=SMALL, ha='left', va='center')
    bx.text(3.35, 0.8, 'A then C,\nlags matched', color=TEAL, fontsize=SMALL, ha='left', va='center')
    bx.set(xlim=(0.5, 4.75), ylim=(0.3, 2.3), xlabel='station of the parked robot', ylabel='lag at the correlation peak (s)',
           title='Matching the lags restores it')
    bx.set_xticks([1, 2, 3], labels=['1 m,\non axis', '2 m,\non axis', '3 m,\n0.5 m off'])
    grid(bx)
    save(fig, 'lab07-lag-recovery', 'Lab 07: the apparent lag between two units against film mismatch, and its repair by lag matching',
         'Synthetic data. Left: the lag at the cross-correlation peak against the film volume on the downwind unit, with '
         '1.0 microlitre upwind and equal tubes; mean and spread of four records. The true transit time is 1.0 second. The '
         f'lag rises from {apparent[0]:.2f} seconds at 0.6 microlitres to {apparent[-1]:.2f} at 2.0, and stays within 25 '
         f'percent of the truth only from about {within.min():.1f} to {within.max():.1f} microlitres. Right: lags at the three '
         'parked stations of the stage B9 file. Units A and B, built alike, give '
         f'{", ".join(f"{v:.2f}" for v in table["a_b"])} seconds. Unit A against the slower unit C gives '
         f'{", ".join(f"{v:.2f}" for v in table["a_c"])} seconds as logged, and '
         f'{", ".join(f"{v:.2f}" for v in table["a_c_matched"])} seconds after each record is filtered with the other '
         "unit's fitted response.")


# ---------------------------------------------------------------- Lab 08
def lab08():
    ns = run_lab('lab08_capstone_studio')
    designs, results, verdicts, requirements, unknown = (ns[k] for k in ('designs', 'results', 'verdicts', 'REQUIREMENTS', 'UNKNOWN'))
    names = list(designs)
    assert names == ['reference', 'through the dryer', 'gel film, 6 um', 'warm film, 50 C']
    shown = {'reference': 'reference build', 'through the dryer': 'through the dryer', 'gel film, 6 um': 'gel film, 6 µm',
             'warm film, 50 C': 'warm film, 50 °C'}
    parts = [('film', lambda n: results.loc['film, vapour (s)', n], TEAL),
             ('gas path', lambda n: designs[n].loc['gas_path_time', 'value'], BLUE),
             ('filter', lambda n: designs[n].loc['filter_time', 'value'], PURPLE),
             ('processing', lambda n: designs[n].loc['processing_time', 'value'], ORANGE)]
    limit = float(requirements.loc['R1', 'limit'])

    fig, ax = figure(size=(10.5, 4.4))
    for row, name in enumerate(names):
        y = len(names) - 1 - row
        left = 0.0
        for part, value, color in parts:
            width = float(value(name))
            ax.barh(y, width, left=left, height=0.5, color=color, alpha=0.85, edgecolor=BG, linewidth=1.2)
            left += width
        assert abs(left - results.loc['response time (s)', name]) < 1e-9
        fails = verdicts.loc['R1', name] == 'FAIL'
        ax.text(left + 0.1, y, f'{left:.1f} s' + (': over the limit' if fails else ''), color=RED if fails else FG,
                fontsize=11, ha='left', va='center')
        ax.text(0, y + 0.31, shown[name], color=FG, fontsize=11, ha='left', va='bottom')
    ax.axvline(limit, color=FG, lw=1.4, ls=DASH)
    ax.text(limit + 0.08, len(names) - 0.42, f'requirement: {limit:.0f} s', color=FG, fontsize=SMALL, ha='left', va='center')
    for x, (part, _, color) in zip((0, 1.1, 2.6, 3.7), parts):
        ax.text(x, -0.62, '■ ' + part, color=color, fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(0, 9.2), ylim=(-0.9, len(names) - 0.2), yticks=[], xlabel='time to 90 % of a step at the inlet (s)',
           title='Where the response time goes, design by design')
    grid(ax, axis='x')
    save(fig, 'lab08-response-budget', 'Lab 08: the response-time budget of the reference build and three variants against a 6 second limit',
         'Model output of the budget calculator, not a measurement. Stacked bars of the time to 90 percent of a step for '
         'four designs, split into film, gas path, filter and processing. The reference build sums to '
         f'{results.loc["response time (s)", "reference"]:.1f} seconds. Through the dryer the gas path grows and the total is '
         f'{results.loc["response time (s)", "through the dryer"]:.1f} seconds, over the 6 second requirement. A 6 micrometre '
         f'gel film gives {results.loc["response time (s)", "gel film, 6 um"]:.1f} seconds and a film warmed to 50 degrees '
         f'Celsius {results.loc["response time (s)", "warm film, 50 C"]:.1f} seconds.')

    # Every requirement against every design: a pass, a fail, and how many inputs the verdict still rests on.
    rows = [('R1', 'Response time ≤ 6 s', lambda v: f'{v:.1f} s'),
            ('R2', 'Combined error ≤ 10 %', lambda v: f'{v:.1f} %'),
            ('R3', 'Detection limit at 1 s ≤ 0.5 % oxygen', lambda v: f'{v:.{3 if v < 0.1 else 2}f} %'),
            ('R4', 'Running time ≥ 8 h', lambda v: f'{v:.1f} h'),
            ('R5', 'Current in air ≤ 95 % of the input range', lambda v: f'{100 * v:.0f} %')]
    assert [float(requirements.loc[r, 'limit']) for r, *_ in rows] == [6.0, 10.0, 0.5, 8.0, 0.95]
    open_values = {n: int(designs[n]['source'].str.contains(unknown).sum()) for n in names}
    assert list(open_values.values()) == [1, 1, 2, 4]                                           # the lab page

    fig, ax = figure(size=(11, 5.6))
    ax.set(xlim=(0, 12.6), ylim=(0, 6.5))
    ax.axis('off')
    ax.set_title('Requirements against designs: verdict and margin', pad=10)
    x0, w, gap, h = 4.25, 1.95, 0.12, 0.72
    for c, name in enumerate(names):
        ax.text(x0 + c * (w + gap) + w / 2, 6.05, shown[name].replace(', ', ',\n').replace('through the', 'through\nthe'),
                color=FG, fontsize=11, ha='center', va='center', fontweight='bold', linespacing=1.15)
    for r, (rid, text, fmt) in enumerate(rows):
        y = 4.75 - r * (h + 0.14)
        req = requirements.loc[rid]
        ax.text(0.05, y + h / 2, rid, color=MUTED, fontsize=11, ha='left', va='center', fontweight='bold')
        ax.text(0.55, y + h / 2, text, color=FG, fontsize=SMALL, ha='left', va='center')
        for c, name in enumerate(names):
            value = float(results.loc[req['quantity'], name])
            margin = (req['limit'] - value) / req['limit'] if req['sense'] == '<=' else (value - req['limit']) / req['limit']
            failed = verdicts.loc[rid, name] == 'FAIL'
            assert failed == (margin < 0)
            x = x0 + c * (w + gap)
            ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=RED if failed else TEAL, alpha=0.9 if failed else 0.16,
                                       edgecolor='none'))
            ax.text(x + w / 2, y + h / 2, f'{fmt(value)}\n' + ('FAILS' if failed else f'margin {100 * margin:.0f} %'),
                    color=BG if failed else FG, fontsize=SMALL, ha='center', va='center', linespacing=1.2,
                    fontweight='bold' if failed else 'normal')
    y = 4.75 - len(rows) * (h + 0.14) - 0.1
    ax.plot([0.05, x0 + 4 * (w + gap) - gap], [y + h + 0.12, y + h + 0.12], color=GRID, lw=1.0)
    ax.text(0.55, y + h / 2, 'Inputs still "to confirm by measurement"', color=FG, fontsize=SMALL, ha='left', va='center')
    for c, name in enumerate(names):
        ax.text(x0 + c * (w + gap) + w / 2, y + h / 2, str(open_values[name]), color=ORANGE, fontsize=15, ha='center',
                va='center', fontweight='bold')
    save(fig, 'lab08-verdicts', 'Lab 08: five requirements checked against the reference build and three variants',
         'Model output of the budget calculator, not a measurement. A grid of five requirements against four designs, each '
         'cell giving the computed value and its margin. The reference build passes all five. Through the dryer, the '
         f'response time of {results.loc["response time (s)", "through the dryer"]:.1f} seconds fails the 6 second limit. '
         f'The 6 micrometre gel film is faster and more sensitive but its current in air is '
         f'{100 * results.loc["share of input range used", "gel film, 6 um"]:.0f} percent of the input range and fails. The '
         'warm film passes every check. A last row counts the inputs each verdict still takes on trust: '
         f'{", ".join(str(v) for v in open_values.values())}.')


# ---------------------------------------------------------------- Lab 09
def lab09():
    ns = run_lab('lab09_search_strategies')
    baseline, logs, show, source, reach = (ns[k] for k in ('baseline', 'logs', 'show', 'SOURCE', 'REACH'))
    assert list(baseline.found) == [2, 60, 60] and list(baseline.trials) == [60, 60, 60]          # seed 0 of Task 1
    styles = [('compare-and-turn', MUTED, 1.0, 0.75), ('surge-cast', TEAL, 2.0, 1.0), ('infotaxis-style', ORANGE, 2.0, 1.0)]
    shown = {'compare-and-turn': 'compare-and-turn', 'surge-cast': 'surge–cast', 'infotaxis-style': 'infotaxis-style'}

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.3), gridspec_kw={'width_ratios': [1.75, 1]})
    driven = {}
    for name, color, lw, alpha in styles:
        track = logs[name][:, show, :2]
        driven[name] = float(np.hypot(*np.diff(track, axis=0).T).sum())
        arrived = np.hypot(*(track[-1] - source)) <= reach + 1e-9
        ax.plot(track[:, 0], track[:, 1], color=color, lw=lw, alpha=alpha)
        driven[name] = (driven[name], arrived)
    assert driven['surge-cast'][1] and driven['infotaxis-style'][1] and not driven['compare-and-turn'][1]
    start = logs['surge-cast'][0, show, :2]
    ax.plot(*source, '*', color=FG, ms=17, mec=BG)
    ax.plot(*start, 'o', color=FG, ms=7, mec=BG)
    ax.text(source[0], source[1] - 0.3, 'source', color=FG, fontsize=SMALL, ha='center', va='top')
    ax.text(start[0] + 0.1, start[1] - 0.22, 'start', color=FG, fontsize=SMALL, ha='left', va='top')
    ax.annotate('', xy=(2.6, 2.55), xytext=(0.35, 2.55), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.4))
    ax.text(2.75, 2.55, 'wind, 0.5 m/s', color=MUTED, fontsize=SMALL, ha='left', va='center')
    ax.text(0.3, -1.75, f'surge–cast: {driven["surge-cast"][0]:.1f} m, arrives', color=TEAL, fontsize=SMALL, ha='left', va='center')
    ax.text(0.3, -2.15, f'infotaxis-style: {driven["infotaxis-style"][0]:.1f} m, arrives', color=ORANGE, fontsize=SMALL,
            ha='left', va='center')
    ax.text(0.3, -2.55, f'compare-and-turn: {driven["compare-and-turn"][0]:.0f} m driven, never near', color=MUTED,
            fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(0, ns['XMAX']), ylim=(-ns['YMAX'], ns['YMAX']), aspect='equal', xlabel='x, along the wind (m)',
           ylabel='y, across the wind (m)', title='One trial: the same plume and start for all three')
    grid(ax)
    for row, (name, color, _, _) in enumerate(styles):
        y = len(styles) - 1 - row
        r = baseline.loc[name]
        bx.plot([100 * r.low, 100 * r.high], [y, y], color=color, lw=3, solid_capstyle='butt')
        bx.plot(100 * r.rate, y, 'o', color=color, ms=10, mec=BG)
        bx.text(2, y + 0.36, shown[name], color=FG, fontsize=11, ha='left', va='bottom')
        note = f'{int(r.found)} of {int(r.trials)}' + (f', median path {r.median_path_m:.1f} m' if r.rate > 0.5 else '')
        bx.text(2, y + 0.16, note, color=color, fontsize=SMALL, ha='left', va='bottom')
    bx.set(xlim=(0, 104), ylim=(-0.5, len(styles) - 0.15), yticks=[], xlabel='trials reaching the source (%)',
           title='Sixty trials each')
    bx.text(2, -0.32, 'bars: 95 % Wilson intervals', color=MUTED, fontsize=SMALL, ha='left', va='center')
    grid(bx, axis='x')
    save(fig, 'lab09-three-searchers', 'Lab 09: three search rules in the same synthetic plume, and how often each reaches the source',
         'Synthetic data from a toy puff plume with a first-order sensor of 0.5 second response time, driven at 0.3 metres '
         'per second. Left: the paths of three searchers in one trial, started 7.5 metres downwind of the source in the '
         f'same plume. Surge-cast arrives after {driven["surge-cast"][0]:.1f} metres and the infotaxis-style searcher after '
         f'{driven["infotaxis-style"][0]:.1f}; compare-and-turn drives its whole {driven["compare-and-turn"][0]:.0f} metre '
         'budget without coming near. Right: over sixty trials with one seed, compare-and-turn reaches the source in '
         f'{int(baseline.found.iloc[0])}, surge-cast in {int(baseline.found.iloc[1])} and the infotaxis-style searcher in '
         f'{int(baseline.found.iloc[2])}, with 95 percent Wilson intervals. Median paths are '
         f'{baseline.median_path_m.iloc[1]:.1f} and {baseline.median_path_m.iloc[2]:.1f} metres for the two that arrive.')

    # Tasks 2 and 3: success against the smear, and one failure seen from the robot.
    swept, results, log, failed, threshold = (ns[k] for k in ('swept', 'results', 'log', 'failed', 'THRESHOLD'))
    counts = results.outcome.value_counts()
    assert (swept.rate[swept.smear_m <= 0.5] == 1.0).all() and counts['reached'] == 35                # the lab page
    assert counts['ended upwind of the source'] == 25 and len(counts) == 2
    track = log[:, failed, :]
    wall = int(np.argmax(track[:, 0] <= 0.0))                              # the step at which it meets the upwind wall
    leg = track[:wall + 1]
    assert np.ptp(leg[1:, 1]) < 1e-9                                       # it drove straight upwind and never cast
    beside = leg[np.abs(leg[:, 0] - source[0]).argmin()]
    offset, ratio = abs(beside[1] - source[1]), beside[2] / threshold

    fig = plt.figure(figsize=(10.5, 5.0), layout='constrained')
    axes = fig.subplot_mosaic([['sweep', 'path'], ['sweep', 'reading']], width_ratios=[1, 1.2], height_ratios=[0.62, 1])
    ax = axes['sweep']
    ax.axhline(90, color=MUTED, lw=1.0, ls=DASH)
    for speed, color, marker in zip(ns['SPEEDS'], (TEAL, ORANGE, BLUE), 'osD'):
        g = swept[swept.speed == speed]
        ax.errorbar(g.smear_m, 100 * g.rate, yerr=[100 * (g.rate - g.low), 100 * (g.high - g.rate)], color=color,
                    marker=marker, ms=7, mec=BG, capsize=3, lw=1.6)
    for y, speed, color, marker in zip((22, 14, 6), ns['SPEEDS'], (TEAL, ORANGE, BLUE), '●■◆'):
        ax.text(0.045, y, f'{marker} {speed} m/s', color=color, fontsize=SMALL, ha='left', va='center')
    ax.text(0.045, 86.5, '90 %', color=MUTED, fontsize=SMALL, ha='left', va='top')
    ax.set(xscale='log', xlim=(0.038, 16), ylim=(0, 104), xlabel='smear d = speed × response time (m)',
           ylabel='surge–cast trials reaching the source (%)', title='Success falls with the smear')
    ax.set_xticks([0.1, 1, 10], labels=['0.1', '1', '10'])
    grid(ax)
    ax = axes['path']
    hit = leg[:, 2] > threshold
    ax.plot(leg[:, 0], leg[:, 1], color=MUTED, lw=1.2)
    ax.plot(leg[hit, 0], leg[hit, 1], color=RED, lw=4, solid_capstyle='butt')
    ax.plot(*source, '*', color=FG, ms=15, mec=BG)
    ax.plot(*leg[0, :2], 'o', color=FG, ms=7, mec=BG)
    ax.text(source[0] + 0.25, source[1] + 0.12, 'source', color=FG, fontsize=SMALL, ha='left', va='bottom')
    ax.text(5.0, leg[0, 1] - 0.22, 'detector says "hit"', color=RED, fontsize=SMALL, ha='center', va='top')
    ax.annotate('', xy=(6.3, 0.62), xytext=(8.4, 0.62), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.4))
    ax.text(6.2, 0.62, 'the robot drives upwind', color=MUTED, fontsize=SMALL, ha='right', va='center')
    ax.set(xlim=(0, 9), ylim=(-1.2, 1.0), ylabel='y (m)', title='One failure: 10 s response, 0.3 m/s')
    ax.tick_params(labelbottom=False)
    grid(ax)
    ax = axes['reading']
    ax.plot(leg[:, 0], leg[:, 2], color=ORANGE)
    ax.axhline(threshold, color=FG, lw=1.2, ls=DASH)
    ax.axvline(source[0], color=MUTED, lw=1.0, ls=DASH)
    ax.text(6.9, threshold * 1.2, 'threshold', color=FG, fontsize=SMALL, ha='center', va='bottom')
    ax.annotate(f'beside the source, {offset:.2f} m off:\nstill {ratio:.0f} times the threshold,\nso it never casts',
                xy=(beside[0], beside[2]), xytext=(1.6, 0.085), color=FG, fontsize=SMALL, ha='left', va='top',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.set(yscale='log', xlim=(0, 9), ylim=(0.012, 8), xlabel='x, along the wind (m)', ylabel='reading\n(arbitrary units)')
    ax.set_yticks([0.1, 1], labels=['0.1', '1'])
    ax.minorticks_off()
    grid(ax)
    by_smear = {d: 100 * swept.rate[np.isclose(swept.smear_m, d)].mean() for d in (1.0, 3.0, 6.0)}
    save(fig, 'lab09-smear', 'Lab 09: success of surge-cast against the smear, and one failed trial seen from the robot',
         'Synthetic data. Left: the share of surge-cast trials that reach the source against the smear, speed times '
         'response time, for three speeds, forty trials a point with 95 percent Wilson intervals. With a level threshold '
         f'every trial arrives up to 0.5 metres of smear; {by_smear[1.0]:.0f} percent arrive at 1 metre, about '
         f'{by_smear[3.0]:.0f} percent at 3 metres and about {by_smear[6.0]:.0f} percent at 6 metres. Points from the three '
         'speeds fall on one curve within their intervals. Right: one failed trial with a 10 second response time at 0.3 '
         'metres per second. Above, its path: straight upwind, with every position where the reading is above threshold '
         f'marked. Below, the reading against position: as the robot passes {offset:.2f} metres beside the source the '
         f'reading is still {ratio:.0f} times the threshold, so the rule never casts and the robot runs on to the upwind '
         f'wall. Of sixty such trials {counts["reached"]} arrive and {counts["ended upwind of the source"]} end upwind of '
         'the source.')


# ---------------------------------------------------------------- Lab 10
def lab10():
    ns = run_lab('lab10_aligning_with_human_ratings')
    null, rho_sh, p_exact, upper, pairs = (ns[k] for k in ('null', 'rho_sh', 'p_exact', 'upper', 'PAIRS'))
    D_array, D_panel = ns['D_array'], ns['D_panel']
    as_high = int(round(p_exact * null.size))
    assert null.size == 720 and as_high == 1 and round(rho_sh, 2) == 0.67                          # the lab page
    x, y = upper(D_array) / D_array.max(), upper(D_panel) / D_panel.max()
    full = {0: 'ethanol', 1: 'acetone', 2: 'isopropanol'}

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.7))
    pure = np.array([j < 3 for _, j in pairs])
    ax.plot(x[~pure], y[~pure], 'o', color=BLUE, ms=8, mec=BG)
    ax.plot(x[pure], y[pure], 'o', color=ORANGE, ms=10, mec=BG)
    offsets = {(0, 1): (0.02, 0.03, 'right', 'bottom'), (0, 2): (0.025, -0.03, 'left', 'top'), (1, 2): (-0.025, 0.0, 'right', 'center')}
    for (i, j), px, py in zip(pairs, x, y):
        if j < 3:
            dx, dy, ha, va = offsets[(i, j)]
            ax.text(px + dx, py + dy, f'{full[i]}–{full[j]}', color=ORANGE, fontsize=SMALL, ha=ha, va=va)
    ax.text(0.62, 0.36, 'each point: one pair\nof the six stimuli', color=MUTED, fontsize=SMALL, ha='left', va='center')
    ax.text(0.62, 0.26, '● pairs with a mixture', color=BLUE, fontsize=SMALL, ha='left', va='center')
    ax.text(0.62, 0.2, '● pairs of pure vapours', color=ORANGE, fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(0.2, 1.06), ylim=(0.15, 1.1), xlabel='dissimilarity in the array (scaled)',
           ylabel='dissimilarity in the panel (scaled)', title=f'Fifteen pairs, rank correlation {rho_sh:.2f}')
    grid(ax)
    bx.hist(null, bins=np.linspace(-0.7, 0.7, 29), color=BLUE, alpha=0.8, edgecolor=BG, linewidth=0.6)
    bx.axvline(rho_sh, color=ORANGE, lw=2.2)
    top = bx.get_ylim()[1]
    bx.text(rho_sh - 0.03, 0.97 * top, f'true labels:\n{rho_sh:.2f}', color=ORANGE, fontsize=SMALL, ha='right', va='top')
    bx.text(-0.74, 0.97 * top, f'{as_high} of {null.size} relabellings\nscores as high:\np = 1/720', color=FG, fontsize=SMALL,
            ha='left', va='top')
    bx.set(xlim=(-0.78, 0.78), xlabel='score after relabelling the stimuli', ylabel='relabellings out of 720',
           title='All 720 ways to relabel six stimuli')
    grid(bx, axis='y')
    save(fig, 'lab10-relabelling-test', 'Lab 10: fifteen pairwise dissimilarities in two spaces, and the exact relabelling test',
         'Invented data: a simulated panel and a synthetic four-element array. Left: for each of the fifteen pairs among '
         'six stimuli, the dissimilarity in the array against the dissimilarity in the panel ratings, each scaled to its '
         f'largest value. The Spearman rank correlation is {rho_sh:.2f}. The array puts ethanol and acetone farthest apart; '
         'the panel puts acetone and isopropanol farthest apart. Right: the histogram of the score under all 720 '
         f'relabellings of the six stimuli. Scores range from {null.min():.2f} to {null.max():.2f}, and only the true '
         'labelling reaches the top, so the exact p-value is 1 in 720.')

    # Tasks 3 and 4: what the score has to beat, and how much one split of the raters can flatter.
    test, rdm, unit_length, raw_runs = (ns[k] for k in ('relabelling_test', 'rdm', 'unit_length', 'raw_runs'))
    rows = [('array, four elements', rho_sh, p_exact, TEAL), ('composition alone, no sensor', ns['rho_comp'], ns['p_comp'], ORANGE)]
    for name, elements in (('array without E3', (0, 1, 3)), ('array without E4', (0, 1, 2)), ('E1 and E2 alone', (0, 1))):
        score, p, _ = test(rdm(unit_length(raw_runs, elements=elements).mean(axis=0)), D_panel)
        rows.append((name, score, p, BLUE))
    assert [round(float(s), 2) for _, s, _, _ in rows] == [0.67, 0.70, 0.57, 0.39, -0.20]              # the lab page
    assert [round(p * 720) for _, _, p, _ in rows[:4]] == [1, 6, 10, 37] and round(rows[4][2], 2) == 0.81
    splits, one_panel, R_panel = ns['splits'][:, 0], ns['one_panel'], ns['R_panel']
    share = float(np.mean(splits >= one_panel))
    assert round(one_panel, 2) == 0.93 and round(R_panel, 2) == 0.85 and round(100 * share) == 16
    assert (round(splits.min(), 2), round(splits.max(), 2)) == (0.39, 0.99)

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.7))
    ax.axvline(0, color=MUTED, lw=1.0)
    for row, (name, score, p, color) in enumerate(rows):
        yy = len(rows) - 1 - row
        ax.plot([0, score], [yy, yy], color=color, lw=3, solid_capstyle='butt')
        ax.plot(score, yy, 'o', color=color, ms=10, mec=BG)
        p_text = f'p = {round(p * 720)}/720' if p < 0.1 else f'p = {p:.2f}'
        ax.text(0.03, yy + 0.2, name, color=FG, fontsize=11, ha='left', va='bottom')
        ax.text(max(score, 0) + 0.04, yy, f'{minus(score, 2)}, {p_text}', color=color, fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(-0.3, 1.2), ylim=(-0.45, len(rows) - 0.3), yticks=[], xlabel='score against the panel (Spearman)',
           title='What the score has to beat')
    ax.set_xticks([-0.2, 0, 0.2, 0.4, 0.6, 0.8])
    grid(ax, axis='x')
    bx.hist(splits, bins=np.linspace(0.36, 1.0, 33), color=BLUE, alpha=0.8, edgecolor=BG, linewidth=0.6)
    top = bx.get_ylim()[1] * 1.22
    bx.axvline(R_panel, color=TEAL, lw=2.2)
    bx.axvline(one_panel, color=ORANGE, lw=2.2)
    bx.text(R_panel - 0.012, 0.97 * top, f'mean of 1000\nsplits: {R_panel:.2f}', color=TEAL, fontsize=SMALL, ha='right', va='top')
    bx.text(one_panel + 0.012, 0.97 * top, f'odd–even\nsplit: {one_panel:.2f}', color=ORANGE, fontsize=SMALL, ha='left', va='top')
    bx.text(0.37, 0.6 * top, f'single splits run from\n{splits.min():.2f} to {splits.max():.2f};\nonly {100 * share:.0f} % '
            f'reach {one_panel:.2f}', color=FG, fontsize=SMALL, ha='left', va='center')
    bx.set(xlim=(0.35, 1.08), ylim=(0, top), xlabel='panel reliability from one split of the 20 raters',
           ylabel='splits out of 1000', title='One split can flatter')
    grid(bx, axis='y')
    save(fig, 'lab10-baselines-and-splits', 'Lab 10: the alignment score against its baselines, and the spread of split-half reliability',
         'Invented data. Left: five scores against the simulated panel, each with its exact p-value from 720 relabellings. '
         + ' '.join(f'{name[0].upper() + name[1:]}: {score:.2f}.' for name, score, _, _ in rows) + ' The array does not beat '
         'a list of what was in each bottle, element E4 carries most of the agreement, and the redundant pair carries none. '
         'Right: the histogram of panel reliability from 1000 random splits of the twenty raters into halves. Values run '
         f'from {splits.min():.2f} to {splits.max():.2f} with a mean of {R_panel:.2f}. The odd-even split gives '
         f'{one_panel:.2f}, a value only {100 * share:.0f} percent of splits reach.')


# ---------------------------------------------------------------- Lab 11
def lab11():
    ns = run_lab('lab11_fusing_vision_gas_and_wind')
    prior, shots, path, camera, source, readings = (ns[k] for k in ('prior', 'shots', 'PATH', 'camera', 'demo_source', 'readings'))
    lx, ly = ns['LX'], ns['LY']
    _, every = ns['run_trial'](readings, prior, keep=range(len(path)))
    cell = ns['cell_of'](*source)
    on_truth = np.array([prior[cell]] + [every[t][cell] for t in range(len(path))])
    ends = (0, 21, 53, 85)                                                 # readings taken at the end of each pass
    assert [round(float(on_truth[k]), 2) for k in ends] == [0.27, 0.43, 0.70, 0.92]              # the lab page
    hits = np.flatnonzero(readings.hit.to_numpy()) + 1

    fig = plt.figure(figsize=(10.5, 5.3), layout='constrained')
    axes = fig.subplot_mosaic([['m0', 'm1', 'm2', 'm3'], ['trace'] * 4], height_ratios=[1, 1.15])
    maps = [('prior from the camera', prior, 0), ('after pass 1', shots[20], 21), ('after pass 2', shots[52], 53),
            ('after pass 3', shots[84], 85)]
    for key, (title, belief, done) in zip(('m0', 'm1', 'm2', 'm3'), maps):
        ax = axes[key]
        ax.imshow(belief ** 0.3, origin='lower', extent=(0, lx, 0, ly), cmap='magma', vmin=0, vmax=1, aspect='equal')
        if done:
            ax.plot(path[:done, 0], path[:done, 1], color=FG, lw=0.9, alpha=0.7)
        ax.plot(*source, marker='o', ms=15, mfc='none', mec=TEAL, mew=1.8, ls='none')
        for row in camera.itertuples():
            ax.text(row.x_m + 0.22, row.y_m, row.object, color=FG, fontsize=SMALL, va='center', fontweight='bold')
        ax.set_title(title, fontsize=11.5)
        ax.set(xticks=[0, 2.5, 5], yticks=[0, 1.5, 3], xlabel='x, along the wind (m)')
        ax.tick_params(labelleft=key == 'm0', labelsize=10)
        ax.xaxis.label.set_size(10.5)
    axes['m0'].set_ylabel('y (m)', fontsize=10.5)
    ax = axes['trace']
    for edge in ends[1:3]:
        ax.axvline(edge, color=MUTED, lw=1.0, ls=DASH)
    ax.plot(np.arange(on_truth.size), on_truth, color=TEAL, drawstyle='steps-post')
    ax.plot(hits, np.full(hits.size, 1.04), '|', color=ORANGE, ms=11, mew=2.2)
    ax.text(86.5, 1.04, 'hits', color=ORANGE, fontsize=SMALL, ha='left', va='center')
    for k, name in zip(ends, ('camera only', 'pass 1', 'pass 2', 'pass 3')):
        ax.plot(k, on_truth[k], 'o', color=FG, ms=7, mec=BG)
    ax.text(1.5, on_truth[0] - 0.05, f'camera only: {on_truth[0]:.2f}', color=FG, fontsize=SMALL, ha='left', va='top')
    ax.text(22, on_truth[21] - 0.05, f'pass 1: {on_truth[21]:.2f}', color=FG, fontsize=SMALL, ha='left', va='top')
    ax.text(54, on_truth[53] - 0.05, f'pass 2: {on_truth[53]:.2f}', color=FG, fontsize=SMALL, ha='left', va='top')
    ax.text(84, on_truth[85] - 0.07, f'pass 3: {on_truth[85]:.2f}', color=FG, fontsize=SMALL, ha='right', va='top')
    ax.set(xlim=(-1, 91), ylim=(0, 1.12), xlabel='readings taken along the sweep', ylabel='probability on\nthe true cell')
    ax.set_yticks([0, 0.5, 1])
    grid(ax)
    fig.suptitle('The belief about the source, pass by pass (ring: the true source, object B)', fontsize=14, fontweight='bold',
                 color=FG)
    save(fig, 'lab11-belief-sweep', 'Lab 11: a grid belief about the source position before and after each of three passes',
         'Synthetic data from the toy lane model of the lab. Top: four maps of a 5 by 3 metre lane showing the belief '
         'about where the source is, brighter for more probable, with the path driven so far. The prior from the camera '
         'puts 0.5 on object A, 0.3 on object B and 0.2 on object C; the true source is object B, at the upwind end. Each '
         'crosswind pass moves belief on to B. Bottom: the probability on the true cell against the number of readings '
         f'taken, with the hits marked. It is {on_truth[0]:.2f} from the camera alone, {on_truth[21]:.2f} after the first '
         f'pass, {on_truth[53]:.2f} after the second and {on_truth[85]:.2f} at the end, and it moves in jumps at the hits.')

    # Tasks 3 and 4: what the floor of the prior buys when the camera is wrong, and what a late reading costs.
    sweep, lag = ns['sweep'], ns['lag']
    found, delayed, hits_seen, sources, table = (ns[k] for k in ('found', 'delayed', 'hits_seen', 'sources', 'LIKE_WIND'))
    repaired = [100 * found(delayed(hits_seen, k)[:, k:], sources, prior, table, poses=slice(0, len(path) - k)).mean()
                for k in lag.readings_late]
    assert list(lag.found_pct) == [96, 95, 92, 78, 59] and [round(v) for v in repaired] == [96] * 5   # the lab page
    assert [round(v) for v in sweep.camera_wrong_pct] == [0, 8, 12, 16, 18, 20, 22, 23]

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.7))
    ax.axvline(0.10, color=MUTED, lw=1.0, ls=DASH)
    ax.plot(sweep.floor, sweep.camera_right_pct, 'o-', color=TEAL, ms=7, mec=BG)
    ax.plot(sweep.floor, sweep.camera_wrong_pct, 's-', color=ORANGE, ms=7, mec=BG)
    ax.text(0.0005, 89, 'the source is an object\nthe camera saw', color=TEAL, fontsize=SMALL, ha='left', va='top')
    ax.text(0.0005, 40, 'the source is something\nthe camera missed', color=ORANGE, fontsize=SMALL, ha='left', va='top')
    ax.text(0.092, 60, 'the lab uses 0.10', color=MUTED, fontsize=SMALL, ha='right', va='center')
    ax.set_xscale('symlog', linthresh=0.01)
    ax.set(xlim=(-0.0012, 1.25), ylim=(-4, 104), xlabel='floor ε: share of the prior spread over every cell',
           ylabel='trials found within 0.3 m (%)', title='What the floor costs and buys')
    ax.set_xticks([0, 0.01, 0.03, 0.1, 0.3, 1], labels=['0', '0.01', '0.03', '0.1', '0.3', '1'])
    ax.minorticks_off()
    grid(ax)
    bx.plot(lag.displacement_m, repaired, 'o-', color=TEAL, ms=7, mec=BG)
    bx.plot(lag.displacement_m, lag.found_pct, 's-', color=ORANGE, ms=7, mec=BG)
    bx.text(0.74, 99.5, 'paired with the pose where the air was sampled', color=TEAL, fontsize=SMALL, ha='right', va='bottom')
    bx.text(0.44, 68, 'paired with the pose\nwhere it was logged', color=ORANGE, fontsize=SMALL, ha='right', va='center')
    for d, speed in ((0.125, '0.05 m/s'), (0.75, '0.3 m/s')):
        bx.axvline(d, color=MUTED, lw=1.0, ls=DASH)
    bx.text(0.14, 45, 'reference build\nat 0.05 m/s', color=MUTED, fontsize=SMALL, ha='left', va='center')
    bx.text(0.735, 45, 'at 0.3 m/s', color=MUTED, fontsize=SMALL, ha='right', va='center')
    bx.set(xlim=(-0.04, 0.8), ylim=(35, 106), xlabel='how far along the path each hit is logged late (m)',
           ylabel='trials found within 0.3 m (%)', title='A late reading, and its repair')
    bx.set_xticks(lag.displacement_m)
    bx.set_xticklabels(['0', '0.125', '0.25', '0.5', '0.75'])
    grid(bx)
    save(fig, 'lab11-wrong-and-late', 'Lab 11: the floor of the camera prior when the camera is wrong, and the cost of a late gas reading',
         'Synthetic data, 400 trials a point. Left: the share of trials in which the source is found against the floor of '
         'the camera prior. When the source is one of the objects the camera saw, the share is '
         f'{sweep.camera_right_pct.iloc[0]:.0f} percent with no floor, {sweep.camera_right_pct.iloc[3]:.0f} at a floor of '
         f'0.1 and falls to {sweep.camera_right_pct.iloc[-1]:.0f} when the camera is ignored. When the source is something '
         f'the camera missed, the share is {sweep.camera_wrong_pct.iloc[0]:.0f} percent with no floor, '
         f'{sweep.camera_wrong_pct.iloc[3]:.0f} at 0.1 and {sweep.camera_wrong_pct.iloc[-1]:.0f} with the camera ignored. '
         'Right: the share found when each hit is logged late and paired with the pose at which it was logged: '
         f'{", ".join(str(v) for v in lag.found_pct)} percent at displacements of 0, 0.125, 0.25, 0.5 and 0.75 metres. '
         'Pairing each reading with the pose at which the air was sampled restores 96 percent in every case. The reference '
         'build, with a 2.5 second response, is 0.125 metres late at 0.05 metres per second and 0.75 metres late at 0.3.')


# ---------------------------------------------------------------- ODK data guide
def odk_data():
    """Two views of the shipped synthetic recording, computed by the course's own inspection tool."""
    tool = runpy.run_path(str(ROOT / 'tools' / 'odk' / 'inspect_recording.py'))
    mapping = json.loads((DATA / 'odk' / 'example-columns.json').read_text())
    raw = tool['read_recording'](DATA / 'odk' / 'synthetic-recording.csv')
    data, report = tool['inspect'](raw, mapping)
    groups = list(data.groupby(['device', 'session'], sort=False))
    expected = mapping['expected_interval_seconds']
    assert len(data) == 15 and len(groups) == 3 and expected == 1
    text = raw[mapping['channel']].str.strip()
    state = np.where(data.channel.notna(), 'usable', np.where(text.eq(''), 'empty', 'invalid'))
    assert (state == 'empty').sum() == report['fields']['channel']['empty'] == 1
    assert (state == 'invalid').sum() == report['fields']['channel']['invalid_nonempty'] == 1

    def flags(entry):
        parts = []
        for key, one, many in (('duplicate_times', 'duplicate time', 'duplicate times'),
                               ('backward_intervals', 'backward step', 'backward steps'),
                               ('intervals_above_1_5_expected', 'long interval', 'long intervals')):
            if entry[key]:
                parts.append(f'{entry[key]} {one if entry[key] == 1 else many}')
        return ' · '.join(parts) if parts else 'no timing flags'

    roles = [('channel', 'example channel\n(arbitrary units)', TEAL), ('temperature', 'temperature\n(°C)', ORANGE),
             ('humidity', 'relative\nhumidity (%)', BLUE)]
    fig, axes = figure(3, 3, size=(10.5, 5.7), sharex=True, sharey='row')
    for col, (((device, session), part), entry) in enumerate(zip(groups, report['groups'])):
        assert (entry['device'], entry['session']) == (device, session)
        elapsed = part.time_seconds - part.time_seconds.dropna().iloc[0]
        for row, (role, label, color) in enumerate(roles):
            ax = axes[row, col]
            ax.plot(elapsed, part[role], 'o', color=color, ms=7, mec=BG)      # dots only: nothing is joined across a gap
            grid(ax)
            ax.tick_params(labelsize=11)
            if col == 0:
                ax.set_ylabel(label, fontsize=11.5)
        ax = axes[0, col]
        ax.set_title(f'{device} · {session}', fontsize=13)
        ax.text(0.5, 0.955, flags(entry), transform=ax.transAxes, color=MUTED, fontsize=10, ha='center', va='top')
        for when, what in zip(elapsed[part.channel.isna()], state[part.index[part.channel.isna()]]):
            ax.plot(when, 0.04, 'x', color=RED, ms=9, mew=2.2)
            ax.text(when, 0.085, 'empty cell' if what == 'empty' else 'not a number', color=RED, fontsize=10, ha='center',
                    va='bottom')
        twice = elapsed[elapsed.duplicated(keep=False)]
        for when in sorted(set(twice)):
            ax.text(when - 0.12, part.channel[elapsed == when].mean(), 'two rows,\none time', color=MUTED, fontsize=10,
                    ha='right', va='center')
        axes[2, col].set_xlabel('seconds from the first row', fontsize=11.5)
    axes[0, 0].set(xlim=(-0.4, 4.4), ylim=(0, 0.68))
    axes[0, 0].set_xticks(range(5))
    fig.suptitle('Synthetic example recording: one channel with temperature and humidity', fontsize=14, fontweight='bold',
                 color=FG)
    usable = report['fields']['channel']['usable']
    save(fig, 'odk-data-timeseries', 'Synthetic example recording: one channel, temperature and humidity in three device sessions',
         'Synthetic teaching data, not measurements of any kit and no evidence of its performance. A grid of small plots '
         'from the example recording shipped with the course: one column for each of three device and session groups, and '
         'rows for the example channel in arbitrary units, temperature and relative humidity, against seconds from the '
         f'first row. Points are not joined. Of {len(data)} rows, {usable} have a usable channel value; one cell is empty '
         'and one holds text that is not a number, and both stay missing while temperature and humidity are still '
         'present. Each column is headed by the timing flags the inspection tool reports: '
         + '; '.join(f'{e["device"]} {e["session"]}, {flags(e)}' for e in report['groups']) + '.')

    # The same file as a timing check and a missingness map.
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0), gridspec_kw={'width_ratios': [1, 1.2]})
    ax.axvspan(-1.6, -0.02, color=RED, alpha=0.10, lw=0)
    ax.axvspan(1.5 * expected, 2.6, color=ORANGE, alpha=0.10, lw=0)
    ax.axvline(expected, color=TEAL, lw=1.4, ls=DASH)
    ax.axvline(0, color=MUTED, lw=1.0)
    for row, ((device, session), part) in enumerate(groups):
        y = len(groups) - 1 - row
        delta = part.time_seconds.dropna().diff().dropna()                    # acquisition order, as the tool computes it
        seen = {}
        for value in delta:
            k = seen.get(value, 0)
            seen[value] = k + 1
            color = RED if value < 0 else MUTED if value == 0 else ORANGE if value > 1.5 * expected else TEAL
            ax.plot(value, y - 0.3 + 0.13 * k, 'o', color=color, ms=10, mec=BG)
        ax.text(-1.52, y + 0.3, f'{device} · {session}', color=FG, fontsize=11, ha='left', va='center')
        if row:
            ax.axhline(y + 0.52, color=GRID, lw=1.0)
    top = len(groups) - 0.2
    for x, label, color, ha in ((-1.52, 'backward', RED, 'left'), (0.06, 'duplicate', MUTED, 'left'),
                                (expected + 0.06, '1 s', TEAL, 'left'), (2.55, 'over 1.5 s', ORANGE, 'right')):
        ax.text(x, top, label, color=color, fontsize=SMALL, ha=ha, va='center')
    ax.set(xlim=(-1.6, 2.6), ylim=(-0.5, len(groups)), yticks=[], xlabel='interval between one row and the next (s)',
           title='Timing, row by row')
    ax.set_xticks([-1, 0, 1, 2])
    grid(ax, axis='x')

    fields = [('time', 'time_seconds'), ('channel', 'channel'), ('temperature', 'temperature'), ('humidity', 'humidity')]
    wide = 1.35                                                            # width of one column of the map
    for c, (role, column) in enumerate(fields):
        cells = raw[mapping[role]].str.strip()
        for r in range(len(data)):
            ok = bool(data[column].notna().iloc[r])
            kind = 'usable' if ok else 'empty' if cells.iloc[r] == '' else 'invalid'
            bx.add_patch(plt.Rectangle((wide * c + 0.04, r + 0.08), wide - 0.08, 0.84, edgecolor='none',
                                       facecolor={'usable': TEAL, 'empty': RED, 'invalid': ORANGE}[kind],
                                       alpha=0.16 if ok else 0.92))
            if not ok:
                bx.text(wide * (c + 0.5), r + 0.5, kind, color=BG, fontsize=9.5,
                        ha='center', va='center', fontweight='bold')
        bx.text(wide * (c + 0.5), -0.35, role, color=FG, fontsize=10, ha='center', va='center')
    for r in range(len(data)):
        bx.text(-0.12, r + 0.5, f'{data.device.iloc[r]} · {data.session.iloc[r]}', color=MUTED, fontsize=9.5, ha='right', va='center')
        bx.text(-2.0, r + 0.5, f'{r + 1}', color=MUTED, fontsize=9.5, ha='right', va='center')
    bx.text(-2.0, -0.35, 'row', color=FG, fontsize=10, ha='right', va='center')
    bx.set(xlim=(-2.4, 4 * wide + 0.05), ylim=(len(data) + 0.1, -0.8))
    bx.axis('off')
    bx.set_title('Every field of every row')
    fig.suptitle('Synthetic example recording: what the checks flag', fontsize=14, fontweight='bold', color=FG)
    save(fig, 'odk-data-checks', 'Synthetic example recording: intervals between rows, and which fields are usable',
         'Synthetic teaching data, not measurements of any kit and no evidence of its performance. Left: for each of '
         'three device and session groups, the interval between each row and the next in the order the rows were '
         'recorded, against the expected interval of 1 second. Group example-b day-1 has four intervals of 1 second. Group '
         'example-a day-1 has one interval of 2 seconds and one of zero, a repeated time. Group example-a day-2 has two '
         'intervals of 2 seconds and one of minus 1 second, a row that arrived out of order. Intervals over 1.5 times the '
         'expected value are flagged for inspection. Right: a map of the fifteen rows against four fields. Every time, '
         'temperature and humidity value is usable. In the channel column one cell is empty and one holds text that is '
         'not a number; both stay missing and neither is replaced by zero.')


# ---------------------------------------------------------------- benchmark card
def benchmark_example():
    """The synthetic comparison plan of the benchmark card, carried out once on an invented generator."""
    LEARNING.mkdir(parents=True, exist_ok=True)
    target = LEARNING / 'benchmark-example-trials.csv'
    rng = np.random.default_rng(20261205)
    split = {1: 'train', 2: 'train', 3: 'train', 4: 'validation', 5: 'test', 6: 'test'}
    humid_shift = {1: 4.0, 2: 4.0, 3: 4.0, 4: 4.0, 5: 4.0, 6: 0.0}          # condition B was run in damper air, except on day 6
    baseline = {1: 0.0, 2: 0.10, 3: -0.10, 4: 0.05, 5: 0.15, 6: 0.45}       # day-to-day offset of the sensor features
    lines = ['# SYNTHETIC teaching data; not measurements of the ODK or any device.',
             '# Invented generator for the benchmark-card example: six days of 30 trials, 18 of condition A and 12 of B. '
             'Day means differ by up to 1 % relative humidity and 0.4 C. Within a day, humidity is 4 % (absolute) higher for '
             'B on days 1 to 5 and equal on day 6. sensor_1 and sensor_2 respond to B, to humidity and to a daily offset '
             '(0.45 on day 6); sensor_3 responds to humidity only. About one trial in twelve is rejected as a simulated '
             'disconnection; its sensor cells are blank. Sensor values are in arbitrary units.',
             '# Blank cells are absent observations, not zeros.',
             'trial,day,split,condition,status,temperature_c,humidity_percent,sensor_1,sensor_2,sensor_3']
    for day in range(1, 7):
        labels = rng.permutation(np.array(['A'] * 18 + ['B'] * 12))
        for k, label in enumerate(labels, start=1):
            b = float(label == 'B')
            temperature = 22.0 + 0.2 * (day % 3) + rng.normal(0, 0.3)
            humidity = 45.0 + (day % 2) + humid_shift[day] * b + rng.normal(0, 2.0)
            s1 = 1.00 * b + 0.05 * (humidity - 45) + baseline[day] + rng.normal(0, 0.35)
            s2 = 0.60 * b - 0.03 * (humidity - 45) + 0.5 * baseline[day] + rng.normal(0, 0.40)
            s3 = 0.06 * (humidity - 45) + rng.normal(0, 0.40)
            rejected = rng.random() < 1 / 12
            sensors = ',,' if rejected else f'{s1:.3f},{s2:.3f},{s3:.3f}'
            lines.append(f'd{day}-t{k:02d},{day},{split[day]},{label},{"rejected" if rejected else "accepted"},'
                         f'{temperature:.2f},{humidity:.1f},{sensors}')
    target.write_text('\n'.join(lines) + '\n')

    # Everything below reads the file just written, so the figure can be rebuilt from the shipped data alone.
    trials = pd.read_csv(target, comment='#')
    kept = trials[trials.status == 'accepted']
    env, sensors = ['temperature_c', 'humidity_percent'], ['sensor_1', 'sensor_2', 'sensor_3']

    def fit(frame, columns):
        """Linear discriminant with equal priors; scaling and fitting use the rows given, and nothing else."""
        x = frame[columns].to_numpy(float)
        centre, scale = x.mean(axis=0), x.std(axis=0, ddof=1)
        z, is_b = (x - centre) / scale, (frame.condition == 'B').to_numpy()
        mean_a, mean_b = z[~is_b].mean(axis=0), z[is_b].mean(axis=0)
        pooled = (np.cov(z[~is_b].T, ddof=1) * ((~is_b).sum() - 1) + np.cov(z[is_b].T, ddof=1) * (is_b.sum() - 1)) / (len(z) - 2)
        weight = np.linalg.solve(np.atleast_2d(pooled), mean_b - mean_a)
        cut = weight @ (mean_a + mean_b) / 2
        return lambda new: np.where(((new[columns].to_numpy(float) - centre) / scale) @ weight > cut, 'B', 'A')

    def balanced(truth, predicted):
        truth, predicted = np.asarray(truth), np.asarray(predicted)
        return float(np.mean([np.mean(predicted[truth == label] == label) for label in ('A', 'B')]))

    train, validate = kept[kept.split == 'train'], kept[kept.split == 'validation']
    majority = train.condition.mode().iloc[0]
    subsets = [list(c) for n in (1, 2, 3) for c in itertools.combinations(sensors, n)]
    scores = [balanced(validate.condition, fit(train, env + subset)(validate)) for subset in subsets]
    chosen = subsets[int(np.argmax(scores))]                              # first of the best: fewest features on a tie
    methods = [('majority baseline', lambda new: np.full(len(new), majority), MUTED),
               ('environment only', fit(train, env), ORANGE),
               ('environment + sensor features', fit(train, env + chosen), TEAL)]

    boot = np.random.default_rng(5)
    table = {}
    for day in (5, 6):
        rows = kept[kept.day == day]
        truth = rows.condition.to_numpy()
        index = {label: np.flatnonzero(truth == label) for label in ('A', 'B')}
        for name, predict, _ in methods:
            predicted = predict(rows)
            draws = []
            for _ in range(2000):                                         # resample whole trials, within each condition
                pick = np.concatenate([boot.choice(index[label], index[label].size) for label in ('A', 'B')])
                draws.append(balanced(truth[pick], predicted[pick]))
            table[name, day] = (balanced(truth, predicted), *np.percentile(draws, [2.5, 97.5]), truth, predicted)
    rejected = {day: int(((trials.day == day) & (trials.status == 'rejected')).sum()) for day in (5, 6)}
    totals = {day: int((trials.day == day).sum()) for day in (5, 6)}
    assert majority == 'A' and all(abs(table['majority baseline', day][0] - 0.5) < 1e-12 for day in (5, 6))
    assert round(100 * table['environment only', 5][0]) == 81                                   # the caption on the page
    assert table['environment only', 6][1] < 0.5 < table['environment only', 6][2]

    fig, (ax, bx) = figure(1, 2, size=(10.5, 4.9), gridspec_kw={'width_ratios': [1.25, 1]})
    ax.axhline(50, color=MUTED, lw=1.0, ls=DASH)
    for k, (name, _, color) in enumerate(methods):
        for d, day in enumerate((5, 6)):
            score, low, high, _, _ = table[name, day]
            x = d + 0.2 * (k - 1)
            ax.plot([x, x], [100 * low, 100 * high], color=color, lw=3, solid_capstyle='butt')
            ax.plot(x, 100 * score, 'o', color=color, ms=10, mec=BG)
            ax.text(x + 0.045, 100 * score + (4 if k == 0 else 0), f'{100 * score:.0f}', color=color, fontsize=SMALL,
                    ha='left', va='center')
    for y, (name, _, color) in zip((24, 16, 8), methods):
        ax.text(-0.42, y, '● ' + name, color=color, fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(-0.5, 1.5), ylim=(0, 104), ylabel='balanced accuracy on accepted trials (%)',
           title='One score for each sealed test day')
    ax.set_xticks([0, 1], labels=[f'day 5\n{rejected[5]} of {totals[5]} trials rejected',
                                  f'day 6\n{rejected[6]} of {totals[6]} trials rejected'])
    grid(ax, axis='y')

    bx.set(xlim=(0, 6.2), ylim=(0, 6.6))
    bx.axis('off')
    bx.set_title('The candidate, trial by trial')
    name = methods[2][0]
    for block, day in enumerate((5, 6)):
        y0 = 3.55 - 3.1 * block
        _, _, _, truth, predicted = table[name, day]
        bx.text(0.05, y0 + 2.5, f'day {day}', color=FG, fontsize=12, ha='left', va='center', fontweight='bold')
        for c, head in enumerate(('called A', 'called B', 'rejected')):
            bx.text(2.3 + 1.3 * c + 0.6, y0 + 2.5, head, color=MUTED, fontsize=SMALL, ha='center', va='center')
        for r, label in enumerate(('A', 'B')):
            y = y0 + 1.15 - 1.05 * r
            bx.text(2.1, y + 0.45, f'truly {label}', color=MUTED, fontsize=SMALL, ha='right', va='center')
            lost = int(((trials.day == day) & (trials.status == 'rejected') & (trials.condition == label)).sum())
            for c, value in enumerate((int(((truth == label) & (predicted == 'A')).sum()),
                                       int(((truth == label) & (predicted == 'B')).sum()), lost)):
                right = c < 2 and 'AB'[c] == label
                color = TEAL if right else MUTED if c == 2 else RED
                bx.add_patch(plt.Rectangle((2.3 + 1.3 * c, y), 1.2, 0.9, facecolor=color, edgecolor='none',
                                           alpha=0.22 if right else 0.14 if c == 2 else 0.28))
                bx.text(2.3 + 1.3 * c + 0.6, y + 0.45, str(value), color=FG, fontsize=13, ha='center', va='center')
    fig.suptitle('Synthetic example of a benchmark result: an invented generator, no instrument', fontsize=14,
                 fontweight='bold', color=FG)
    listed = ' and '.join(c.replace('_', ' ') for c in chosen)
    save(fig, 'benchmark-example', 'Synthetic example of a benchmark result: three methods scored on two sealed test days',
         'Synthetic data from an invented generator; not an experiment with any instrument, and no performance is asserted. '
         'Left: balanced accuracy on each of two sealed test days for three methods, with 95 percent intervals from '
         'resampling whole trials. The majority baseline scores 50 percent on both days. '
         + ' '.join(f'{name[0].upper() + name[1:]}: {100 * table[name, 5][0]:.0f} percent on day 5 and '
                    f'{100 * table[name, 6][0]:.0f} percent on day 6.' for name, _, _ in methods[1:])
         + f' The sensor features chosen on the validation day were {listed}. Rejected trials are counted beside each day: '
         f'{rejected[5]} of {totals[5]} on day 5 and {rejected[6]} of {totals[6]} on day 6. Right: for the method with '
         'sensor features, the count of trials of each true condition that were called A, called B or rejected, for '
         'each test day.')
    return table, chosen, rejected, totals


GROUPS = {'lab01': lab01, 'lab02': lab02, 'lab03': lab03, 'lab04': lab04, 'lab05': lab05, 'lab06': lab06,
          'lab07': lab07, 'lab08': lab08, 'lab09': lab09, 'lab10': lab10, 'lab11': lab11,
          'odk_data': odk_data, 'benchmark': benchmark_example}

if __name__ == '__main__':
    wanted = sys.argv[1:] or list(GROUPS)
    unknown = [name for name in wanted if name not in GROUPS]
    if unknown:
        sys.exit(f'unknown group {unknown}; choose from {list(GROUPS)}')
    for name in wanted:
        GROUPS[name]()
