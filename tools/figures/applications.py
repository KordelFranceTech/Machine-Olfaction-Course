"""Figures for the Applications page: a requirement map, the shared engineering loop and a fixed-node network.

The requirement map is illustrative: each range is an order of magnitude chosen for teaching, not a
specification of any instrument. The fixed-network example is synthetic: one Gaussian cloud drifting at a
constant velocity past four fixed nodes. It is a teaching toy, not a validated dispersion model and not a
measurement of the ODK or of any other device.
"""
import numpy as np
from style import figure, diagram, box, arrow, save, plt, DATA, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

GREEN = '#a6e36e'                      # the colour of the Path A callout on the site
LEARNING = DATA / 'learning'
LEARNING.mkdir(parents=True, exist_ok=True)


# --------------------------------------------------------------------------------------------------------
# 1. Requirement map
# --------------------------------------------------------------------------------------------------------
# (number, label, concentration range as a mole fraction, time scale that matters in seconds, colour)
APPLICATIONS = [
    (1, 'Leak localisation', (1e-6, 1e-2), (0.1, 10), TEAL),
    (2, 'Emergency response', (1e-6, 1e-3), (1, 100), TEAL),
    (3, 'Fixed industrial networks', (1e-6, 1e-4), (10, 3e4), BLUE),
    (4, 'Indoor air and ventilation', (4e-4, 5e-3), (60, 1e4), BLUE),
    (5, 'Food freshness', (1e-8, 1e-4), (3.6e3, 2.6e5), BLUE),
    (6, 'Breath analysis', (5e-9, 1e-7), (1, 30), ORANGE),
    (7, 'Trace detection', (1e-13, 1e-9), (1, 30), ORANGE),
    (8, 'Environment and agriculture', (1e-9, 1e-4), (60, 8.64e4), BLUE),
    (9, 'Scene understanding', (1e-8, 1e-4), (0.1, 10), TEAL),
    (10, 'Scent for people', (1e-11, 1e-5), (0.3, 10), PURPLE),
]
# Published anchors drawn on the map: (mole fraction, label).
ANCHORS = [
    (4.26e-4, 'CO₂ outdoors, 426 ppm'),
    (5e-5, '8 h workplace limit, NH₃ or CO: 50 ppm'),
    (1.9e-6, 'CH₄ background, 1.9 ppm'),
    (2.5e-8, 'exhaled NO, first cut point: 25 ppb'),
]


