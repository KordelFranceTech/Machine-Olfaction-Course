"""Figures for Module 20 (system design and evidence), the design-variants page and the integrated example.

    python3 tools/figures/part5c.py

Every number plotted here is either a design value of the reference build or SYNTHETIC: produced by the
simple models below plus seeded random noise. None of it is a measurement of any device.
"""
import numpy as np
from style import (figure, diagram, box, arrow, save, Rectangle, Circle, ROOT,
                   BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED)

F, R_GAS, T_ROOM, P_ATM = 96485.0, 8.314, 298.15, 101325.0

# ---------------------------------------------------------------- reference-build values used below
AREA = 1.26e-5                # m2, 4 mm gold disc of the three-electrode chip (stage B3)
FILM = 27e-6                  # m, 1 uL on 37 mm2
D_O2, S_O2 = 7.3e-10, 3.9     # m2/s; mol/m3 under one atmosphere of oxygen (assumed, see stage B3)
D_VAPOUR = 3.0e-10            # m2/s, the vapour used for the timing examples (stage B2)
SLOPE = F * AREA * D_O2 * (S_O2 / 100) / FILM * 1e6      # microamp per percent oxygen
NOISE, DT, DRIFT = 0.10, 0.2, 0.0006                     # microamp rms per sample; s; microamp per s (as b3 data)
assert abs(SLOPE - 1.282) < 0.001, SLOPE


# ---------------------------------------------------------------- Module 20: three budgets
ERROR_TERMS = [('humidity\ncorrection', 6.0), ('recovery', 4.0), ('calibration\nfit', 4.0), ('gas\nstandard', 3.0),
               ('readout', 2.0)]                         # relative standard uncertainties, percent
TIME_TERMS = [('film', 2.5), ('gas path\non bypass', 0.8), ('filter', 0.5), ('processing\nand radio', 0.5)]   # s
DRYER_PATH = 3.8              # s, gas path through the dryer instead of the bypass (Module 07)
POWER_TERMS = [('pump', 150.0), ('microcontroller', 18.0), ('potentiostat', 12.0), ('heater', 10.0), ('radio', 7.0),
               ('humidity sensor', 3.0)]                 # mW, averaged over the duty cycle
ERROR_LIMIT, TIME_LIMIT, RUN_HOURS = 10.0, 6.0, 8.0
BATTERY_WH, USABLE = 3.7, 0.8


def film_base_response(t, thickness, diffusivity, terms=400):
    """Fraction of the final concentration at the base of a film whose top face sees a step (impermeable base)."""
    tau = diffusivity * np.asarray(t, float)[:, None] / thickness ** 2
    n = np.arange(terms)
    series = ((-1.0) ** n / (2 * n + 1)) * np.exp(-((2 * n + 1) ** 2) * np.pi ** 2 * tau / 4)
    return np.clip(1 - 4 / np.pi * series.sum(axis=1), 0, 1)


def cascade_t90():
    """Time to 90 % of the four timing stages in series, to compare with the sum of their separate times."""
    dt = 0.005
    t = np.arange(0, 20, dt)
    path = 1 - np.exp(-t / 0.3)                                     # filter housing: 0.5 mL at 100 mL/min
    film = film_base_response(t, FILM, D_VAPOUR)
    film_impulse = np.gradient(film, dt)
    y = np.convolve(np.gradient(path, dt), film_impulse)[:t.size] * dt       # impulse response of path then film
    y = np.cumsum(y) * dt                                           # back to a step response
    window = int(0.5 / dt)
    y = np.convolve(y, np.ones(window) / window)[:t.size]           # causal 0.5 s moving average
    shift = int((0.5 + 0.5) / dt)
    y = np.concatenate([np.zeros(shift), y[:-shift]])               # tube delay 0.5 s; processing and radio 0.5 s
    return t[np.argmax(y >= 0.9 * y[-1])]


