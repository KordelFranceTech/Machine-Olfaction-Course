"""Figures and "Did you know?" spots for the applications page, the design variants, the labs index
and Modules 01 and 19.

Run from the repository root:

    python3 tools/figures/visuals_applications.py              # everything
    python3 tools/figures/visuals_applications.py facts labs   # only the groups named

Charts are calculated from the equations and values on the page they sit on (or the module the page
points to), and each function asserts the numbers its caption quotes. Simulated data are seeded and
their captions say "Synthetic data". Sketches say that they are sketches.
"""
import sys

from spot import *  # noqa: F401,F403
from spot import spot, save_spot, PINK, GREEN
from style import figure, diagram, box, arrow, save

SMALL = 11
DASH = (0, (5, 3))


def _save(fig, slug, title, description):
    save(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().split('\n')))


# --------------------------------------------------------------------------- "Did you know?" spots
def fact_antenna_drone():
    """A small four-rotor craft with an insect antenna, heading upwind along a plume."""
    fig, ax = spot()
    ax.set_aspect('equal')
    ax.add_patch(Polygon([(0.55, 1.75), (4.3, 2.75), (4.3, 0.75)], facecolor=TEAL, alpha=0.16, edgecolor='none'))
    s = np.linspace(0, 1, 80)
    for k, (amp, phase) in enumerate(((0.55, 0.0), (0.2, 1.9), (0.5, 3.6))):
        y = 1.75 + (k - 1) * 0.55 * s + amp * 0.3 * s * np.sin(9 * s + phase)
        ax.plot(0.55 + 3.6 * s, y, color=TEAL, lw=1.6, alpha=0.8)
    ax.add_patch(Circle((0.55, 1.75), 0.17, facecolor=TEAL, edgecolor=TEAL))
    ax.text(0.55, 1.2, 'source', color=TEAL, fontsize=12.5, ha='center', va='center')
    cx, cy, r = 4.55, 1.75, 0.42
    for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        ax.plot([cx, cx + dx * r], [cy, cy + dy * r], color=FG, lw=2.6, solid_capstyle='round', zorder=3)
        ax.add_patch(Circle((cx + dx * r, cy + dy * r), 0.3, facecolor=BG, edgecolor=FG, linewidth=1.8, zorder=4))
    ax.add_patch(Circle((cx, cy), 0.2, facecolor=FG, edgecolor=FG, zorder=5))
    ax.plot([cx - 0.2, cx - 1.25], [cy, cy], color=ORANGE, lw=2.4, zorder=6, solid_capstyle='round')
    for k in np.linspace(0.45, 1.15, 5):
        for sign in (1, -1):
            ax.plot([cx - k, cx - k - 0.16], [cy, cy + sign * 0.24], color=ORANGE, lw=1.7, zorder=6)
    ax.text(3.6, 0.38, 'insect antenna', color=ORANGE, fontsize=12.5, ha='center', va='center')
    ax.plot([3.6, 3.62], [0.62, 1.42], color=ORANGE, lw=1.1)
    ax.add_patch(FancyArrowPatch((1.9, 3.5), (4.1, 3.5), arrowstyle='-|>', mutation_scale=16, color=MUTED, lw=2))
    ax.text(1.55, 3.5, 'wind', color=MUTED, fontsize=12.5, ha='right', va='center')
    save_spot(fig, 'fact-antenna-drone', 'A small flying robot with an insect antenna as its odour sensor',
              'A four-rotor craft seen from above carries an insect antenna at its front. It faces into the wind, '
              'towards the source of a plume that widens downwind.')


def fact_breath_compounds():
    """1,488 dots, one for each compound in the 2021 survey of healthy breath."""
    cols, rows = 48, 31
    assert cols * rows == 1488
    fig, ax = spot()
    x, y = np.meshgrid(np.linspace(0.2, 5.8, cols), np.linspace(0.12, 2.5, rows))
    ax.plot(x.ravel(), y.ravel(), 'o', color=TEAL, ms=1.9, mew=0, alpha=0.9)
    ax.text(3.0, 3.52, '1,488 compounds', color=TEAL, fontsize=16, fontweight='bold', ha='center', va='center')
    ax.text(3.0, 2.92, 'reported in healthy breath', color=FG, fontsize=12.5, ha='center', va='center')
    save_spot(fig, 'fact-breath-compounds', '1,488 compounds reported in the breath of healthy people',
              'A field of 1,488 small dots, one for each volatile organic compound that a 2021 survey of the '
              'literature lists as reported in the breath of healthy people.')