def requirement_map():
    fig, (ax, key) = plt.subplots(1, 2, figsize=(11.5, 6.6), layout='constrained', width_ratios=[3.0, 1])
    ax.set(xscale='log', yscale='log', xlim=(0.04, 6e5), ylim=(3e-14, 0.1))
    for value, label in ANCHORS:
        ax.axhline(value, color=GRID, lw=1.0, ls=(0, (2, 3)), zorder=1)
        ax.text(5.2e5, value * 1.3, label, color=MUTED, fontsize=9.2, ha='right', va='bottom', zorder=6,
                bbox=dict(facecolor=BG, edgecolor='none', pad=1.2, alpha=0.8))
    for number, label, (c0, c1), (t0, t1), color in APPLICATIONS:
        c, t = np.sqrt(c0 * c1), np.sqrt(t0 * t1)
        ax.plot([t0, t1], [c, c], color=color, lw=2.0, alpha=0.7, solid_capstyle='butt', zorder=3)
        ax.plot([t, t], [c0, c1], color=color, lw=2.0, alpha=0.7, solid_capstyle='butt', zorder=3)
        ax.plot(t, c, marker='o', ms=19, color=BG, mec=color, mew=2.0, zorder=4)
        ax.text(t, c, str(number), color=FG, fontsize=11, fontweight='bold', ha='center', va='center', zorder=5)
    key.set(xlim=(0, 1), ylim=(0, 1))
    key.axis('off')
    groups = [('Mobile robots', TEAL, (1, 2, 9)), ('Fixed and slow monitoring', BLUE, (3, 4, 5, 8)),
              ('Screening', ORANGE, (6, 7)), ('Human perception', PURPLE, (10,))]
    names = {n: label for n, label, *_ in APPLICATIONS}
    y = 0.955
    for title, color, members in groups:
        key.text(0.0, y, title, color=color, fontsize=11, fontweight='bold', va='center')
        y -= 0.058
        for n in members:
            key.plot(0.07, y, marker='o', ms=17, color=BG, mec=color, mew=1.8, clip_on=False)
            key.text(0.07, y, str(n), color=FG, fontsize=9.8, fontweight='bold', ha='center', va='center')
            key.text(0.19, y, names[n], color=FG, fontsize=10, va='center')
            y -= 0.058
        y -= 0.03
    ax.set_xticks([0.1, 1, 10, 60, 600, 3600, 86400])
    ax.set_xticklabels(['0.1 s', '1 s', '10 s', '1 min', '10 min', '1 h', '1 day'])
    ax.set_yticks([1e-12, 1e-9, 1e-6, 1e-3])
    ax.set_yticklabels(['1 ppt', '1 ppb', '1 ppm', '0.1 %'])
    ax.minorticks_off()
    ax.grid(True, alpha=0.35)
    ax.set(xlabel='time scale that matters', ylabel='concentration scale (fraction of the gas)',
           title='Ten applications by two requirements: illustrative orders of magnitude')
    ax.text(0.05, 0.035, 'fast: response time and motion set the limit', color=MUTED, fontsize=10, va='center')
    ax.text(5.2e5, 0.035, 'slow: drift and confounders set the limit', color=MUTED, fontsize=10,
            va='center', ha='right')
    ax.text(0.05, 6e-14, 'bars: a rough range, not a specification  ·  dotted lines: published values',
            color=MUTED, fontsize=9.5, va='center')
    save(fig, 'applications-requirement-map',
         'Ten applications placed by concentration scale and by the time scale that matters',
         'Log-log chart of illustrative orders of magnitude, not specifications. Horizontal axis: the time '
         'scale that matters, from a tenth of a second to days. Vertical axis: concentration as a fraction of '
         'the gas, from below one part per trillion to ten per cent. Each of ten numbered applications is a '
         'point with bars showing a rough range; a key beside the chart names them in four groups: mobile '
         'robots, fixed and slow monitoring, screening and human perception. Leak localisation and scene '
         'understanding sit at seconds or less and parts per million; emergency response at tens of seconds; breath analysis at seconds and '
         'tens of parts per billion; trace detection at seconds and parts per trillion; scent for people at '
         'seconds and parts per billion; fixed industrial networks, indoor air, and environment and '
         'agriculture at minutes to hours and parts per million; food freshness at hours to days. Dotted '
         'lines mark four published values: outdoor carbon dioxide at 426 parts per million, an eight-hour '
         'workplace limit of 50 parts per million for ammonia or carbon monoxide, background methane at 1.9 '
         'parts per million and the first exhaled nitric oxide cut point at 25 parts per billion.')


# --------------------------------------------------------------------------------------------------------
# 2. The shared engineering loop
# --------------------------------------------------------------------------------------------------------
LOOP = [
    ('Requirement', 'what, how much,\nhow fast', '01, 20', 'dossier', 'B0', BLUE),
    ('Sampling', 'get the air\nto the sensor', '07–09', 'O2–O3', 'B4–B5', BLUE),
    ('Sensing', 'a signal\nwith units', '02–06, 10–11', 'O0–O1', 'B1–B3, B6–B7', BLUE),
    ('Inference', 'from signal\nto a statement', '13–15, 18', 'O4', 'B8', PURPLE),
    ('Action', 'move, alarm,\nventilate, abstain', '16–17, 19', 'O5–O6', 'B9', PURPLE),
    ('Evidence', 'held-out test\nagainst a baseline', '11–12, 20', 'O7', 'Lab 08', ORANGE),
]