def budgets():
    error_total = np.sqrt(sum(u ** 2 for _, u in ERROR_TERMS))
    time_total = sum(v for _, v in TIME_TERMS)
    power_total = sum(v for _, v in POWER_TERMS)
    usable_wh = BATTERY_WH * USABLE
    runtime = usable_wh / (power_total / 1000)
    power_limit = usable_wh / RUN_HOURS * 1000
    film_t90 = 1.03 * FILM ** 2 / D_VAPOUR
    series_t90 = cascade_t90()
    print(f'error {error_total:.2f} %, time {time_total:.1f} s (cascade {series_t90:.2f} s), power {power_total:.0f} mW, '
          f'runtime {runtime:.1f} h, power limit {power_limit:.0f} mW')
    assert abs(error_total - 9.0) < 1e-9
    assert abs(film_t90 - 2.5) < 0.01, film_t90
    assert abs(time_total - 4.3) < 1e-9 and series_t90 < time_total < TIME_LIMIT
    assert abs(time_total - 0.8 + DRYER_PATH - 7.3) < 1e-9 and time_total - 0.8 + DRYER_PATH > TIME_LIMIT
    assert abs(power_total - 200) < 1e-9 and abs(usable_wh - 2.96) < 1e-9 and abs(runtime - 14.8) < 0.01
    assert abs(power_limit - 370) < 0.01
    # statements made in the module text
    assert abs(np.sqrt(error_total ** 2 - 2 ** 2 + 1 ** 2) - 8.83) < 0.01        # readout halved
    assert abs(np.sqrt(error_total ** 2 - 6 ** 2 + 3 ** 2) - 7.35) < 0.01        # humidity term halved
    assert abs(36 / 81 - 0.444) < 0.001 and abs(150 / 200 - 0.75) < 1e-9
    assert abs(np.sqrt((4 + 6) ** 2 + 16 + 9 + 4) - 11.4) < 0.05                 # two terms fully correlated
    assert abs(np.sqrt(9 + 16 + 16 + 9 + 4 + 25) - 8.9) < 0.02                   # check-yourself 1
    assert abs(usable_wh / ((power_total - 6) / 1000) / runtime - 1.03) < 0.005  # potentiostat draw halved
    two_units = 2 * (150 + 12 + 10 + 3) + 18 + 7
    assert two_units == 375 and abs(usable_wh / (two_units / 1000) - 7.9) < 0.01  # check-yourself 2
    assert abs(series_t90 - 4.1) < 0.05, series_t90

    colours = [ORANGE, TEAL, BLUE, PURPLE, RED, MUTED]
    fig, axes = figure(3, 1, size=(10.5, 6.6))
    rows = [
        (axes[0], [(n, u ** 2) for n, u in ERROR_TERMS], ERROR_LIMIT ** 2, 'variance, (% of reading)²',
         f'Error: {error_total:.1f} % combined, limit {ERROR_LIMIT:.0f} %', 'limit\n10² = 100', 118, 0.07),
        (axes[1], TIME_TERMS, TIME_LIMIT, 'time to 90 % of a step (s)',
         f'Time: {time_total:.1f} s summed, limit {TIME_LIMIT:.0f} s', 'limit 6 s', 7.1, 0.07),
        (axes[2], POWER_TERMS, power_limit, 'average power (mW)',
         f'Power: {power_total:.0f} mW gives {runtime:.1f} h, requirement {RUN_HOURS:.0f} h', 'limit\n370 mW', 437, 0.09),
    ]
    for ax, terms, limit, xlabel, title, limit_label, xmax, min_share in rows:
        left, small = 0.0, []
        for (name, value), colour in zip(terms, colours):
            ax.barh(0, value, left=left, height=0.62, color=colour, alpha=0.30, edgecolor=colour, linewidth=1.6)
            if value / xmax >= min_share:
                ax.text(left + value / 2, 0, name, ha='center', va='center', fontsize=10, color=FG)
            else:
                small.append((name.replace('\n', ' '), value, colour))
            left += value
        if small:
            parts = [f'{n} {v:g}' for n, v, _ in small]
            half = (len(parts) + 1) // 2 if len(parts) > 2 else len(parts)
            text = '+ ' + ', '.join(parts[:half]) + (',\n   ' + ', '.join(parts[half:]) if parts[half:] else '')
            ax.text(left + 0.012 * xmax, 0, text, ha='left', va='center', fontsize=10, color=MUTED)
        ax.axvline(limit, color=FG, lw=1.6, ls=(0, (5, 3)))
        ax.text(limit + 0.012 * xmax, 0.0, limit_label, ha='left', va='center', fontsize=10, color=FG)
        ax.set(xlim=(0, xmax), ylim=(-0.5, 0.5), yticks=[], xlabel=xlabel)
        ax.set_title(title, loc='left', fontsize=13)
        ax.xaxis.label.set_size(11)
        ax.tick_params(labelsize=10.5)
        for side in ('top', 'right', 'left'):
            ax.spines[side].set_visible(False)
    save(fig, 'm20-budgets', 'Error, time and power budgets of the reference build against their limits',
         'Three stacked horizontal bars of example design values. Error, as variance in percent squared: humidity '
         'correction 36, recovery 16, calibration fit 16, gas standard 9, readout 4; total 81 against a limit '
         'of 100, which is 9.0 percent combined against 10 percent. Time to 90 percent of a step: film 2.5 '
         'seconds, gas path on bypass 0.8, filter 0.5, processing and radio 0.5; total 4.3 seconds against a limit of 6. '
         'Average power: pump 150 milliwatts, microcontroller 18, potentiostat 12, heater 10, radio 7, humidity '
         'sensor 3; total 200 milliwatts, which a 2.96 watt-hour usable battery supplies for 14.8 hours; an '
         'eight-hour requirement allows 370 milliwatts.')
    return error_total, time_total, runtime