def fact_first_electronic_nose():
    """The same few broadly tuned sensors give two odours two patterns. Schematic heights, not data."""
    fig, ax = spot()
    colors = (TEAL, ORANGE, PURPLE)
    for x0, heights, name in ((0.55, (1.9, 1.1, 0.6), 'odour A'), (3.55, (0.7, 1.5, 2.0), 'odour B')):
        ax.plot([x0 - 0.15, x0 + 2.05], [0.95, 0.95], color=GRID, lw=1.5)
        for k, (h, color) in enumerate(zip(heights, colors)):
            ax.add_patch(Rectangle((x0 + 0.1 + k * 0.62, 0.95), 0.46, h, facecolor=color, edgecolor='none'))
        ax.text(x0 + 0.95, 0.5, name, color=FG, fontsize=13, ha='center', va='center')
    ax.text(3.0, 3.55, 'the same few sensors,', color=MUTED, fontsize=12.5, ha='center', va='center')
    ax.text(3.0, 3.1, 'two patterns', color=FG, fontsize=13.5, fontweight='bold', ha='center', va='center')
    save_spot(fig, 'fact-first-electronic-nose', 'A few broadly tuned sensors give each odour its own pattern',
              'Two groups of three bars. The same three sensors respond to odour A and to odour B, but with '
              'different relative heights, so the two patterns differ. Heights are schematic.')


# --------------------------------------------------------------------------- applications.md
def co2_decay():
    """Case 4: C(t) = C_out + (C_0 - C_out) exp(-lambda t), with the page's outdoor level and example rooms."""
    c_out, c0, limit = 426.0, 1500.0, 1000.0           # ppm: outdoors (page), an example start, the page's threshold
    rates = ((0.5, ORANGE), (1.0, TEAL), (2.0, BLUE))  # air changes per hour: examples
    t = np.linspace(0, 4, 400)

    def level(rate, hours):
        return c_out + (c0 - c_out) * np.exp(-rate * hours)

    below = [np.log((c0 - c_out) / (limit - c_out)) / rate * 60 for rate, _ in rates]
    assert [round(v) for v in below] == [75, 38, 19] and round(np.log(2) * 60) == 42

    fig, axes = figure(1, 2, size=(11, 4.6))
    ax = axes[0]
    ax.fill_between(t, level(0.8, t), level(1.2, t), color=TEAL, alpha=0.22, lw=0)
    for rate, color in rates:
        ax.plot(t, level(rate, t), color=color)
    ax.axhline(c_out, color=MUTED, lw=1.3, ls=':')
    ax.axhline(limit, color=MUTED, lw=1.3, ls=DASH)
    ax.text(3.95, c_out - 30, 'outdoors, 426 ppm', color=MUTED, fontsize=SMALL, ha='right', va='top')
    ax.text(3.95, limit + 28, '1,000 ppm', color=MUTED, fontsize=SMALL, ha='right')
    ax.text(2.55, level(0.5, 2.55) + 50, 'λ = 0.5 per hour', color=ORANGE, fontsize=SMALL, ha='left')
    ax.text(1.42, level(1.0, 1.42) + 55, '1 per hour', color=TEAL, fontsize=SMALL, ha='left')
    ax.text(0.2, level(2.0, 0.2) - 290, '2 per\nhour', color=BLUE, fontsize=SMALL, ha='center', va='center')
    ax.text(3.9, 1400, 'at 1 per hour the excess\nover outdoors halves\nevery 42 min', color=TEAL, fontsize=SMALL,
            ha='right', va='center', linespacing=1.35)
    ax.set(xlim=(0, 4), ylim=(300, 1600), xlabel='time after the room empties (h)', ylabel='CO₂ (ppm)',
           title='The room clears')
    ax.grid(True, lw=0.6)

    ax = axes[1]
    ax.fill_between(t, level(0.8, t) - c_out, level(1.2, t) - c_out, color=TEAL, alpha=0.22, lw=0)
    for rate, color in rates:
        ax.plot(t, level(rate, t) - c_out, color=color)
    ax.set_yscale('log')
    ax.set(xlim=(0, 4), ylim=(8, 1500), xlabel='time after the room empties (h)', ylabel='CO₂ above outdoors (ppm)',
           title='On a log axis, the slope is −λ')
    ax.set_yticks([10, 100, 1000])
    ax.set_yticklabels(['10', '100', '1,000'])
    ax.text(3.9, 1000, 'band: λ = 1 per hour ± 20 %', color=TEAL, fontsize=SMALL, ha='right', va='center')
    ax.grid(True, lw=0.6)
    _save(fig, 'applications-co2-decay', 'Carbon dioxide in an emptied room at three air-change rates',
          'Two panels calculated from the decay equation with 426 parts per million outdoors and a start of 1,500. '
          'Left: carbon dioxide against time for air-change rates of 0.5, 1 and 2 per hour; the level falls below '
          '1,000 parts per million after 75, 38 and 19 minutes. Right: the excess over outdoors on a logarithmic '
          'axis, where each curve is a straight line whose slope is minus the air-change rate. A shaded band '
          'marks 1 per hour plus or minus 20 percent.')


INSIDE_RAW, INSIDE_CORRECTED = 31, 98   # percent of week-2 hours inside the band; the page's caption quotes both