def loop():
    fig, ax = diagram('One engineering loop behind every case study', size=(11.5, 5.6),
                      xlim=(0, 12.6), ylim=(0, 5.65))
    x0, w, gap, y, h = 1.55, 1.6, 0.24, 4.05, 1.3
    for i, (name, question, modules, path_a, path_b, color) in enumerate(LOOP):
        x = x0 + i * (w + gap)
        box(ax, x, y, w, h, '', color=color, lw=2)
        ax.text(x + w / 2, y + 0.98, name, ha='center', va='center', color=color, fontsize=12.5, fontweight='bold')
        ax.text(x + w / 2, y + 0.42, question, ha='center', va='center', color=FG, fontsize=9.8, linespacing=1.15)
        if i < len(LOOP) - 1:
            arrow(ax, (x + w + 0.03, y + h / 2), (x + w + gap - 0.03, y + h / 2), color=MUTED, lw=1.4)
        for row_y, text, row_color in [(3.35, modules, FG), (2.7, path_a, GREEN), (2.05, path_b, TEAL)]:
            ax.text(x + w / 2, row_y, text, ha='center', va='center', color=row_color, fontsize=10.8)
    for row_y, label, row_color in [(3.35, 'Modules', FG), (2.7, 'Path A · ODK', GREEN), (2.05, 'Path B · build', TEAL)]:
        ax.text(0.1, row_y, label, ha='left', va='center', color=row_color, fontsize=10.8, fontweight='bold')
    left = x0 + w / 2
    right = x0 + 5 * (w + gap) + w / 2
    ax.plot([right, right, left], [1.72, 1.1, 1.1], color=ORANGE, lw=1.8)
    arrow(ax, (left, 1.1), (left, 1.72), color=ORANGE, lw=1.8)
    ax.text((left + right) / 2, 0.78, 'a failed test rewrites the requirement or the design, never the data',
            ha='center', va='center', color=ORANGE, fontsize=10.8)
    ax.text(6.3, 0.25, 'O0–O7: ODK checkpoints   ·   B0–B9: reference-build stages   ·   dossier: the design dossier',
            ha='center', va='center', color=MUTED, fontsize=10)
    save(fig, 'applications-loop', 'The engineering loop shared by every application',
         'Diagram. Six boxes in sequence: requirement (what, how much, how fast); sampling (get the air to the '
         'sensor); sensing (a signal with units); inference (from signal to a statement); action (move, alarm, '
         'ventilate or abstain); evidence (a held-out test against a baseline). Under each box are the '
         'modules that cover it, the Path A checkpoint on the Scentience ODK track and the Path B stage of the '
         'reference build. Requirement: Modules 01 and 20, the design dossier, stage B0. Sampling: Modules 07 '
         'to 09, checkpoints O2 to O3, stages B4 to B5. Sensing: Modules 02 to 06 and 10 to 11, checkpoints O0 '
         'to O1, stages B1 to B3 and B6 to B7. Inference: Modules 13 to 15 and 18, checkpoint O4, stage B8. '
         'Action: Modules 16, 17 and 19, checkpoints O5 to O6, stage B9. Evidence: Modules 11, 12 and 20, '
         'checkpoint O7, Lab 08. An arrow returns from evidence to requirement: a failed test rewrites the '
         'requirement or the design, never the data.')


# --------------------------------------------------------------------------------------------------------
# 3. Four fixed nodes and a drifting cloud (synthetic)
# --------------------------------------------------------------------------------------------------------
NODES = {'A': (12.0, 6.0), 'B': (32.0, 7.0), 'C': (30.0, 19.0), 'D': (10.0, 18.0)}
NODE_COLORS = {'A': BLUE, 'B': PURPLE, 'C': TEAL, 'D': ORANGE}
BAY = (40.0, 24.0)                     # m
T_RELEASE = 100.0                      # s
START = np.array([2.0, 9.0])           # m, centre of the cloud at release
VELOCITY = np.array([0.25, 0.06])      # m/s
SIGMA0, SPREAD = 4.0, 0.01             # m, m^2/s
TAU = 4.0                              # s, first-order response of each node
BACKGROUND, NOISE = 1.0, 0.02          # arbitrary units
DRIFT = 1e-3                           # arbitrary units per second on node D
PRE = 80.0                             # s, end of the window used for baselines and the cross-check
TIME = np.arange(0.0, 361.0, 1.0)


def clean_traces():
    """Noise-free response of each node to the cloud, after a first-order lag."""
    fine = np.arange(0.0, TIME[-1] + 0.05, 0.1)
    out = {}
    for name, p in NODES.items():
        age = np.clip(fine - T_RELEASE, 0, None)
        var = SIGMA0 ** 2 + 2 * SPREAD * age
        centre = START + VELOCITY * age[:, None]
        c = (SIGMA0 ** 2 / var) * np.exp(-((np.array(p) - centre) ** 2).sum(1) / (2 * var))
        c[fine < T_RELEASE] = 0.0
        y = np.zeros_like(c)
        a = np.exp(-0.1 / TAU)
        for k in range(1, len(c)):
            y[k] = a * y[k - 1] + (1 - a) * c[k - 1]
        out[name] = y[::10][:len(TIME)]
    return out