# ---------------------------------------------------------------- Module 20: evidence ladder
def evidence_ladder():
    fig, ax = diagram('An evidence ladder: what each rung lets you claim', size=(10.5, 6.2), xlim=(0, 10.5), ylim=(0, 6.5))
    rungs = [
        ('1  Model or simulation', 'The design could work,\nif the inputs are right', 'B0; the data-only route', MUTED),
        ('2  One device, one day', 'This device responded\nunder these conditions', 'B2, B3', BLUE),
        ('3  Blanks, repeats,\ninterferents', 'The response is repeatable\nand belongs to the analyte', 'B5, B7', TEAL),
        ('4  New day, new device', 'The result survives a change\nof day, film and cartridge', 'B4, B7, B8', ORANGE),
        ('5  Independent replication', 'Another group, building from\nyour dossier, gets the same', 'your dossier and data,\nin other hands', PURPLE),
    ]
    ax.text(0.25, 6.0, 'Evidence', color=MUTED, fontsize=11, ha='left')
    ax.text(4.15, 6.0, 'Supports the claim', color=MUTED, fontsize=11, ha='left')
    ax.text(7.75, 6.0, 'Reached in the build at', color=MUTED, fontsize=11, ha='left')
    for k, (name, claim, where, colour) in enumerate(rungs):
        y = 0.35 + 1.1 * k
        x = 0.25 + 0.16 * k
        box(ax, x, y, 3.05, 0.82, name, colour, fontsize=11)
        ax.plot([x + 3.1, 4.0], [y + 0.41, y + 0.41], color=GRID, lw=1.2)
        ax.text(4.15, y + 0.41, claim, color=FG, fontsize=10.5, ha='left', va='center')
        ax.text(7.75, y + 0.41, where, color=colour, fontsize=10.5, ha='left', va='center')
    arrow(ax, (10.15, 0.45), (10.15, 5.55), color=MUTED, lw=1.5)
    ax.text(10.02, 3.0, 'stronger claim, more work', color=MUTED, fontsize=10.5, rotation=90, ha='right', va='center')
    save(fig, 'm20-evidence-ladder', 'An evidence ladder from simulation to independent replication',
         'Diagram of five rungs of evidence, weakest at the bottom. One, model or simulation: supports the claim '
         'that the design could work if the inputs are right; reached at stage B0 and on the data-only route. '
         'Two, one device on one day: this device responded under these conditions; stages B2 and B3. Three, '
         'blanks, repeats and interferents: the response is repeatable and belongs to the analyte; stages B5 and '
         'B7. Four, a new day and a new device: the result survives a change of day, film and cartridge; stages '
         'B4, B7 and B8. Five, independent replication: another group, building from your dossier, gets the same '
         'result. Each rung supports a stronger claim and costs more work.')