def weather_baseline():
    """Case 8: a baseline that follows the weather, and a correction fitted in week 1 and tested in week 2. Synthetic."""
    rng = np.random.default_rng(8)
    hours = np.arange(14 * 24)
    days = hours / 24

    def slow(scale, memory=0.97):
        out = np.zeros(hours.size)
        for k in range(1, hours.size):
            out[k] = memory * out[k - 1] + rng.normal(0, scale)
        return out

    temp = 12 + 5 * np.sin(2 * np.pi * (hours - 9) / 24) + slow(0.55)
    humid = np.clip(72 - 2.4 * (temp - 12) + slow(1.2), 20, 100)
    drift = 0.001 * days                                 # what no weather record can explain
    reading = 1.0 + 0.008 * (temp - 12) - 0.002 * (humid - 72) + drift + rng.normal(0, 0.004, hours.size)
    week1, week2 = hours < 7 * 24, hours >= 7 * 24
    design = np.column_stack([np.ones(hours.size), temp, humid])
    coef = np.linalg.lstsq(design[week1], reading[week1], rcond=None)[0]
    raw = reading - reading[week1].mean()
    corrected = reading - design @ coef
    band = 0.02
    inside_raw = round(100 * np.mean(np.abs(raw[week2]) <= band))
    inside_cor = round(100 * np.mean(np.abs(corrected[week2]) <= band))
    assert (inside_raw, inside_cor) == (INSIDE_RAW, INSIDE_CORRECTED), (inside_raw, inside_cor)

    fig, axes = figure(2, 1, size=(10, 5.6), sharex=True, gridspec_kw={'height_ratios': [1, 1.5]})
    ax = axes[0]
    ax.plot(days, temp, color=ORANGE, lw=1.8)
    ax.set_ylabel('temperature (°C)', color=ORANGE)
    ax.tick_params(axis='y', colors=ORANGE)
    twin = ax.twinx()
    twin.plot(days, humid, color=BLUE, lw=1.8)
    twin.set_ylabel('humidity (%)', color=BLUE)
    twin.tick_params(axis='y', colors=BLUE)
    twin.spines[:].set_color(GRID)
    ax.set_title('Two weeks outdoors: the weather, and what it does to a baseline')
    ax.grid(True, lw=0.6)

    ax = axes[1]
    ax.axhspan(-band, band, color=TEAL, alpha=0.12, lw=0)
    for edge in (-band, band):
        ax.axhline(edge, color=TEAL, lw=1.1, ls=DASH)
    ax.plot(days, raw, color=MUTED, lw=1.5, label='baseline as logged')
    ax.plot(days, corrected, color=TEAL, lw=1.8, label='after the correction')
    ax.axvline(7, color=FG, lw=1.2, ls=':')
    ax.text(3.5, 0.158, 'week 1: fit the correction', color=FG, fontsize=SMALL, ha='center')
    ax.text(10.5, 0.158, 'week 2: test it, unchanged', color=FG, fontsize=SMALL, ha='center')
    ax.annotate('band declared beforehand', (7.9, band), (8.3, -0.118), color=TEAL, fontsize=SMALL, ha='left', va='center')
    ax.set(xlim=(0, 14), ylim=(-0.14, 0.18), xlabel='day', ylabel='baseline − week-1 mean\n(arbitrary units)')
    ax.set_xticks(range(0, 15, 2))
    ax.legend(loc='lower left', ncol=2, frameon=False, fontsize=SMALL)
    ax.grid(True, lw=0.6)
    _save(fig, 'applications-weather-baseline', 'A baseline that follows the weather, corrected in week 1 and tested in week 2',
          'Synthetic two-week outdoor record. Top: temperature swings by about ten degrees each day while humidity '
          'moves the opposite way. Bottom: the logged baseline follows the weather and leaves a band declared '
          f'beforehand; in week 2 it is inside the band for {inside_raw} percent of hours. A correction for '
          'temperature and humidity fitted on week 1 alone and applied unchanged to week 2 keeps the baseline '
          f'inside the band for {inside_cor} percent of hours.')



def wilson(k, n, z=1.96):
    """95 % Wilson interval of k successes in n trials, as fractions."""
    p, d = k / n, 1 + z * z / n
    centre, half = (p + z * z / (2 * n)) / d, z * np.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return centre - half, centre + half


