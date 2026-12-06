"""Figures and "Did you know?" spots for the long text stretches of ten module and lab pages.

Run from the repository root:

    python3 tools/figures/visuals_modules.py

Charts are calculated from the equations and values on the page they sit on; each function asserts the
numbers the page quotes. Simulated data are seeded and their captions say "Synthetic data".
"""
from spot import *  # noqa: F401,F403
from spot import spot, save_spot, PINK, GREEN
from style import figure, diagram, box, arrow, save


def _save(fig, slug, title, description):
    save(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().split('\n')))


# --------------------------------------------------------------------------- Module 03
def steady_current():
    """What i_ss = nFADKc_g/L says, with the worked example's values."""
    F, A, D, L0, K = 96485.0, 1.26e-5, 7.3e-10, 27e-6, 0.095
    KC_AIR = 0.82                      # mol/m3 in the film under air, 21 % oxygen

    def current(percent, thickness):   # microamps
        return F * A * D * KC_AIR * (percent / 21.0) / thickness * 1e6

    film, gas = L0 / (D * K), 1e-3 / 2e-5
    assert round(current(21, L0)) == 27 and round(current(1, L0), 1) == 1.3
    assert round(film / 1e5, 1) == 3.9 and gas == 50 and round(film / gas, -3) == 8000

    fig, axes = figure(1, 3, size=(11.6, 4.3), gridspec_kw={'width_ratios': [1, 1, 0.8]})
    ax = axes[0]
    pct = np.linspace(0, 21, 50)
    ax.plot(pct, current(pct, L0), color=TEAL)
    ax.plot([21], [current(21, L0)], 'o', color=TEAL, ms=9, mec=BG)
    ax.annotate('air, 21 %:\n27 µA', (21, current(21, L0)), (11.2, 25.2), color=FG, fontsize=11.5, ha='center',
                va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.text(11.5, 6.0, 'slope: 1.3 µA\nper percent', color=TEAL, fontsize=11.5, ha='left', va='center')
    ax.set(xlim=(0, 22.5), ylim=(0, 30), xlabel='oxygen in the gas (%)', ylabel='steady current (µA)',
           title='Linear in concentration')
    ax.set_xticks([0, 5, 10, 15, 20])
    ax.grid(True, lw=0.6)

    ax = axes[1]
    thick = np.linspace(10, 140, 200)
    ax.plot(thick, current(21, thick * 1e-6), color=ORANGE)
    ax.plot([27], [current(21, L0)], 'o', color=ORANGE, ms=9, mec=BG)
    ax.annotate('27 µm film:\n27 µA in air', (27, current(21, L0)), (72, 44), color=FG, fontsize=11.5, ha='center',
                va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.text(84, 17.5, 'half the thickness,\ntwice the current', color=ORANGE, fontsize=11.5, ha='center', va='center')
    ax.set(xlim=(0, 145), ylim=(0, 78), xlabel='film thickness L (µm)', ylabel='steady current in air (µA)',
           title='Inverse in thickness')
    ax.grid(True, lw=0.6)

    ax = axes[2]
    ax.bar([0, 1], [film, gas], color=[TEAL, BLUE], width=0.58)
    ax.set_yscale('log')
    ax.set(ylim=(10, 4e6), xlim=(-0.6, 1.6), ylabel='resistance to transport (s/m)', title='The film sets the pace')
    ax.set_xticks([0, 1])
    ax.set_xticklabels(['film', 'still gas\nlayer'], fontsize=12)
    ax.text(0, film * 1.5, '3.9 × 10⁵', ha='center', color=TEAL, fontsize=11.5)
    ax.text(1, gas * 1.5, '50', ha='center', color=BLUE, fontsize=11.5)
    ax.text(1, 3.2e3, '8,000 times\nsmaller: flow\ndoes not matter', ha='center', va='center', color=FG, fontsize=11)
    ax.grid(True, axis='y', lw=0.6)
    _save(fig, 'm03-steady-current', 'What the steady-current equation says',
          'Three panels calculated for oxygen on the reference build. Left: steady current against oxygen in the '
          'gas, a straight line through zero with a slope of 1.3 microamps per percent, reaching 27 microamps in '
          'air. Centre: steady current in air against film thickness, falling as one over thickness; a 27 '
          'micrometre film gives 27 microamps. Right: resistance to transport on a logarithmic axis, 390,000 '
          'seconds per metre for the film and 50 for the still gas layer, a ratio of 8,000.')


# --------------------------------------------------------------------------- Module 06
def excitations():
    """Potential against time for the four excitations named on the page. Schematic, not data."""
    fig, axes = figure(2, 2, size=(10.6, 6.5))

    def note(ax, text, color):
        ax.text(0.97, 0.06, text, transform=ax.transAxes, ha='right', va='bottom', color=color, fontsize=11.5)

    ax = axes[0, 0]
    ax.plot([-1.5, 0, 0, 6], [0, 0, -1.25, -1.25], color=TEAL, solid_joinstyle='miter')
    ax.set(xlim=(-1.5, 6), ylim=(-1.75, 0.45), xlabel='time (s)', title='Chronoamperometry: step and hold')
    ax.set_yticks([0, -1.25])
    ax.set_yticklabels(['rest', '−1.25 V'])
    ax.text(0.25, -1.08, 'held on the plateau', color=TEAL, fontsize=11.5, va='bottom')
    note(ax, 'record: current against time', FG)

    ax = axes[0, 1]
    sweep = 0.1                                     # V/s, stage B3
    leg = (0.2 + 1.8) / sweep
    assert leg == 20
    ax.plot([0, leg, 2 * leg], [0.2, -1.8, 0.2], color=ORANGE, solid_joinstyle='miter')
    ax.set(xlim=(-2, 42), ylim=(-2.75, 0.75), xlabel='time (s)', title='Cyclic voltammetry: sweep and return')
    ax.set_yticks([0.2, -1.8])
    ax.set_yticklabels(['+0.2 V', '−1.8 V'])
    ax.set_xticks([0, 20, 40])
    ax.text(6.5, -0.2, '0.1 V/s', color=ORANGE, fontsize=11.5, ha='left', va='bottom')
    note(ax, 'record: current against potential', FG)

    ax = axes[1, 0]
    t = np.linspace(0, 3, 600)
    ax.plot(t, 10 * np.sin(2 * np.pi * t), color=BLUE)
    ax.axhline(0, color=GRID, lw=1.2)
    ax.set(xlim=(0, 3), ylim=(-26, 17), xlabel='time (periods of the sine)',
           title='Impedance: a small sine wave')
    ax.set_yticks([-10, 0, 10])
    ax.set_yticklabels(['−10 mV', 'steady', '+10 mV'])
    ax.set_xticks([0, 1, 2, 3])
    note(ax, 'repeated at each frequency\nrecord: voltage over current', FG)

    ax = axes[1, 1]
    step, amp, n = 1.0, 1.6, 6
    ts, es = [], []
    for k in range(n):
        ts += [k, k + 0.5, k + 0.5, k + 1.0]
        es += [-k * step - amp, -k * step - amp, -k * step + amp, -k * step + amp]
    ax.plot(ts, es, color=PURPLE, solid_joinstyle='miter')
    ax.plot([0, n], [0, -n * step], color=GRID, lw=1.4, ls=(0, (4, 3)))
    for k in range(n):
        ax.plot([k + 0.46], [-k * step - amp], 'o', color=FG, ms=5.5)
        ax.plot([k + 0.96], [-k * step + amp], 'o', color=MUTED, ms=5.5)
    ax.set(xlim=(-0.3, n + 0.3), ylim=(-n * step - amp - 3.3, amp + 0.7), xlabel='time (not to scale)',
           title='Square-wave voltammetry: pulses')
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_ylabel('potential')
    note(ax, 'record: current at the end of each\nhalf-pulse (dots), then the difference', FG)
    for ax in (axes[0, 0], axes[0, 1], axes[1, 0]):
        ax.grid(True, lw=0.6)
    for ax in axes.flat:
        ax.title.set_fontsize(13.5)
    _save(fig, 'm06-excitations', 'Four excitations: potential against time',
          'Four schematic panels of the potential a potentiostat applies. Chronoamperometry: a step from rest to '
          'minus 1.25 volts, then held; the record is current against time. Cyclic voltammetry: a sweep from plus '
          '0.2 to minus 1.8 volts and back at 0.1 volts per second, 20 seconds each way; the record is current '
          'against potential. Impedance: a 10 millivolt sine on a steady potential, repeated at each frequency; '
          'the record is voltage over current. Square-wave voltammetry: square pulses on a staircase, with the '
          'current read at the end of each half-pulse and the difference kept.')


# --------------------------------------------------------------------------- Module 11
def uncertainty_budget():
    """The budget table of the page as bars, and each input's share of the combined variance."""
    names = ['Repeatability of\none reading', 'Calibration line\nat 10 %', 'Standards: two\n2 % flow meters',
             'Sensitivity from\nday to day']
    u = np.array([0.048, 0.012, 0.148, 0.36])
    colors = [BLUE, PURPLE, ORANGE, RED]
    combined = float(np.sqrt((u ** 2).sum()))
    share = 100 * u ** 2 / (u ** 2).sum()
    assert round(combined, 2) == 0.39 and round(2 * combined, 1) == 0.8
    assert [round(float(s), 1) for s in share] == [1.5, 0.1, 14.2, 84.2]

    fig, axes = figure(1, 2, size=(11.4, 4.6), gridspec_kw={'width_ratios': [1.35, 1]})
    ax = axes[0]
    y = np.arange(5)[::-1]
    ax.barh(y[:4], u, color=colors, height=0.6)
    ax.barh(y[4], combined, color=BG, edgecolor=FG, height=0.6, lw=1.8)
    for yi, v in zip(y, list(u) + [combined]):
        ax.text(v + 0.012, yi, f'{v:.3f}' if v < 0.2 else f'{v:.2f}', va='center', color=FG, fontsize=11.5)
    ax.set_yticks(y)
    ax.set_yticklabels(names + ['Combined'], fontsize=11.5)
    ax.set(xlim=(0, 0.5), xlabel='standard uncertainty (% oxygen)', title='Four inputs, one combined value')
    ax.text(0.49, y[4] - 0.47, 'expanded, k = 2: ± 0.8', color=MUTED, fontsize=11, va='center', ha='right')
    ax.set_ylim(-0.75, 4.5)
    ax.grid(True, axis='x', lw=0.6)

    ax = axes[1]
    order = [3, 2, 0, 1]
    left = 0.0
    for i in order:
        ax.barh(0, share[i], left=left, color=colors[i], height=0.5)
        left += share[i]
    ax.text(share[3] / 2, 0, 'day to day\n84 %', ha='center', va='center', color=BG, fontsize=12, fontweight='bold')
    ax.text(share[3] + share[2] / 2, 0, '14 %', ha='center', va='center', color=BG, fontsize=11.5, fontweight='bold')
    ax.annotate('standards', (share[3] + share[2] / 2, 0.25), (72, 0.62), color=ORANGE, fontsize=11.5, ha='center',
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1))
    ax.annotate('one reading: 1.5 %\nthe line: 0.1 %', (99.2, -0.25), (70, -0.72), color=FG, fontsize=11.5,
                ha='center', va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    ax.set(xlim=(0, 100), ylim=(-1.05, 1.05), xlabel='share of the combined variance (%)',
           title='Squares add, so one term rules')
    ax.set_yticks([])
    ax.grid(True, axis='x', lw=0.6)
    _save(fig, 'm11-uncertainty-budget', 'An uncertainty budget for one oxygen reading near 10 percent',
          'Two panels calculated from the budget table. Left: standard uncertainty of each input in percent '
          'oxygen: repeatability of one reading 0.048, calibration line 0.012, standards 0.148, day-to-day '
          'sensitivity 0.36, and the combined value 0.39, which expands to plus or minus 0.8 with a coverage '
          'factor of 2. Right: shares of the combined variance: day to day 84 percent, standards 14 percent, one '
          'reading 1.5 percent and the calibration line 0.1 percent.')


# --------------------------------------------------------------------------- Module 14
def feature_timeline():
    """When each feature of the page's table is ready, on the first-order model of the 27 µm film."""
    tau, td, tauf = 1.0, 0.24, 0.15
    t = np.linspace(-0.6, 7.0, 1500)
    y = np.where(t > td, 1 - np.exp(-(t - td) / tau), 0.0)
    t10, t90 = td - tau * np.log(0.9), td - tau * np.log(0.1)
    onset, settled = td + tauf, td + 5 * tau
    assert abs(t90 - 2.54) < 0.01 and abs((t90 - t10) - 2.2 * tau) < 0.01 and abs(onset - 0.39) < 1e-9
    assert 1 - np.exp(-5) > 0.99

    fig, (a, b) = figure(2, 1, size=(10.2, 6.3), sharex=True, gridspec_kw={'height_ratios': [1.25, 1]})
    a.plot([-0.6, 0, 0, 7], [0, 0, 1, 1], color=MUTED, lw=1.6, ls=(0, (4, 3)), label='vapour at the film')
    a.plot(t, y, color=TEAL, label='signal: first-order lag, τ = 1.0 s')
    a.axvspan(settled, 7.0, color=ORANGE, alpha=0.13, lw=0)
    a.plot([t10, t90], [0.1, 0.9], 'o', color=PURPLE, ms=8, mec=BG, zorder=4)
    a.text(t10 + 0.14, 0.085, '10 %', color=PURPLE, fontsize=11.5, va='center')
    a.text(t90 + 0.14, 0.855, '90 % at 2.5 s', color=PURPLE, fontsize=11.5, va='center')
    a.annotate('onset flagged\nat 0.4 s', (onset, 0.14), (1.25, 0.42), color=BLUE, fontsize=11.5, ha='left',
               va='center', arrowprops=dict(arrowstyle='-', color=BLUE, lw=1.1))
    a.plot([onset], [1 - np.exp(-tauf / tau)], 'o', color=BLUE, ms=8, mec=BG, zorder=4)
    a.text(6.12, 0.80, 'settled\nwindow', color=ORANGE, fontsize=11.5, ha='center', va='center')
    a.add_patch(FancyArrowPatch((t10, 1.11), (t90, 1.11), arrowstyle='<|-|>', mutation_scale=11, color=PURPLE, lw=1.5))
    a.text(t90 + 0.12, 1.11, 'rise time, 10 % to 90 %: 2.2 s', color=PURPLE, fontsize=11.5, va='center')
    a.set(ylim=(-0.06, 1.22), ylabel='fraction of the plateau', title='When each feature is ready')
    a.legend(loc='lower right', bbox_to_anchor=(0.72, 0.02), fontsize=11)
    a.grid(True, lw=0.6)

    rows = [('Onset time', onset, BLUE, '0.4 s · arrival time'),
            ('Peak slope', onset, BLUE, '0.4 s · concentration ÷ τ'),
            ('Rise time', t90, PURPLE, '2.5 s · D, hence which vapour'),
            ('Plateau', settled, ORANGE, 'several τ, here 5 s · concentration')]
    for k, (name, ready, color, label) in enumerate(rows):
        yk = 3 - k
        b.barh(yk, ready, color=color, height=0.52)
        if ready < 3:
            b.text(ready + 0.12, yk, label, color=FG, fontsize=11.5, va='center')
        else:
            b.text(ready - 0.12, yk, label, color=BG, fontsize=11.5, va='center', ha='right', fontweight='bold')
    b.set_yticks([3, 2, 1, 0])
    b.set_yticklabels([r[0] for r in rows], fontsize=12)
    b.set(xlim=(-0.6, 7.0), ylim=(-0.6, 3.6), xlabel='time after the vapour arrives (s)')
    b.grid(True, axis='x', lw=0.6)
    _save(fig, 'm14-feature-timeline', 'When each response feature is ready',
          'Two stacked panels calculated from the first-order film model with a time constant of 1.0 second and a '
          'dead time of 0.24 second. Top: the signal after a step in vapour, with the onset flagged at 0.4 second, '
          'the 10 and 90 percent points, 2.2 seconds apart with the second at 2.5 seconds, and a settled window from '
          'about 5 seconds. '
          'Bottom: bars showing when each feature is ready: onset time and peak slope at 0.4 second, rise time at '
          '2.5 seconds, plateau after several time constants, here 5 seconds.')


# --------------------------------------------------------------------------- Module 16
def deconvolution_cost():
    """Noise gain 1/|H(f)| of the page's film transfer function, for the 27 µm film and one a third as thick."""
    D = 3e-10

    def gain(f, thickness):
        return np.abs(np.cosh(np.sqrt(1j * 2 * np.pi * f * thickness ** 2 / D)))

    thick, thin = 27e-6, 9e-6
    assert round(float(gain(1, thick))) == 8 and round(float(gain(2, thick))) == 25
    assert 2900 < gain(10, thick) < 3300 and round(float(gain(10, thin))) == 9
    assert round(0.39 * D / thick ** 2, 2) == 0.16 and round(0.39 * D / thin ** 2, 1) == 1.4

    f = np.logspace(np.log10(0.03), np.log10(30), 500)
    fig, ax = figure(size=(10, 5.4))
    ax.plot(f, gain(f, thick), color=TEAL, label='27 µm film (corner 0.16 Hz)')
    ax.plot(f, gain(f, thin), color=BLUE, label='film one third as thick, 9 µm (corner 1.4 Hz)')
    ax.axhline(1, color=GRID, lw=1.3)
    for fx, text, dx in [(1, '× 8 at 1 Hz', 0.62), (2, '× 25 at 2 Hz', 0.62), (10, '× 3,000 at 10 Hz', 0.60)]:
        g = float(gain(fx, thick))
        ax.plot([fx], [g], 'o', color=TEAL, ms=9, mec=BG, zorder=4)
        ax.text(fx * dx, g * 1.25, text, color=FG, fontsize=11.5, ha='right', va='center')
    g = float(gain(10, thin))
    ax.plot([10], [g], 'o', color=BLUE, ms=9, mec=BG, zorder=4)
    ax.text(11.8, g * 0.62, '× 9', color=BLUE, fontsize=11.5, ha='left', va='center')
    ax.set(xscale='log', yscale='log', xlim=(0.03, 30), ylim=(0.6, 2e4), xlabel='frequency (Hz)',
           ylabel='noise multiplied by 1/|H(f)|', title='What dividing by H costs')
    ax.text(0.034, 1.25, 'no cost', color=MUTED, fontsize=11, va='bottom')
    ax.grid(True, which='major', lw=0.6)
    ax.legend(loc='upper left', fontsize=11)
    _save(fig, 'm16-deconvolution-cost', 'Noise gain when the film response is divided out',
          'Line plot on logarithmic axes, calculated from the film transfer function. The noise gain of dividing '
          'by the response of a 27 micrometre film is close to 1 below its 0.16 hertz corner, 8 at 1 hertz, 25 at '
          '2 hertz and about 3,000 at 10 hertz. A film one third as thick, with its corner at 1.4 hertz, reaches '
          '10 hertz at a gain of 9.')


def batch_confound():
    """Synthetic: a drifting baseline names the gas when gases are recorded in batches, not when interleaved."""
    rng = np.random.default_rng(16)
    days = np.arange(1, 31)
    baseline = 100 + 1.1 * days + rng.normal(0, 2.6, days.size)       # before any gas arrives, arbitrary units
    batches = np.repeat([0, 1, 2], 10)
    mixed = np.random.default_rng(160).permutation(batches)          # one random order, shown in the right panel

    def named_by_baseline(labels):
        """Leave-one-out nearest class mean on the baseline alone."""
        right = 0
        for i in range(labels.size):
            keep = np.arange(labels.size) != i
            means = [baseline[keep & (labels == g)].mean() for g in range(3)]
            right += int(np.argmin(np.abs(np.array(means) - baseline[i])) == labels[i])
        return right

    n_batch, n_mixed = named_by_baseline(batches), named_by_baseline(mixed)
    many = np.mean([named_by_baseline(np.random.default_rng(k).permutation(batches)) for k in range(1000, 1400)])
    assert n_batch == 27 and n_mixed == 10 and abs(many - 10) < 0.5, (n_batch, n_mixed, many)

    fig, axes = figure(1, 2, size=(11.2, 4.7), sharey=True)
    colors, names = [TEAL, ORANGE, PURPLE], ['gas A', 'gas B', 'gas C']
    for ax, labels, title, count, tail in [
            (axes[0], batches, 'Recorded in batches', n_batch, ''),
            (axes[1], mixed, 'Recorded in random order', n_mixed, ' (chance: 10)')]:
        for g in range(3):
            sel = labels == g
            ax.scatter(days[sel], baseline[sel], s=62, color=colors[g], label=names[g], zorder=3)
        ax.set(xlabel='day of recording', title=title, xlim=(0, 31), ylim=(92, 146))
        ax.text(0.97, 0.07, f'baseline alone names the gas\nin {count} of 30 recordings{tail}', transform=ax.transAxes,
                ha='right', va='bottom', color=FG, fontsize=11.5)
        ax.grid(True, lw=0.6)
    axes[0].set_ylabel('baseline before any gas arrives\n(arbitrary units)')
    axes[0].legend(loc='upper left', fontsize=11)
    _save(fig, 'm16-batch-confound', 'A drifting baseline can carry the label',
          'Two panels of synthetic data from an invented sensor whose baseline drifts upward over 30 days. Left: '
          'three gases recorded in three batches of ten days each, so the baseline before exposure separates them '
          f'and names the gas in {n_batch} of 30 recordings. Right: the same baselines with the gases recorded in '
          f'random order; the baseline names the gas in {n_mixed} of 30, about the 10 expected by chance.')
    return n_batch, n_mixed


# --------------------------------------------------------------------------- Module 17
def smear():
    """Two invented filaments read through the film's first-order lag at two robot speeds: d = v t90."""
    tau, td = 1.0, 0.24                              # the 27 µm film of Module 14: t90 = 2.5 s
    t90 = td + tau * np.log(10)
    assert round(t90, 1) == 2.5 and abs(0.3 * 2.5 - 0.75) < 1e-12 and abs(0.05 * 2.5 - 0.125) < 1e-12
    edges = [(0.80, 0.90), (1.00, 1.10)]             # filaments 0.1 m wide, 0.1 m of clean air between
    x = np.linspace(0, 3.2, 3201)
    truth = np.zeros_like(x)
    for lo, hi in edges:
        truth[(x >= lo) & (x < hi)] = 1.0

    def reading(speed):
        dt = (x[1] - x[0]) / speed
        delayed = np.interp(x - speed * td, x, truth, left=0.0)
        out, alpha = np.zeros_like(x), 1 - np.exp(-dt / tau)
        for k in range(1, x.size):
            out[k] = out[k - 1] + alpha * (delayed[k] - out[k - 1])
        return out

    fast, slow = reading(0.3), reading(0.05)
    gap = (x > 0.95) & (x < 1.12)                    # where each reading dips between the two filaments
    first = x < 1.0
    assert fast[gap].min() > 0.65 * fast[first].max() and slow[gap].min() < 0.20 * slow[first].max()
    past = np.searchsorted(x, edges[-1][1] + 0.75)
    assert 0.08 < fast[past] / fast.max() < 0.12 and slow[past] < 0.01

    fig, (a, b) = figure(2, 1, size=(10.2, 5.9), sharex=True, gridspec_kw={'height_ratios': [1, 1.7]})
    for lo, hi in edges:
        a.add_patch(Rectangle((lo, 0), hi - lo, 1.0, facecolor=MUTED, alpha=0.55, lw=0))
    a.set(ylim=(0, 1.35), title='A slow sensor smears the plume along the path')
    a.set_yticks([0, 1])
    a.set_ylabel('vapour in\nthe air')
    a.text(1.0, 1.16, 'two filaments, each 0.1 m wide', color=FG, fontsize=11.5, ha='center', va='center')
    a.grid(True, lw=0.6)

    thin = slice(None, None, 5)                      # 5 mm steps are fine enough to draw
    b.plot(x[thin], slow[thin], color=TEAL, label='robot at 0.05 m/s: smear 0.125 m')
    b.plot(x[thin], fast[thin], color=ORANGE, label='robot at 0.3 m/s: smear 0.75 m')
    for lo, hi in edges:
        b.axvspan(lo, hi, ymin=0.115, color=MUTED, alpha=0.16, lw=0)
    b.axhline(0, color=GRID, lw=1.2)
    end = edges[-1][1]
    b.add_patch(FancyArrowPatch((end, -0.06), (end + 0.75, -0.06), arrowstyle='<|-|>', mutation_scale=12,
                                color=ORANGE, lw=1.6))
    b.plot([end + 0.75], [fast[past]], 'o', color=ORANGE, ms=8, mec=BG, zorder=4)
    b.text(end + 0.82, -0.06, '0.75 m past the plume: still a tenth of its peak', color=ORANGE, fontsize=11.5,
           ha='left', va='center')
    b.text(1.21, 0.80, 'two peaks', color=TEAL, fontsize=11.5, ha='left', va='center')
    b.text(1.34, 0.36, 'run together', color=ORANGE, fontsize=11.5, ha='left', va='center')
    b.set(xlim=(0.5, 3.0), ylim=(-0.115, 1.0), xlabel='position along the robot path (m)',
          ylabel='reading, as a fraction\nof the true level')
    b.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
    b.legend(loc='upper right', fontsize=11)
    b.grid(True, lw=0.6)
    _save(fig, 'm17-smear', 'A slow sensor smears a plume along the robot path',
          'Two stacked panels of synthetic data. Top: two invented filaments of vapour, each 0.1 metre wide with '
          '0.1 metre of clean air between them, along a robot path. Bottom: the reading of a sensor that takes 2.5 '
          'seconds to reach 90 percent. At 0.05 metre per second the two filaments give two separate peaks. At 0.3 '
          'metre per second the peaks are lower and run together, and 0.75 metre past the plume the reading is '
          'still a tenth of its peak.')


# --------------------------------------------------------------------------- Module 18
def rater_against_panel():
    """The invented panel of the page's later figures: one stimulus's ratings, and each rater against the rest."""
    import part5b as m18
    d = m18.alignment_data()
    ratings = d['ratings']                                   # raters x stimuli x descriptors
    n = ratings.shape[0]
    flat = ratings.reshape(n, -1)
    score = np.array([np.corrcoef(flat[i], np.delete(flat, i, 0).mean(0))[0, 1] for i in range(n)])
    median, rho = float(np.median(score)), d['rho_rater']
    ceiling = float(m18.ceiling_formula(n, rho))
    assert n == 20 and round(median, 2) == 0.58 and round(rho, 2) == 0.32 and round(ceiling, 2) == 0.95

    rng = np.random.default_rng(1801)
    fig, axes = figure(1, 2, size=(11.2, 4.8), gridspec_kw={'width_ratios': [1.15, 1]})
    ax = axes[0]
    stim = 1                                                 # acetone
    k = len(m18.DESCRIPTORS)
    for j in range(k):
        ax.scatter(j + rng.uniform(-0.16, 0.16, n), ratings[:, stim, j], s=26, color=MUTED, alpha=0.75, zorder=2,
                   label='one rater' if j == 0 else None)
    mean = ratings[:, stim].mean(0)
    ax.plot(range(k), mean, '-o', color=ORANGE, ms=10, mec=BG, zorder=4, label='panel mean')
    ax.set_xticks(range(k))
    ax.set_xticklabels(m18.DESCRIPTORS, fontsize=11.5)
    ax.set(xlim=(-0.5, k - 0.5), ylim=(-4, 124), ylabel='rating (0 to 100)',
           title='One stimulus, twenty raters')
    ax.set_yticks([0, 20, 40, 60, 80, 100])
    ax.legend(loc='upper left', fontsize=11, ncol=2)
    ax.text(k - 0.58, 114.5, 'acetone, invented ratings', color=MUTED, fontsize=11, ha='right', va='center')
    ax.grid(True, axis='y', lw=0.6)

    ax = axes[1]
    ax.scatter(np.arange(1, n + 1), np.sort(score), s=58, color=TEAL, zorder=3)
    ax.axhline(median, color=ORANGE, lw=2)
    ax.text(20.4, median - 0.035, f'median rater: {median:.2f}', color=ORANGE, fontsize=11.5, ha='right', va='top')
    ax.axhline(ceiling, color=PURPLE, lw=2, ls=(0, (5, 3)))
    ax.text(0.6, ceiling - 0.035, f'ceiling for a perfect model: {ceiling:.2f}', color=PURPLE, fontsize=11.5,
            ha='left', va='top')
    ax.set(xlim=(0, 21), ylim=(0, 1.02), xlabel='rater, in order of score',
           ylabel='correlation with the mean\nof the other 19', title='Each rater scored against the rest')
    ax.set_xticks([1, 5, 10, 15, 20])
    ax.grid(True, lw=0.6)
    _save(fig, 'm18-rater-against-panel', 'One stimulus rated by a panel, and each rater scored against the rest',
          'Two panels of synthetic data from an invented panel of 20 raters. Left: ratings of acetone on five '
          'descriptors, alcoholic, sweet, fruity, sharp and medicinal; single raters scatter widely around the '
          'panel mean. Right: the correlation of each rater with the mean of the other 19, in order, from 0.30 to '
          f'0.70 with a median of {median:.2f}; a dashed line marks the ceiling of {ceiling:.2f} that a perfect '
          'model could reach against this panel.')


def composition_baseline():
    """What was in each bottle, as a dissimilarity matrix, scored against the page's invented panel."""
    import part5b as m18
    d = m18.alignment_data()
    comp, human = d['composition'], d['human']
    rho = m18.spearman(m18.upper(comp), m18.upper(human))
    rho_array = m18.spearman(m18.upper(d['sensor']), m18.upper(human))
    assert round(rho, 2) == 0.70 and round(rho_array, 2) == 0.67

    fig, axes = figure(1, 3, size=(11.6, 4.5), gridspec_kw={'width_ratios': [0.62, 1, 1.12]})
    ax = axes[0]
    ppm = m18.COMP * 1000
    ax.imshow(ppm, cmap='magma', vmin=0, vmax=2600, aspect='auto')
    for i in range(6):
        for j in range(3):
            ax.text(j, i, f'{ppm[i, j]:,.0f}' if ppm[i, j] else '–', ha='center', va='center', fontsize=10.5,
                    color=BG if ppm[i, j] > 1500 else FG)
    ax.set_xticks(range(3), ['E', 'A', 'I'], fontsize=11)
    ax.set_yticks(range(6), m18.SHORT, fontsize=11)
    ax.set_title('What was in each\nbottle (ppm)', fontsize=12.5)

    ax = axes[1]
    shown = comp / comp.max()
    ax.imshow(shown, cmap='magma', vmin=0, vmax=1)
    ax.set_xticks(range(6), m18.SHORT, fontsize=11)
    ax.set_yticks(range(6), m18.SHORT, fontsize=11)
    ax.set_title('Composition: distance\nbetween bottle contents', fontsize=12.5)
    for i in range(6):
        for j in range(6):
            if i != j:
                ax.text(j, i, f'{shown[i, j]:.2f}', ha='center', va='center', fontsize=10,
                        color=BG if shown[i, j] > 0.6 else FG)

    ax = axes[2]
    x, y = m18.upper(comp) / comp.max(), m18.upper(human) / human.max()
    kinds = []
    for i, j in m18.PAIRS:
        kinds.append(0 if (i < 3 and j < 3) else 1 if (i < 3 and m18.COMP[j, i] > 0) else 2)
    kinds = np.array(kinds)
    for kind, color, marker, label in [(0, ORANGE, 'o', 'two pure vapours'), (1, TEAL, 's', 'vapour and its own mixture'),
                                       (2, BLUE, '^', 'other pairs')]:
        tied = np.isclose(x[kinds == kind], 0.5)             # nine pairs share the smallest distance: set them apart
        ax.scatter(x[kinds == kind] + tied * (kind - 1.5) * 0.024, y[kinds == kind], s=70, color=color, marker=marker,
                   label=label, zorder=3)
    ax.text(0.33, 0.06, 'only three\ndistances', color=MUTED, fontsize=11, ha='left', va='bottom')
    ax.set(xlabel='composition distance (scaled)', ylabel='panel dissimilarity (scaled)', xlim=(0.3, 1.08),
           ylim=(0, 1.08))
    ax.set_title(f'15 pairs: Spearman ρ = {rho:.2f}', fontsize=12.5)
    ax.grid(True, alpha=0.4)
    ax.legend(loc='lower right', fontsize=10.5)
    _save(fig, 'm18-composition-baseline', 'Composition alone scored against the panel',
          'Three panels of synthetic data for six stimuli: ethanol, acetone, isopropanol and their three equal '
          'mixtures, 2,000 parts per million in total. Left: the contents of each bottle. Centre: the '
          'dissimilarity matrix of those contents, which takes only three values. Right: the 15 pairwise panel '
          f'dissimilarities against composition distance, Spearman rank correlation {rho:.2f}, as much as the '
          f'{rho_array:.2f} of the four-element array.')


# --------------------------------------------------------------------------- Lab 08
def capstone_path():
    """The capstone's path, from the lab page: one change, two paths, five tasks and what each hands in."""
    fig, ax = diagram('The capstone: one change, five tasks', size=(11.6, 6.0), xlim=(0, 12), ylim=(0, 6.3))
    box(ax, 0.25, 4.45, 2.35, 1.1, 'One declared\nchange', color=FG, fontsize=12.5)
    box(ax, 3.55, 5.1, 4.05, 0.8, 'Path A · an ODK application', color=GREEN, fontsize=12)
    box(ax, 3.55, 4.1, 4.05, 0.8, 'Path B · the reference build or a variant', color=TEAL, fontsize=12)
    box(ax, 8.55, 4.45, 3.2, 1.1, 'Compared with a baseline\nunder the same conditions', color=FG, fontsize=12)
    arrow(ax, (2.65, 5.15), (3.5, 5.5), color=MUTED)
    arrow(ax, (2.65, 4.85), (3.5, 4.5), color=MUTED)
    arrow(ax, (7.65, 5.5), (8.5, 5.15), color=MUTED)
    arrow(ax, (7.65, 4.5), (8.5, 4.85), color=MUTED)
    ax.text(5.58, 3.55, 'Complete one capstone, not both', color=MUTED, fontsize=11.5, ha='center', va='center')

    tasks = [('1', 'Choose\nand scope', 'dossier\nsections 1, 2', BLUE),
             ('2', 'Write\nrequirements', 'sections 3, 5;\none is a refusal', BLUE),
             ('3', 'Budget\nthe variant', 'section 4; every\nvalue has a source', BLUE),
             ('4', 'Collect\nevidence', 'sections 6, 7 and\nthe benchmark card', ORANGE),
             ('5', 'Defend', 'two reviewers;\nthree objections', PURPLE)]
    w, gap, x0, yb = 2.0, 0.34, 0.25, 1.75
    for k, (num, name, hand, color) in enumerate(tasks):
        x = x0 + k * (w + gap)
        ax.add_patch(FancyBboxPatch((x, yb), w, 1.35, boxstyle='round,pad=0.02,rounding_size=0.10', facecolor=BG,
                                    edgecolor=color, linewidth=1.8))
        ax.text(x + 0.3, yb + 1.05, num, ha='center', va='center', fontsize=15, fontweight='bold', color=color)
        ax.text(x + w / 2 + 0.12, yb + 0.62, name, ha='center', va='center', fontsize=12.5, color=FG)
        ax.text(x + w / 2, yb - 0.5, hand, ha='center', va='center', fontsize=11, color=MUTED)
        if k < len(tasks) - 1:
            arrow(ax, (x + w + 0.03, yb + 0.675), (x + w + gap - 0.03, yb + 0.675), color=MUTED)
    ax.text(0.25, 3.32, 'TASKS', color=FG, fontsize=11, fontweight='bold', va='center')
    ax.text(0.25, 0.3, 'Evidence can be measured, replayed or simulated. State which.', color=FG, fontsize=12,
            va='center')
    _save(fig, 'lab08-capstone-path', 'The capstone: one change, two paths, five tasks',
          'Diagram. One declared change is carried along Path A, an ODK application, or Path B, the reference '
          'build or a variant, and compared with a baseline under the same conditions; complete one capstone, not '
          'both. Five tasks follow in order: choose and scope, handing in dossier sections 1 and 2; write '
          'requirements, sections 3 and 5, one of them a refusal; budget the variant, section 4, every value with '
          'a source; collect evidence, sections 6 and 7 and the benchmark card; defend before two reviewers and '
          'hand in their three strongest objections. Evidence can be measured, replayed or simulated, and must say '
          'which.')


# --------------------------------------------------------------------------- fact-box spots
def nose_in_orbit():
    """Ryan et al. 2004: 32 sensing films, six days on a Space Shuttle flight in 1998."""
    fig, ax = spot()
    ax.add_patch(Circle((3.0, -8.6), 9.55, facecolor='#12303a', edgecolor=BLUE, lw=2))
    for r in range(4):
        for c in range(8):
            ax.add_patch(Circle((0.5 + c * 0.36, 2.25 + r * 0.36), 0.115, facecolor=TEAL, edgecolor='none'))
    ax.text(4.75, 3.33, '32 films', ha='center', va='center', color=TEAL, fontsize=15, fontweight='bold')
    ax.text(4.75, 2.72, '6 days in orbit', ha='center', va='center', color=FG, fontsize=12.5)
    ax.text(4.75, 2.17, 'seen: humidity', ha='center', va='center', color=PINK, fontsize=12.5)
    ax.plot(np.linspace(0.2, 5.8, 60), 1.72 - 0.045 * (np.linspace(0.2, 5.8, 60) - 3.0) ** 2, color=MUTED, lw=1.4,
            ls=(0, (4, 3)))
    ax.text(3.0, 0.42, 'Earth', ha='center', va='center', color=BLUE, fontsize=12)
    save_spot(fig, 'fact-nose-in-orbit', 'An electronic nose of 32 films spent six days in orbit',
              'A grid of 32 dots stands for the sensing films, above a dashed orbit and the curve of the Earth. '
              'Labels read 32 films, 6 days in orbit, seen: humidity.')


def mars_methane():
    """Webster et al. 2015: background methane on Mars, 0.69 +/- 0.25 ppbv (95 % confidence interval)."""
    value, half = 0.69, 0.25
    fig, ax = spot(axes=True)
    ax.set(xlim=(-0.08, 1.25), ylim=(0, 1))
    ax.yaxis.set_visible(False)
    ax.spines['left'].set_visible(False)
    ax.axvline(0, ymin=0.0, ymax=0.62, color=GRID, lw=1.4)
    ax.errorbar([value], [0.36], xerr=[half], color=ORANGE, lw=3, capsize=9, capthick=3, marker='o', ms=12, mec=BG)
    ax.text(value, 0.66, '0.69 ± 0.25', ha='center', va='center', color=ORANGE, fontsize=15, fontweight='bold')
    ax.text(value, 0.11, '95 % interval', ha='center', va='center', color=MUTED, fontsize=12)
    ax.set_xticks([0, 0.5, 1.0])
    ax.set_xticklabels(['0', '0.5', '1.0'])
    ax.set_xlabel('methane on Mars (ppbv)', fontsize=12)
    ax.tick_params(labelsize=12)
    save_spot(fig, 'fact-mars-methane', 'Background methane on Mars: 0.69 plus or minus 0.25 parts per billion',
              'One point with an error bar on an axis of methane in parts per billion by volume. The point is at '
              '0.69 and the bar runs from 0.44 to 0.94, a 95 percent confidence interval that stays clear of zero.')


def two_nostrils():
    """Porter et al. 2007: the two nostrils sample air about 3.5 cm apart."""
    fig, ax = spot()
    x = np.linspace(0.2, 5.8, 200)
    trail = 1.95 + 0.42 * np.sin(1.15 * x + 0.4)
    ax.plot(x, trail, color=TEAL, lw=13, alpha=0.38, solid_capstyle='round')
    ax.plot(x, trail, color=TEAL, lw=2.2, solid_capstyle='round')
    xc = 3.35
    yc = 1.95 + 0.42 * np.sin(1.15 * xc + 0.4)
    top, bot = yc + 0.72, yc - 0.72
    for yy in (top, bot):
        ax.add_patch(Circle((xc, yy), 0.2, facecolor=ORANGE, edgecolor=BG, lw=1.5, zorder=4))
    ax.add_patch(FancyArrowPatch((xc + 0.42, bot), (xc + 0.42, top), arrowstyle='<|-|>', mutation_scale=13,
                                 color=FG, lw=1.6))
    ax.text(xc + 0.2, top + 1.0, 'two nostrils', ha='center', va='center', color=ORANGE, fontsize=12.5)
    ax.text(xc + 0.2, top + 0.52, 'about 3.5 cm apart', ha='center', va='center', color=FG, fontsize=13.5, fontweight='bold')
    ax.text(1.0, 0.72, 'scent trail', ha='center', va='center', color=TEAL, fontsize=12.5)
    save_spot(fig, 'fact-two-nostrils', 'Two nostrils sample a scent trail about 3.5 centimetres apart',
              'A wavy band marks a scent trail. Two dots, one on each edge of it, mark the two nostrils; an arrow '
              'between them shows that they are about 3.5 centimetres apart.')


def one_sniff():
    """Uchida & Mainen 2003: one sniff, under 200 ms, is enough for a rat at its best accuracy."""
    fig, ax = spot()
    x = np.linspace(0.7, 3.5, 200)
    bump = 1.25 + 1.55 * np.sin(np.pi * (x - 0.7) / 2.8) ** 2
    ax.plot([0.25, 0.7], [1.25, 1.25], color=MUTED, lw=2)
    ax.plot([3.5, 3.95], [1.25, 1.25], color=MUTED, lw=2)
    ax.fill_between(x, 1.25, bump, color=TEAL, alpha=0.3, lw=0)
    ax.plot(x, bump, color=TEAL, lw=2.6)
    ax.text(2.1, 3.38, 'one sniff', ha='center', va='center', color=TEAL, fontsize=13.5, fontweight='bold')
    ax.add_patch(FancyArrowPatch((0.7, 0.82), (3.5, 0.82), arrowstyle='<|-|>', mutation_scale=13, color=FG, lw=1.6))
    ax.text(2.1, 0.36, 'under 200 ms', ha='center', va='center', color=FG, fontsize=12.5)
    ax.add_patch(FancyArrowPatch((3.85, 2.25), (4.45, 2.25), arrowstyle='-|>', mutation_scale=14, color=MUTED, lw=1.8))
    ax.add_patch(Circle((4.85, 2.7), 0.2, facecolor=ORANGE, edgecolor='none'))
    ax.add_patch(Circle((4.85, 1.8), 0.2, facecolor=PURPLE, edgecolor='none'))
    ax.text(5.42, 2.7, 'A', ha='center', va='center', color=ORANGE, fontsize=13.5, fontweight='bold')
    ax.text(5.42, 1.8, 'B', ha='center', va='center', color=PURPLE, fontsize=13.5, fontweight='bold')
    ax.text(5.1, 0.95, 'which?', ha='center', va='center', color=FG, fontsize=12.5)
    save_spot(fig, 'fact-one-sniff', 'One sniff, under 200 milliseconds, is enough to tell two odours apart',
              'A single hump of airflow labelled one sniff, with an arrow beneath it marked under 200 milliseconds, '
              'leads to a choice between two odours, A and B.')


if __name__ == '__main__':
    steady_current()
    excitations()
    uncertainty_budget()
    feature_timeline()
    deconvolution_cost()
    batch_confound()
    smear()
    rater_against_panel()
    composition_baseline()
    capstone_path()
    nose_in_orbit()
    mars_methane()
    two_nostrils()
    one_sniff()