# ---------------------------------------------------------------- Module 20: averaging time and the detection limit
def allan_deviation(y, dt, taus):
    """Overlapping Allan deviation of a regularly sampled trace: rms difference of adjacent tau-averages over root 2."""
    c = np.concatenate([[0.0], np.cumsum(y)])
    out = []
    for tau in taus:
        m = int(round(tau / dt))
        means = (c[m:] - c[:-m]) / m
        diff = means[m:] - means[:-m]
        out.append(np.sqrt(0.5 * np.mean(diff ** 2)))
    return np.array(out)


def averaging_time():
    rng = np.random.default_rng(2020)
    t = np.arange(0, 3600, DT)
    blank = NOISE * rng.standard_normal(t.size) + DRIFT * t                      # microamp
    taus = np.array([0.2, 0.4, 1, 2, 4, 10, 20, 40, 100, 200])
    lod = 3.3 * allan_deviation(blank, DT, taus) / SLOPE                         # percent oxygen
    tt = np.logspace(np.log10(0.2), np.log10(300), 200)
    white = 3.3 * NOISE * np.sqrt(DT / tt) / SLOPE
    drift = 3.3 * DRIFT * tt / np.sqrt(2) / SLOPE
    model = np.hypot(white, drift)
    best = (NOISE ** 2 * DT / (DRIFT ** 2)) ** (1 / 3)                           # minimum of white^2 + drift^2
    at = lambda x: float(np.interp(x, tt, model))
    lod_1, lod_100 = at(1), at(100)
    white_100 = 3.3 * NOISE * np.sqrt(DT / 100) / SLOPE
    print(f'LOD per sample {white[0]:.3f} %, 1 s {lod_1:.3f} %, 100 s {lod_100:.3f} % (white only {white_100:.4f} %), '
          f'best T {best:.1f} s, LOD there {at(best):.3f} %')
    assert abs(white[0] - 0.257) < 0.001                     # the stage B3 figure: 3.3 x 0.10 / 1.282
    assert abs(lod_1 - 0.115) < 0.002 and abs(white_100 - 0.0115) < 0.0003 and abs(lod_100 - 0.110) < 0.003
    assert abs(best - 17.7) < 0.2 and abs(at(best) - 0.034) < 0.002
    assert np.all(np.abs(lod / np.interp(taus, tt, model) - 1) < 0.25), lod / np.interp(taus, tt, model)

    fig, ax = figure(size=(10.5, 5.4))
    ax.loglog(tt, white, color=MUTED, lw=1.8, ls=(0, (5, 3)), label='white noise alone: falls as $1/\\sqrt{T}$')
    ax.loglog(tt, drift, color=ORANGE, lw=1.8, ls=(0, (2, 2)), label='drift alone: rises as $T$')
    ax.loglog(tt, model, color=TEAL, label='both together')
    ax.loglog(taus, lod, 'o', color=FG, ms=7, label='from a simulated one-hour blank')
    for x, text, dx, ha in [(1, f'averaged 1 s:\n{lod_1:.2f} %', 1.15, 'left'), (100, f'averaged 100 s:\n{lod_100:.2f} %, not {white_100:.3f} %', 0.87, 'right')]:
        ax.plot([x], [at(x)], 'o', ms=13, mfc='none', mec=PURPLE, mew=2)
        ax.text(x * dx, at(x) * 1.55, text, color=PURPLE, fontsize=10.5, ha=ha, va='bottom')
    ax.axvline(best, color=GRID, lw=1.2)
    ax.text(best, 0.0062, f'best: about {best:.0f} s', color=MUTED, fontsize=10.5, ha='center', va='bottom',
            bbox=dict(facecolor=BG, edgecolor='none', pad=2))
    ax.set(xlabel='averaging time $T$ (s)', ylabel='detection limit (% oxygen)', xlim=(0.2, 300), ylim=(0.005, 1.0),
           title='One sensor, many detection limits')
    ax.grid(True, which='both', alpha=0.3)
    ax.legend(loc='upper center', fontsize=10.5, ncol=2)
    save(fig, 'm20-averaging-time', 'Detection limit of one synthetic sensor against averaging time',
         'Log-log plot of synthetic data: the oxygen detection limit, 3.3 times the Allan deviation of a blank '
         'divided by a slope of 1.28 microamperes per percent, against averaging time from 0.2 to 300 seconds. '
         'White noise of 0.10 microampere per 0.2 second sample alone would fall as one over the square root of '
         'the averaging time; a drift of 0.0006 microampere per second alone rises in proportion to it. Together '
         f'they give {lod_1:.2f} percent at 1 second, a minimum of about {at(best):.3f} percent near {best:.0f} seconds, and '
         f'{lod_100:.2f} percent at 100 seconds, ten times worse than the {white_100:.3f} percent that white noise alone predicts.')
    return lod_1, lod_100, best