def pass_marks():
    """The counts in the capstone ideas of cases 2, 6 and 7, each with its 95 % Wilson interval."""
    rows = [('Case 2', 'the stranger is flagged in 9 of 10 trials', 9, 10, TEAL),
            ('Case 6', '8 of 10 low samples exceed the critical value', 8, 10, TEAL),
            ('Case 6', '2 of 10 blanks exceed it', 2, 10, ORANGE),
            ('Case 7', '17 of 20 surrogate samples are found', 17, 20, TEAL),
            ('Case 7', '1 of 20 blanks raises an alarm', 1, 20, ORANGE),
            ('For scale', '90 correct of 100 (Module 12)', 90, 100, MUTED)]
    found = {(k, n): tuple(round(100 * v) for v in wilson(k, n)) for _, _, k, n, _ in rows}
    assert found == {(9, 10): (60, 98), (8, 10): (49, 94), (2, 10): (6, 51), (17, 20): (64, 95),
                     (1, 20): (1, 24), (90, 100): (83, 94)}, found
    fig, ax = figure(size=(10, 4.9))
    for r, (case, text, k, n, color) in enumerate(rows):
        y = len(rows) - 1 - r
        lo, hi = (100 * v for v in wilson(k, n))
        if r % 2 == 0:
            ax.axhspan(y - 0.5, y + 0.5, color=GRID, alpha=0.22, lw=0)
        ax.plot([lo, hi], [y, y], color=color, lw=7, alpha=0.45, solid_capstyle='butt')
        ax.plot([100 * k / n], [y], 'o', color=color, ms=11, mec=BG, mew=1.5)
        ax.text(-118, y, case, color=FG if color is not MUTED else MUTED, fontsize=12, fontweight='bold', va='center')
        ax.text(-96, y, text, color=FG if color is not MUTED else MUTED, fontsize=12, va='center')
        ax.text(104, y, f'{round(lo)}–{round(hi)} %', color=color, fontsize=12, va='center', ha='left')
    ax.set(xlim=(-120, 122), ylim=(-0.6, len(rows) - 0.4), xlabel='share of trials (%)')
    ax.set_xticks([0, 25, 50, 75, 100])
    ax.set_yticks([])
    ax.xaxis.set_label_coords(0.702, -0.12)
    ax.text(0.008, -0.12, 'dot: the count  ·  bar: its 95 % Wilson interval', transform=ax.transAxes, color=MUTED,
            fontsize=SMALL, ha='left', va='center')
    for side in ('top', 'right', 'left'):
        ax.spines[side].set_visible(False)
    ax.plot([0, 0], [-0.6, len(rows) - 0.4], color=GRID, lw=1)
    ax.plot([100, 100], [-0.6, len(rows) - 0.4], color=GRID, lw=1)
    ax.set_title('A pass mark is a count, and a count has an interval')
    _save(fig, 'applications-pass-marks', 'The pass marks of three capstone ideas with their 95 percent Wilson intervals',
          'Six rows, each a count shown as a dot with its 95 percent Wilson interval as a bar. Case 2, 9 of 10: 60 to '
          '98 percent. Case 6, 8 of 10 low samples: 49 to 94 percent. Case 6, 2 of 10 blanks: 6 to 51 percent. Case 7, '
          '17 of 20 samples: 64 to 95 percent. Case 7, 1 of 20 blanks: 1 to 24 percent. For scale, 90 of 100: 83 to '
          '94 percent.')


# --------------------------------------------------------------------------- derivative-projects.md
def gel_on_edge():
    """Variant 2: what the first test looks for. A sketch of the purchased chip from the side, not to scale."""
    fig, ax = diagram('Variant 2: what an hour on edge can change', size=(10, 4.7), xlim=(0, 10), ylim=(0, 4.7))
    ax.set_aspect('equal')
    u = np.linspace(-1, 1, 60)
    even = 0.26 * (1 - u ** 6)                                   # film thickness along the chip
    slumped = 0.07 + 0.5 * np.exp(-((u + 0.62) / 0.3) ** 2)      # thin at the top, a bead at the lower end

    def flat(cx, cy, profile, color, mesh):
        ax.add_patch(Rectangle((cx - 1.25, cy - 0.16), 2.5, 0.16, facecolor=GRID, edgecolor=MUTED, linewidth=1.2))
        ax.add_patch(Polygon([(cx - 1, cy), *zip(cx + u, cy + profile), (cx + 1, cy)], facecolor=color, alpha=0.55, edgecolor=color, linewidth=1.6))
        if mesh:
            for k in np.linspace(-0.8, 0.8, 9):
                ax.plot([cx + k, cx + k], [cy, cy + np.interp(k, u, profile)], color=BG, lw=1.0)

    def on_edge(cx, cy, profile, color, mesh):
        ax.add_patch(Rectangle((cx - 0.16, cy - 1.25), 0.16, 2.5, facecolor=GRID, edgecolor=MUTED, linewidth=1.2))
        ax.add_patch(Polygon([(cx, cy - 1), *zip(cx + profile, cy + u), (cx, cy + 1)], facecolor=color, alpha=0.55, edgecolor=color, linewidth=1.6))
        if mesh:
            for k in np.linspace(-0.8, 0.8, 9):
                ax.plot([cx, cx + np.interp(k, u, profile)], [cy + k, cy + k], color=BG, lw=1.0)

    for cx, color, name, note, edge_profile, mesh in (
            (2.6, ORANGE, 'Neat ionic liquid', 'free to creep downhill:\nthickness is no longer even', slumped, False),
            (7.4, TEAL, 'Ionogel', 'the polymer scaffold holds\nthe liquid where it was cast', even, True)):
        ax.text(cx, 4.35, name, color=color, fontsize=14, fontweight='bold', ha='center', va='center')
        flat(cx - 0.95, 2.35, even, color, mesh)
        ax.text(cx - 0.95, 1.8, 'lying flat', color=MUTED, fontsize=SMALL, ha='center', va='center')
        on_edge(cx + 1.25, 2.6, edge_profile, color, mesh)
        ax.text(cx + 1.25, 1.02, 'on its edge', color=MUTED, fontsize=SMALL, ha='center', va='center')
        ax.text(cx, 0.4, note, color=FG, fontsize=SMALL, ha='center', va='center', linespacing=1.35)
    ax.plot([5, 5], [0.1, 4.5], color=GRID, lw=1.2)
    arrow(ax, (4.72, 3.75), (4.72, 2.75), color=MUTED)
    ax.text(4.72, 3.95, 'gravity', color=MUTED, fontsize=SMALL, ha='center', va='center')
    ax.text(0.1, 3.3, 'film on the\npurchased chip,\nside view', color=MUTED, fontsize=SMALL, ha='left', va='center', linespacing=1.3)
    _save(fig, 'proj-gel-on-edge', 'A neat ionic-liquid film and an ionogel film, lying flat and on edge',
          'Sketch, not to scale, of a film on a flat purchased electrode chip seen from the side. Lying flat, a neat '
          'ionic-liquid film and an ionogel film look the same. Stood on edge, the neat liquid is free to creep '
          'downhill, so it thins at the top and gathers at the lower end, while the gel keeps the even thickness it '
          'was cast with.')