def observe(clean, seed):
    rng = np.random.default_rng(seed)
    data = {}
    for name in NODES:
        data[name] = BACKGROUND + clean[name] + NOISE * rng.standard_normal(len(TIME))
        if name == 'D':
            data[name] = data[name] + DRIFT * TIME
    return data


def cross_check(data, threshold=4.0):
    """Before the release every node sees the same air, so each is compared with the median of the others.

    Returns each node's difference from the median of the other three, and the list of flagged nodes. The
    flagging is iterative: the worst node is flagged and left out of the reference before the rest are scored.
    """
    pre = TIME < PRE
    early, late = TIME < 20, (TIME >= PRE - 20) & pre
    diff = {name: data[name] - np.median([data[k] for k in NODES if k != name], axis=0) for name in NODES}
    flagged = []
    while len(flagged) < len(NODES) - 2:
        score = {}
        for name in NODES:
            if name in flagged:
                continue
            d = data[name] - np.median([data[k] for k in NODES if k != name and k not in flagged], axis=0)
            se = np.sqrt(d[early].var(ddof=1) / early.sum() + d[late].var(ddof=1) / late.sum())
            score[name] = (d[late].mean() - d[early].mean()) / se
        worst = max(score, key=lambda k: abs(score[k]))
        if abs(score[worst]) <= threshold:
            break
        flagged.append(worst)
    return diff, flagged


def pulses(data, detrend):
    """Arrival time (centroid) and strength (area) of each baseline-corrected pulse."""
    pre = TIME < PRE
    times, areas, corrected = {}, {}, {}
    for name in NODES:
        y = data[name]
        if name in detrend:
            base = np.polyval(np.polyfit(TIME[pre], y[pre], 1), TIME)
        else:
            base = np.full_like(y, y[pre].mean())
        z = y - base
        smooth = np.convolve(z, np.ones(9) / 9, mode='same')
        k = int(smooth[TIME > T_RELEASE - 10].argmax() + (TIME <= T_RELEASE - 10).sum())
        lo = hi = k
        while lo > 0 and smooth[lo - 1] > 0.3 * smooth[k]:
            lo -= 1
        while hi < len(z) - 1 and smooth[hi + 1] > 0.3 * smooth[k]:
            hi += 1
        window = slice(lo, hi + 1)
        areas[name] = float(z[window].sum())
        times[name] = float((TIME[window] * z[window]).sum() / z[window].sum())
        corrected[name] = z
    return times, areas, corrected


def estimate(times, areas):
    """Two linear fits. Arrival times give speed and direction; strengths give the cross-track offset."""
    names = list(NODES)
    P = np.array([NODES[k] for k in names])
    t = np.array([times[k] for k in names])
    coef = np.linalg.lstsq(np.column_stack([np.ones(len(names)), P]), t, rcond=None)[0]
    t0, slowness = coef[0], coef[1:]
    speed = 1.0 / np.hypot(*slowness)
    along = slowness * speed
    across = np.array([-along[1], along[0]])
    q = P @ across
    a = np.log(np.clip([areas[k] for k in names], 1e-9, None))
    c = np.polyfit(q, a, 2)
    if c[0] >= 0:
        return None
    offset = -c[1] / (2 * c[0])
    return dict(t0=t0, speed=speed, along=along, across=across, offset=offset,
                width=np.sqrt(-1 / (2 * c[0])))


def centre(est, t):
    return est['along'] * est['speed'] * (np.asarray(t)[..., None] - est['t0']) + est['across'] * est['offset']


def errors(est):
    true_speed = np.hypot(*VELOCITY)
    true_along = VELOCITY / true_speed
    true_across = np.array([-true_along[1], true_along[0]])
    angle = np.degrees(np.arctan2(est['along'][1], est['along'][0]) - np.arctan2(true_along[1], true_along[0]))
    t_mid = T_RELEASE + 70.0
    truth = START + VELOCITY * (t_mid - T_RELEASE)
    miss = centre(est, t_mid) - truth
    return dict(angle=float(angle), speed=float(100 * (est['speed'] / true_speed - 1)),
                cross=float(miss @ true_across), position=float(np.hypot(*miss)))