# ---------------------------------------------------------------- Design variants: what each one changes
VARIANT_COLUMNS = ['Film\nchemistry', 'Film\nform', 'Electrical\nreadout', 'Operating\nprotocol', 'Added\nsensor',
                   'Sampling\nand motion']
VARIANTS = [  # name, 2 = main change, 1 = secondary change, stage to repeat first
    ('1  Other anions and cations', [2, 0, 0, 0, 0, 0], 'B2'),
    ('2  Ionogel film', [1, 2, 0, 0, 0, 0], 'B2'),
    ('3  Porous-framework composite', [2, 2, 0, 0, 0, 0], 'B2'),
    ('4  Capacitive readout', [0, 0, 2, 1, 0, 0], 'B3'),
    ('5  Stepped potential', [0, 0, 1, 2, 0, 0], 'B3'),
    ('6  Mixed array', [0, 0, 1, 0, 2, 0], 'B8'),
    ('7  Warm operation', [0, 0, 0, 2, 0, 0], 'B2'),
    ('8  Active sniffing on a robot', [0, 0, 0, 1, 0, 2], 'B5'),
]


def variant_map():
    fig, ax = diagram('Eight variants and what each one changes', size=(10.5, 6.2), xlim=(0, 11.2), ylim=(-0.45, 6.5))
    x0, dx, y0, dy = 4.3, 1.0, 5.05, 0.62
    for j, name in enumerate(VARIANT_COLUMNS):
        ax.text(x0 + j * dx, 5.95, name, ha='center', va='center', fontsize=10.5, color=FG)
    ax.text(x0 + 6 * dx + 0.35, 5.95, 'Repeat\nfrom', ha='center', va='center', fontsize=10.5, color=ORANGE)
    for i, (name, marks, stage) in enumerate(VARIANTS):
        y = y0 - i * dy
        if i % 2 == 0:
            ax.add_patch(Rectangle((0.15, y - dy / 2), 10.9, dy, facecolor='#132029', edgecolor='none'))
        ax.text(0.3, y, name, ha='left', va='center', fontsize=11, color=FG)
        for j, mark in enumerate(marks):
            x = x0 + j * dx
            if mark == 2:
                ax.add_patch(Circle((x, y), 0.15, facecolor=TEAL, edgecolor=TEAL))
            elif mark == 1:
                ax.add_patch(Circle((x, y), 0.15, facecolor=BG, edgecolor=TEAL, lw=1.8))
            else:
                ax.add_patch(Circle((x, y), 0.03, facecolor=GRID, edgecolor='none'))
        ax.text(x0 + 6 * dx + 0.35, y, stage, ha='center', va='center', fontsize=11, color=ORANGE, fontweight='bold')
    ax.set_aspect('equal')
    ax.add_patch(Circle((0.45, -0.1), 0.15, facecolor=TEAL, edgecolor=TEAL))
    ax.text(0.72, -0.1, 'main change', ha='left', va='center', fontsize=10.5, color=MUTED)
    ax.add_patch(Circle((2.75, -0.1), 0.15, facecolor=BG, edgecolor=TEAL, lw=1.8))
    ax.text(3.02, -0.1, 'also changes', ha='left', va='center', fontsize=10.5, color=MUTED)
    ax.text(11.0, -0.1, 'chip, cartridge, straight flow cell and battery stay as built', ha='right', va='center',
            fontsize=10.5, color=MUTED)
    save(fig, 'proj-variant-map', 'Eight design variants and the part of the reference build each one changes',
         'Grid of eight variants against six things that can change, with the build stage to repeat first. '
         'Other anions and cations: film chemistry; repeat from B2. Ionogel film: film form, and chemistry to a '
         'lesser degree; B2. Porous-framework composite: film chemistry and form; B2. Capacitive readout: '
         'electrical readout, and operating protocol to a lesser degree; B3. Stepped potential: operating '
         'protocol, and readout to a lesser degree; B3. Mixed array: an added sensor, and readout to a lesser '
         'degree; B8. Warm operation: operating protocol; B2. Active sniffing on a robot: sampling and motion, '
         'and protocol to a lesser degree; B5. In every variant the purchased chip, the cartridge, the '
         'straight-through flow cell and battery power stay as built.')