def warm_speed():
    """Variant 7: the speed gained by warming, from the two viscosities of Module 10 and D proportional to T/eta."""
    t25, t50, eta25, eta50 = 298.15, 323.15, 32.5, 15.0        # K, K, mPa.s, mPa.s
    slope = np.log(eta25 / eta50) / (1 / t25 - 1 / t50)        # Arrhenius curve through the two values

    def gain(celsius):
        kelvin = np.asarray(celsius) + 273.15
        eta = eta25 * np.exp(slope * (1 / kelvin - 1 / t25))
        return (kelvin / t25) * (eta25 / eta)

    assert [round(float(gain(c)), 1) for c in (25, 35, 45, 50)] == [1.0, 1.4, 2.0, 2.3]
    fig, ax = figure(size=(10, 4.5))
    cool, hot = np.linspace(25, 50, 100), np.linspace(50, 56, 30)
    ax.axvspan(50, 56, color=RED, alpha=0.10, lw=0)
    ax.axvline(50, color=RED, lw=1.4, ls=DASH)
    ax.plot(cool, gain(cool), color=TEAL)
    ax.plot(hot, gain(hot), color=TEAL, ls=':', lw=2)
    for c in (25, 35, 45):
        ax.plot([c], [gain(c)], 'o', color=TEAL, ms=10, mec=BG, mew=1.5)
        ax.text(c, float(gain(c)) + 0.17, f'× {float(gain(c)):.1f}', color=TEAL, fontsize=12.5, fontweight='bold', ha='center')
    ax.plot([50], [gain(50)], 'o', color=ORANGE, ms=10, mec=BG, mew=1.5)
    ax.text(49.5, float(gain(50)) + 0.17, '× 2.3', color=ORANGE, fontsize=12.5, fontweight='bold', ha='right')
    ax.text(25, 0.72, 'viscosity\n32.5 mPa·s', color=MUTED, fontsize=SMALL, ha='center', va='center', linespacing=1.3)
    ax.text(49.5, 1.72, 'about\n15 mPa·s', color=MUTED, fontsize=SMALL, ha='right', va='center', linespacing=1.3)
    ax.text(53, 0.72, 'above the\n50 °C limit', color=RED, fontsize=SMALL, ha='center', va='center', linespacing=1.3)
    ax.text(26.5, 2.62, 'Gained: speed, as viscosity falls.\nLost: signal, as vapours dissolve less.\n'
            'The first test measures both\nat 25, 35 and 45 °C.', color=FG, fontsize=11.5, ha='left', va='center', linespacing=1.45)
    ax.set(xlim=(22, 56), ylim=(0.4, 3.2), xlabel='film temperature (°C)', ylabel='speed of diffusion,\nrelative to 25 °C',
           title='Variant 7: what warming an [EMIM][NTf₂] film should gain')
    ax.set_xticks([25, 30, 35, 40, 45, 50, 55])
    ax.grid(True, lw=0.6)
    _save(fig, 'proj-warm-speed', 'Estimated speed gain of a warmed ionic-liquid film between 25 and 50 degrees Celsius',
          'A curve calculated from two viscosities of the ionic liquid EMIM NTf2, 32.5 millipascal seconds at 25 '
          'degrees Celsius and about 15 at 50, joined by an Arrhenius curve, with the diffusion coefficient taken as '
          'proportional to temperature over viscosity. Diffusion is 1.4 times faster at 35 degrees, 2.0 times at 45 '
          'and 2.3 times at 50, the course limit. The signal lost because vapours dissolve less in a warm film is '
          'not calculated: the first test measures it.')