def fixed_network():
    clean = clean_traces()
    shown_seed = 4
    data = observe(clean, shown_seed)
    diff, flagged = cross_check(data)
    assert flagged == ['D'], flagged
    times, areas, corrected = pulses(data, detrend=flagged)
    est = estimate(times, areas)
    err = errors(est)
    times_raw, areas_raw, _ = pulses(data, detrend=[])
    est_raw = estimate(times_raw, areas_raw)
    err_raw = errors(est_raw) if est_raw else None

    draws, ensemble, failed, flag_ok = 300, [], 0, 0
    for seed in range(1000, 1000 + draws):
        d = observe(clean, seed)
        _, f = cross_check(d)
        flag_ok += f == ['D']
        e = estimate(*pulses(d, detrend=f)[:2])
        if e is None:
            failed += 1
        else:
            ensemble.append((e, errors(e)))
    med = {k: float(np.median([abs(e[1][k]) for e in ensemble])) for k in ('angle', 'speed', 'cross', 'position')}
    p90 = {k: float(np.percentile([abs(e[1][k]) for e in ensemble], 90)) for k in ('angle', 'speed', 'cross', 'position')}
    order = ' → '.join(sorted(times, key=times.get))
    print('shown run', {k: round(v, 2) for k, v in err.items()}, 'order', order)
    print('drift ignored', None if err_raw is None else {k: round(v, 2) for k, v in err_raw.items()})
    print('ensemble median', {k: round(v, 2) for k, v in med.items()}, 'p90', {k: round(v, 2) for k, v in p90.items()},
          'failed', failed, 'flag correct', flag_ok, 'of', draws)
    assert failed == 0 and flag_ok >= 0.95 * draws
    assert med['position'] < 3.0 and med['angle'] < 5.0, med
    assert err_raw is None or abs(err_raw['angle']) > 10 * p90['angle'], err_raw

    with (LEARNING / 'applications-fixed-network.csv').open('w') as handle:
        handle.write('# SYNTHETIC teaching data; not measurements of the ODK or any device.\n')
        handle.write('# One Gaussian cloud (initial sd 4 m, spread 0.01 m^2/s) released at t=100 s at (2, 9) m, drifting at '
                     '(0.25, 0.06) m/s past nodes A (12, 6), B (32, 7), C (30, 19), D (10, 18) m; first-order response '
                     'tau=4 s; background 1; noise sd 0.02; node D drifts by 0.001 per second; arbitrary units.\n')
        handle.write('# Blank cells are absent observations, not zeros.\n')
        handle.write('time_s,node_a,node_b,node_c,node_d,true_centre_x_m,true_centre_y_m,estimated_centre_x_m,estimated_centre_y_m\n')
        est_xy = centre(est, TIME)
        for i, t in enumerate(TIME):
            cells = [f'{t:.9g}'] + [f'{data[k][i]:.9g}' for k in NODES]
            if t >= T_RELEASE:
                true_xy = START + VELOCITY * (t - T_RELEASE)
                cells += [f'{true_xy[0]:.9g}', f'{true_xy[1]:.9g}', f'{est_xy[i][0]:.9g}', f'{est_xy[i][1]:.9g}']
            else:
                cells += ['', '', '', '']
            handle.write(','.join(cells) + '\n')

    fig = plt.figure(figsize=(11.5, 5.5), layout='constrained')
    axes = fig.subplot_mosaic([['plan', 'traces'], ['plan', 'check']], width_ratios=[1.3, 1], height_ratios=[1.25, 1])

    ax = axes['plan']
    ax.add_patch(plt.Rectangle((0, 0), *BAY, facecolor='none', edgecolor=GRID, lw=1.5))
    span = np.array([T_RELEASE - 10, T_RELEASE + 170])
    for e, _ in ensemble[:40]:
        xy = centre(e, span)
        ax.plot(xy[:, 0], xy[:, 1], color=TEAL, lw=0.7, alpha=0.22, zorder=2)
    marks = T_RELEASE + np.arange(0, 151, 30.0)
    true_xy = START + VELOCITY * (marks - T_RELEASE)[:, None]
    ax.plot(true_xy[:, 0], true_xy[:, 1], color=FG, lw=1.8, ls=(0, (5, 3)), marker='o', ms=6, zorder=4,
            label='true centre, every 30 s')
    est_xy = centre(est, marks)
    ax.plot(est_xy[:, 0], est_xy[:, 1], color=TEAL, lw=2.2, marker='o', ms=6, zorder=5,
            label='estimate from four nodes')
    if est_raw:
        raw_xy = centre(est_raw, marks)
        ax.plot(raw_xy[:, 0], raw_xy[:, 1], color=RED, lw=1.6, ls=(0, (2, 2)), zorder=3,
                label="estimate if D's drift is ignored")
    theta = np.linspace(0, 2 * np.pi, 80)
    ax.plot(START[0] + SIGMA0 * np.cos(theta), START[1] + SIGMA0 * np.sin(theta), color=MUTED, lw=1.0, ls=':')
    ax.text(START[0] + 0.3, START[1] - SIGMA0 - 1.0, 'cloud at\nrelease', color=MUTED, fontsize=9.5, ha='center', va='top')
    for name, (x, y) in NODES.items():
        ax.plot(x, y, marker='s', ms=13, color=NODE_COLORS[name], mec=BG, ls='none', zorder=6)
        ax.text(x, y, name, color=BG, fontsize=9.5, fontweight='bold', ha='center', va='center', zorder=7)
    ax.set(xlim=(-3.5, BAY[0] + 1.5), ylim=(-1.5, BAY[1] + 8.5), aspect='equal', xlabel='x (m)', ylabel='y (m)')
    ax.set_title('Plan: where the cloud is and how it moves', fontsize=13)
    ax.legend(loc='upper left', fontsize=9.6, ncol=1)

    ax = axes['traces']
    for name in NODES:
        ax.plot(TIME, data[name], color=NODE_COLORS[name], lw=1.5, label=f'node {name}')
        ax.plot(times[name], data[name][int(round(times[name]))] + 0.07, marker='v', ms=8,
                color=NODE_COLORS[name], mec=BG, ls='none')
    ax.axvline(T_RELEASE, color=MUTED, lw=1.0, ls=':')
    ax.text(T_RELEASE - 4, 1.88, 'release', color=MUTED, fontsize=9.5, ha='right', va='top')
    ax.set(xlim=(0, 360), ylim=(0.9, 2.2), xlabel='time (s)', ylabel='reading (arbitrary units)')
    ax.set_title(f'Pulses arrive in the order {order}', fontsize=13)
    ax.grid(True, alpha=0.35)
    ax.legend(loc='upper center', fontsize=9.3, ncol=4, columnspacing=1.0, handlelength=1.4)

    ax = axes['check']
    pre = TIME < PRE
    for name in NODES:
        smooth = np.convolve(diff[name], np.ones(9) / 9, mode='same')
        ax.plot(TIME[pre][4:-4], smooth[pre][4:-4], color=NODE_COLORS[name], lw=1.6)
    ax.axhline(0, color=GRID, lw=1.0)
    ax.text(3, 0.1, 'node D drifts away from the others: flagged', color=NODE_COLORS['D'],
            fontsize=10, ha='left', va='center')
    ax.set(xlim=(0, PRE), ylim=(-0.04, 0.12), xlabel='time before the release (s)',
           ylabel='node − median of others')
    ax.set_title('Cross-check before the release', fontsize=13)
    ax.grid(True, alpha=0.35)

    save(fig, 'applications-fixed-network', 'Four fixed nodes track a drifting cloud (synthetic)',
         'Three panels of synthetic data. Left: plan of a 40 by 24 metre bay with nodes A to D near its '
         'corners. A cloud released at the left edge drifts to the upper right at 0.26 metres per second. The '
         'track estimated from the four nodes lies close to the true track; faint lines show forty further '
         f'noise draws. Over {draws} draws the median position error is {med["position"]:.1f} metres and the '
         f'median direction error {med["angle"]:.1f} degrees. A dotted red line shows the estimate when the '
         'drift of node D is ignored'
         + (f': it points {abs(err_raw["angle"]):.0f} degrees away from the true direction. ' if err_raw else ': the fit fails. ')
         + f'Top right: readings of the four nodes against time; pulses arrive in the order {order.replace(" → ", ", ")}, '
         'with A and C strongest. Bottom right: before the release, each node minus the median of the other '
         'three; node D rises steadily away from zero and is flagged as drifting.')
    return dict(shown=err, raw=err_raw, median=med, p90=p90, draws=draws, order=order, est=est)


if __name__ == '__main__':
    requirement_map()
    loop()
    print(fixed_network())