# ---------------------------------------------------------------- Integrated example: one reading, end to end
def page_code():
    """Run the code block printed on docs/integrated-example.md and return its namespace, so that the
    figure and the page cannot drift apart."""
    import contextlib
    import io
    import re
    text = (ROOT / 'docs/integrated-example.md').read_text()
    code = re.search(r'```python\n(.*?)```', text, re.S).group(1)
    printed = re.search(r'```text\n(.*?)```', text, re.S).group(1)
    space, out = {}, io.StringIO()
    with contextlib.redirect_stdout(out):
        exec(compile(code, 'integrated-example.md', 'exec'), space)
    assert out.getvalue().strip() == printed.strip(), 'the output printed on the page is out of date'
    return space


def integrated_walk():
    ns = page_code()
    slope, intercept, limit = ns['slope'], ns['intercept'], ns['limit']
    levels, means = np.array(ns['levels'], float), np.array(ns['means'])
    step = ns['steady_current'](10)
    u_fit, u_std = ns['uncertainty'](10)
    u = np.hypot(u_fit, u_std)
    t90_film = ns['t90_film']
    assert abs(step - 12.82) < 0.01 and abs(ns['K'] - 0.0954) < 0.0001 and abs(t90_film - 0.30) < 0.005
    assert abs(ns['gas_concentration'](10) - 4.09) < 0.005 and abs(ns['gas_concentration'](100) - 40.9) < 0.05
    assert abs(2 * u - 0.3) < 0.005 and abs(limit - 0.26) < 0.005 and u_fit < 0.01 and abs(u_std - 0.15) < 1e-9
    assert abs(2 * np.sqrt(0.048 ** 2 + 0.012 ** 2 + 0.148 ** 2 + 0.36 ** 2) - 0.8) < 0.03    # Module 11's budget
    assert abs(0.10 / np.sqrt(100) - 0.010) < 1e-12
    # statements in "Break it": a film five times thicker
    assert abs(step / 5 - 2.56) < 0.01 and abs(25 * t90_film - 7.6) < 0.05

    dt = 0.01
    t = np.arange(0, 60, dt)
    film = np.array([ns['film_fraction'](x) if x > 0 else 0.0 for x in t[:400]])
    film = np.concatenate([np.clip(film, 0, 1), np.ones(t.size - 400)])
    cell = 1 - np.exp(-t / ns['TAU_CELL'])
    both = np.convolve(np.gradient(cell, dt), np.gradient(film, dt))[:t.size] * dt
    both = np.cumsum(both) * dt
    assert abs(t[np.argmax(cell >= 0.99)] - 13.8) < 0.1
    rng = np.random.default_rng(6)
    ts = np.arange(0, 60, ns['DT'])
    samples = ns['BASELINE'] + step * np.interp(ts, t, both) + ns['NOISE'] * rng.standard_normal(ts.size)

    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.0), gridspec_kw={'width_ratios': [1.25, 1]})
    ax.axvspan(40, 60, color=TEAL, alpha=0.10)
    ax.text(50, 3.2, 'averaged\nfor the\nreading', color=TEAL, fontsize=10.5, ha='center', va='center')
    ax.plot(ts, samples, '.', color=MUTED, ms=3.5, label='samples every 0.2 s, 0.10 µA noise')
    ax.plot(t, ns['BASELINE'] + step * film, color=ORANGE, lw=1.8, label=f'film alone: 90 % in {t90_film:.2f} s')
    ax.plot(t, ns['BASELINE'] + step * both, color=TEAL, lw=2.2, label='gas cell, then film: 99 % in 14 s')
    ax.set(xlabel='time after the step to 10 % oxygen (s)', ylabel='current (µA)', xlim=(-2, 60), ylim=(-0.5, 15.5),
           title='The gas cell sets the pace')
    ax.grid(True, alpha=0.35)
    ax.legend(loc='lower right', fontsize=10, bbox_to_anchor=(0.98, 0.30))

    xs = np.array([0, 21.5])
    bx.plot(xs, intercept + slope * xs, color=TEAL, lw=2, label=f'fit: {slope:.2f} µA per %')
    bx.plot(levels, means, 'o', color=FG, ms=8, label='five standards')
    y0 = intercept + slope * 10
    bx.axvspan(10 - 2 * u, 10 + 2 * u, color=PURPLE, alpha=0.30)
    bx.plot([0, 10, 10], [y0, y0, 0], color=PURPLE, lw=1.6, ls=(0, (5, 3)))
    bx.text(10.9, 3.4, f'reported:\n10.0 ± {2 * u:.1f} %\n(k = 2)', color=PURPLE, fontsize=10.5, ha='left', va='center')
    bx.text(0.6, y0 + 0.7, f'reading {y0:.1f} µA', color=PURPLE, fontsize=10.5, ha='left', va='bottom')
    bx.text(21, 9.0, f'fit: ±{u_fit:.3f} %\ngas standard: ±{u_std:.2f} %\ndetection limit: {limit:.2f} %',
            color=MUTED, fontsize=10, ha='right', va='center')
    bx.set(xlabel='oxygen (% by volume)', ylabel='mean current (µA)', xlim=(0, 22), ylim=(0, 29),
           title='From current back to oxygen')
    bx.grid(True, alpha=0.35)
    bx.legend(loc='upper left', fontsize=10)
    save(fig, 'proj-integrated-walk', 'Integrated example: one synthetic oxygen reading from step response to reported value',
         'Two panels of synthetic data from the code on the integrated-example page. Left: current after a step '
         'from 0 to 10 percent oxygen. The film alone would reach 90 percent of 12.8 microamperes above '
         'baseline in 0.30 seconds; with a 3 second gas-cell flush the current comes within 1 percent after 14 '
         'seconds; samples every 0.2 seconds carry 0.10 microampere of noise, and the last 20 seconds of the '
         '60 second step are averaged. Right: mean current against oxygen for five standards at 0, 5, 10, 15 '
         'and 21 percent, with a fitted line of slope 1.28 microamperes per percent. A reading of 13.2 '
         'microamperes maps back to 10.0 percent oxygen with an expanded uncertainty of 0.3 percent, almost '
         'all of it from the 1.5 percent uncertainty of the gas standard; the fit contributes under 0.01 percent.')


if __name__ == '__main__':
    budgets()
    evidence_ladder()
    averaging_time()
    variant_map()
    integrated_walk()