def network_space_time():
    """Variant 11: which places and times three fixed units and one moving unit sample. A schematic."""
    fig, ax = figure(size=(10, 5.0))
    fixed = (2.0, 5.0, 8.0)
    for k, x in enumerate(fixed):
        ax.plot([x, x], [0, 8], color=TEAL, lw=3)
    t = np.linspace(0, 8, 400)
    rover = np.where(t <= 4, 0.5 + 9 * t / 4, 9.5 - 9 * (t - 4) / 4)
    ax.plot(rover, t, color=ORANGE, lw=3)
    events = [(3.0, 4 * 2.5 / 9, 'caught by the\nmoving unit only', ORANGE, 0.0, 1.05, 'center'),
              (3.0, 4.6, 'missed\nby both', MUTED, 0.7, 0.0, 'left'),
              (8.0, 6.0, 'caught by the\nnetwork only', TEAL, 0.75, 0.0, 'left')]
    theta = np.linspace(0, 2 * np.pi, 80)
    for x, y, text, color, dx, dy, ha in events:
        ax.fill(x + 0.5 * np.cos(theta), y + 0.5 * np.sin(theta), facecolor=PURPLE, alpha=0.35, edgecolor=PURPLE, linewidth=1.6)
        ax.text(x + dx, y + dy, text, color=color if color is not MUTED else FG, fontsize=SMALL, ha=ha, va='center', linespacing=1.3)
    for x, y, text, *_ in events:                           # each label states what the geometry gives
        on_fixed = any(abs(x - f) < 0.5 for f in fixed)
        on_rover = bool(np.any((rover - x) ** 2 + (t - y) ** 2 < 0.25))
        assert (on_fixed, on_rover) == {'caught by the\nmoving unit only': (False, True), 'missed\nby both': (False, False),
                                        'caught by the\nnetwork only': (True, False)}[text]
    ax.text(2.0, 8.25, 'fixed unit', color=TEAL, fontsize=12, ha='center', fontweight='bold')
    ax.text(5.0, 8.25, 'fixed unit', color=TEAL, fontsize=12, ha='center', fontweight='bold')
    ax.text(8.0, 8.25, 'fixed unit', color=TEAL, fontsize=12, ha='center', fontweight='bold')
    ax.text(6.2, 2.05, 'one moving unit', color=ORANGE, fontsize=12, ha='left', va='center', fontweight='bold')
    ax.text(8.85, 0.9, 'a short event\nat one place', color=PURPLE, fontsize=SMALL, ha='left', va='center', linespacing=1.3)
    ax.fill(8.55 + 0.2 * np.cos(theta), 0.9 + 0.2 * np.sin(theta), facecolor=PURPLE, alpha=0.35, edgecolor=PURPLE, linewidth=1.4)
    ax.set(xlim=(0, 10), ylim=(0, 8.8), xlabel='position along the site', ylabel='time')
    ax.set_xticks([])
    ax.set_yticks([])
    for side in ('top', 'right'):
        ax.spines[side].set_visible(False)
    ax.set_title('Variant 11: where and when each design samples')
    _save(fig, 'proj-network-space-time', 'Where and when three fixed units and one moving unit sample',
          'A schematic with position along the site on the horizontal axis and time on the vertical axis. Three fixed '
          'units are vertical lines: one place each, at all times. One moving unit is a zigzag line that crosses the '
          'whole site twice: every place, each at a different time. Three short events are drawn as discs. One lies on '
          'the path of the moving unit only, one on the line of a fixed unit only, and one is missed by both.')


# --------------------------------------------------------------------------- modules/19-multimodal-fusion.md
def what_gas_lacks():
    """The three gaps in a gas reading that open Module 19: continuity, timeliness and bearing."""
    rng = np.random.default_rng(19)
    fig, axes = figure(1, 3, size=(11.4, 4.1))

    ax = axes[0]                                                # whiffs and blanks at a fixed point: synthetic
    dt = 0.05
    t = np.arange(0, 60, dt)
    c = np.zeros(t.size)
    start = 0.0
    while True:
        start += rng.exponential(7.0)
        if start >= 58:
            break
        width = rng.uniform(0.25, 0.7)
        c += rng.uniform(0.4, 1.0) * np.exp(-0.5 * ((t - start) / width) ** 2)
    blank = round(100 * np.mean(c < 0.05 * c.max()))
    assert blank == 75, blank
    ax.fill_between(t, 0, c, color=TEAL, alpha=0.35, lw=0)
    ax.plot(t, c, color=TEAL, lw=1.8)
    ax.text(30, 1.45, f'below 5 % of the largest\nwhiff for {blank} % of the minute', color=FG, fontsize=SMALL, ha='center',
            va='center', linespacing=1.35)
    ax.set(xlim=(0, 60), ylim=(0, 1.65), xlabel='time at one point (s)', ylabel='vapour at the inlet', title='Continuity: mostly blanks')
    ax.set_yticks([])

    ax = axes[1]                                                # transit, then the film's 2.5 s
    transit, t90 = 4.0, 2.5                                     # s: an example transit; the film's share from the page
    tau = t90 / np.log(10)
    time = np.linspace(-1, 10, 500)
    film = np.where(time > transit, 1 - np.exp(-(time - transit) / tau), 0.0)
    assert abs(float(np.interp(transit + t90, time, film)) - 0.9) < 0.005
    ax.plot([-1, 0, 0, 10], [0, 0, 1, 1], color=MUTED, lw=1.8, ls=DASH)
    ax.plot(time, film, color=ORANGE)
    ax.plot([transit + t90], [0.9], 'o', color=ORANGE, ms=8, mec=BG)
    for x0, x1, y, text in ((0, transit, 0.45, 'transit'), (transit, transit + t90, 0.45, 'film,\n2.5 s')):
        ax.add_patch(FancyArrowPatch((x0, y), (x1, y), arrowstyle='<|-|>', mutation_scale=12, color=FG, lw=1.4))
        ax.text((x0 + x1) / 2, y - 0.09, text, color=FG, fontsize=SMALL, ha='center', va='top', linespacing=1.3)
    ax.text(0.3, 1.1, 'leaves the source', color=MUTED, fontsize=SMALL, ha='left', va='center')
    ax.text(9.8, 0.72, 'the\nreading', color=ORANGE, fontsize=SMALL, ha='right', va='center', linespacing=1.3)
    ax.set(xlim=(-1, 10), ylim=(-0.05, 1.4), xlabel='time since the vapour left (s)', title='Timeliness: seconds late')
    ax.set_yticks([])

    ax = axes[2]                                                # one number has no direction
    ax.set(xlim=(-2, 2), ylim=(-2.1, 2.1), title='Bearing: none')
    ax.set_aspect('equal')
    ax.axis('off')
    for angle in np.arange(0, 360, 45):
        a = np.deg2rad(angle)
        ax.add_patch(FancyArrowPatch((0.55 * np.cos(a), 0.55 * np.sin(a)), (1.25 * np.cos(a), 1.25 * np.sin(a)),
                                     arrowstyle='-|>', mutation_scale=12, color=GRID, lw=1.8))
        ax.text(1.6 * np.cos(a), 1.6 * np.sin(a), '?', color=PURPLE, fontsize=15, fontweight='bold', ha='center', va='center')
    ax.add_patch(Circle((0, 0), 0.36, facecolor=BG, edgecolor=TEAL, linewidth=2.2))
    ax.text(0, 0, 'hit', color=TEAL, fontsize=SMALL, fontweight='bold', ha='center', va='center')
    ax.text(0, -2.05, 'the source could lie any way', color=FG, fontsize=SMALL, ha='center', va='center')
    _save(fig, 'm19-what-gas-lacks', 'Three things a gas reading alone does not give: continuity, timeliness and bearing',
          'Three panels. Left, synthetic: vapour at a fixed point over one minute arrives as a few short whiffs and is '
          f'below 5 percent of the largest whiff for {blank} percent of the time. Centre: vapour that leaves a source '
          'reaches the inlet after a transit time, 4 seconds in this example, and the film reading reaches 90 percent '
          'about 2.5 seconds later. Right: a single hit with question marks in eight directions, because one number '
          'carries no direction.')
    return blank


# --------------------------------------------------------------------------- labs/index.md
def labs_gallery_sketch():
    """One thumbnail for each lab: the shape of its main plot. Sketches drawn here, not the labs' output."""
    rng = np.random.default_rng(11)
    names = ['01 Units', '02 Transport', '03 Impedance', '04 Calibration', '05 Arrays', '06 Drift',
             '07 Plume timing', '08 Capstone', '09 Search', '10 Ratings', '11 Fusion']
    index = (ROOT / 'docs/labs/index.md').read_text()
    assert all(f'[{n:02d} · ' in index for n in range(1, 12)) and '[12 · ' not in index
    fig, axes = figure(2, 6, size=(11.4, 4.3))
    cells = axes.ravel()
    for ax, name in zip(cells, names):
        ax.set_title(name, fontsize=11.5, pad=5)
        ax.set_xticks([])
        ax.set_yticks([])
    x = np.linspace(0, 1, 120)

    ax = cells[0]                                               # rates on a logarithmic axis
    for k, (length, color) in enumerate(((0.9, TEAL), (0.62, BLUE), (0.35, ORANGE), (0.18, PURPLE))):
        ax.barh(3 - k, length, color=color, height=0.55)
    ax.set(xlim=(0, 1), ylim=(-0.6, 3.6))
    ax = cells[1]                                               # a film answers a step; a stored sample decays
    ax.plot(x, 1 - np.exp(-x / 0.18), color=TEAL)
    ax.plot(x, 0.85 * np.exp(-x / 0.6), color=ORANGE)
    ax.set(xlim=(0, 1), ylim=(0, 1.1))
    ax = cells[2]                                               # impedance against frequency
    f = np.logspace(0, 5, 120)
    for r, color in ((1.0, TEAL), (1.6, BLUE), (2.6, PURPLE), (4.2, ORANGE), (6.8, RED)):
        ax.plot(np.log10(f), np.log10(np.hypot(r * 1e3, 1 / (2 * np.pi * f * 2e-6 / r))), color=color, lw=2)
    ax = cells[3]                                               # blanks under a critical value
    blanks = rng.normal(0, 1, 20)
    ax.plot(np.arange(20), blanks, 'o', color=TEAL, ms=4.5)
    ax.axhline(1.9, color=ORANGE, lw=1.6, ls=DASH)
    ax.set(xlim=(-1.5, 20.5), ylim=(-3, 3.2))
    ax = cells[4]                                               # a thin streak of errors
    a = rng.normal(0, 1, 90)
    ax.plot(a, -0.9 * a + rng.normal(0, 0.13, 90), '.', color=BLUE, ms=6, alpha=0.8)
    ax.set(xlim=(-3, 3), ylim=(-3, 3))
    ax = cells[5]                                               # gains that drift by day
    for slope, color in ((-0.05, TEAL), (-0.22, BLUE), (-0.4, ORANGE), (0.12, PURPLE)):
        ax.plot(np.arange(8), 1 + slope * np.arange(8) / 7 + rng.normal(0, 0.012, 8), '-o', color=color, ms=3.5, lw=1.8)
    ax.set(ylim=(0.5, 1.2))
    ax = cells[6]                                               # the same whiffs at two inlets, one late
    whiffs = sum(h * np.exp(-0.5 * ((x - m) / 0.035) ** 2) for h, m in ((1.0, 0.2), (0.6, 0.47), (0.85, 0.72)))
    ax.plot(x, whiffs + 1.25, color=TEAL)
    ax.plot(x + 0.08, whiffs, color=ORANGE)
    ax.set(xlim=(0, 1), ylim=(-0.15, 2.5))
    ax = cells[7]                                               # a budget against a limit
    for row, parts in enumerate(((0.3, 0.25, 0.2), (0.3, 0.5, 0.35), (0.15, 0.25, 0.1), (0.45, 0.25, 0.2))):
        left = 0.0
        for part, color in zip(parts, (TEAL, BLUE, ORANGE)):
            ax.barh(3 - row, part, left=left, color=color, height=0.55)
            left += part
    ax.axvline(0.95, color=RED, lw=1.6, ls=DASH)
    ax.set(xlim=(0, 1.3), ylim=(-0.6, 3.6))
    ax = cells[8]                                               # a search path in a plume
    ax.add_patch(Polygon([(0.08, 0.5), (1.0, 0.92), (1.0, 0.08)], facecolor=TEAL, alpha=0.2, edgecolor='none'))
    ax.plot([0.95, 0.78, 0.7, 0.55, 0.47, 0.33, 0.25, 0.1], [0.3, 0.72, 0.36, 0.64, 0.4, 0.58, 0.46, 0.5], color=ORANGE, lw=1.8)
    ax.plot([0.08], [0.5], 'o', color=TEAL, ms=7)
    ax.set(xlim=(0, 1.03), ylim=(0, 1))
    ax = cells[9]                                               # fifteen pairs in two spaces
    d = rng.uniform(0.1, 1, 15)
    ax.plot(d, 0.75 * d + rng.normal(0, 0.12, 15) + 0.1, 'o', color=PURPLE, ms=5)
    ax.set(xlim=(0, 1.1), ylim=(0, 1.1))
    ax = cells[10]                                              # a belief on a grid
    gx, gy = np.meshgrid(np.arange(9), np.arange(6))
    belief = np.exp(-((gx - 6) ** 2 + (gy - 3.4) ** 2) / 5.0) + 0.5 * np.exp(-((gx - 2) ** 2 + (gy - 1.5) ** 2) / 2.5)
    ax.imshow(belief, cmap='viridis', origin='lower', aspect='auto')
    ax = cells[11]
    ax.axis('off')
    ax.text(0.5, 0.5, 'Sketches.\nRun a notebook\nfor the real plot\nand its numbers.', transform=ax.transAxes, color=MUTED,
            fontsize=11.5, ha='center', va='center', linespacing=1.45)
    _save(fig, 'labs-plot-gallery', 'A sketch of the main plot of each of the eleven labs',
          'Eleven thumbnail sketches, not data. Lab 01: bars of four rates. Lab 02: a rising step response and a '
          'decaying stored sample. Lab 03: impedance falling with frequency for five films. Lab 04: twenty blanks '
          'under a critical value. Lab 05: a thin diagonal streak of errors. Lab 06: four gains drifting by day. '
          'Lab 07: the same whiffs at two inlets, one late. Lab 08: stacked budgets against a limit. Lab 09: a search '
          'path zigzagging up a plume. Lab 10: a scatter of pairs in two spaces. Lab 11: a belief on a grid.')


GROUPS = {
    'facts': (fact_antenna_drone, fact_breath_compounds, fact_first_electronic_nose),
    'applications': (co2_decay, weather_baseline, pass_marks),
    'variants': (gel_on_edge, warm_speed, network_space_time),
    'module19': (what_gas_lacks,),
    'labs': (labs_gallery_sketch,),
}

if __name__ == '__main__':
    wanted = sys.argv[1:] or list(GROUPS)
    for name in wanted:
        for draw in GROUPS[name]:
            draw()
