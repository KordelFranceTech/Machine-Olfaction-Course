"""Figures for Module 17: plume structure, search strategies and gas distribution mapping.

Everything here is synthetic. The plume is a puff model: puffs leave the source at a fixed rate,
keep the crosswind velocity they were released with (so the plume meanders) and grow slowly.
It is a teaching toy, not a validated dispersion model.
"""
import numpy as np
from style import figure, diagram, box, arrow, save, plt, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

XMAX, YMAX = 10.0, 3.0
SOURCE = np.array([1.0, 0.0])


class Plume:
    def __init__(self, seed, wind=0.5, rate=10.0, dt=0.1, growth=5e-4, size0=0.03,
                 cross_std=0.05, cross_tau=3.0, jitter=0.01):
        self.rng = np.random.default_rng(seed)
        self.wind, self.rate, self.dt = wind, rate, dt
        self.growth, self.size0 = growth, size0
        self.cross_std, self.cross_tau, self.jitter = cross_std, cross_tau, jitter
        self.cross = 0.0
        self.x = np.empty(0); self.y = np.empty(0); self.v = np.empty(0); self.age = np.empty(0)
        self.t = 0.0
        self._carry = 0.0

    def step(self):
        dt = self.dt
        a = dt / self.cross_tau
        self.cross += -a * self.cross + self.cross_std * np.sqrt(2 * a) * self.rng.standard_normal()
        n = self.x.size
        self.x = self.x + self.wind * dt + self.jitter * np.sqrt(dt) * self.rng.standard_normal(n)
        self.y = self.y + self.v * dt + self.jitter * np.sqrt(dt) * self.rng.standard_normal(n)
        self.age = self.age + dt
        self._carry += self.rate * dt
        k = int(self._carry)
        self._carry -= k
        if k:
            self.x = np.concatenate([self.x, np.full(k, SOURCE[0])])
            self.y = np.concatenate([self.y, np.full(k, SOURCE[1])])
            self.v = np.concatenate([self.v, np.full(k, self.cross)])
            self.age = np.concatenate([self.age, np.zeros(k)])
        keep = self.x < XMAX + 0.5
        self.x, self.y, self.v, self.age = self.x[keep], self.y[keep], self.v[keep], self.age[keep]
        self.t += dt

    def run(self, seconds):
        for _ in range(int(round(seconds / self.dt))):
            self.step()

    def conc(self, px, py):
        """Concentration (arbitrary units) at points px, py (arrays of equal shape)."""
        px = np.asarray(px, float); py = np.asarray(py, float)
        var = self.size0 ** 2 + 2 * self.growth * self.age
        d2 = (px[..., None] - self.x) ** 2 + (py[..., None] - self.y) ** 2
        return (np.exp(-d2 / (2 * var)) / (2 * np.pi * var)).sum(axis=-1) / self.rate


GX = np.linspace(0, XMAX, 161)
GY = np.linspace(-YMAX, YMAX, 97)
GXX, GYY = np.meshgrid(GX, GY)


def mean_field(seed=11, seconds=240.0, every=0.5):
    plume = Plume(seed)
    plume.run(30)
    total = np.zeros_like(GXX)
    n = 0
    for _ in range(int(seconds / every)):
        plume.run(every)
        total += plume.conc(GXX, GYY)
        n += 1
    return total / n


def plume_structure(mean):
    plume = Plume(3)
    plume.run(40)
    snap = plume.conc(GXX, GYY)
    probe = np.array([6.0, 0.45])
    t, c = [], []
    for _ in range(600):
        plume.step()
        t.append(plume.t - 40.0)
        c.append(float(plume.conc(probe[0], probe[1])))
    t, c = np.array(t), np.array(c)
    mean_at_probe = float(mean[np.abs(GY - probe[1]).argmin(), np.abs(GX - probe[0]).argmin()])
    threshold = 0.1
    intermittency = float((c > threshold).mean())
    assert 0.03 < intermittency < 0.7, intermittency
    assert c.max() > 3 * c.mean()

    fig = plt.figure(figsize=(10.5, 6.6), layout='constrained')
    axes = fig.subplot_mosaic([['snap', 'mean'], ['trace', 'trace']], height_ratios=[1.25, 1])
    vmax = np.percentile(snap, 99.7)
    for key, field, title in [('snap', snap, 'One instant'), ('mean', mean, 'Average over four minutes')]:
        ax = axes[key]
        ax.imshow(field, origin='lower', extent=(0, XMAX, -YMAX, YMAX), cmap='magma',
                  vmin=0, vmax=vmax if key == 'snap' else np.percentile(mean, 99.7), aspect='equal')
        ax.plot(*SOURCE, marker='*', color=TEAL, ms=13, mec=BG)
        ax.plot(*probe, marker='o', color=BLUE, ms=7, mec=BG)
        ax.set(title=title, xlabel='downwind distance (m)', ylabel='crosswind (m)')
        ax.annotate('', xy=(3.3, 2.5), xytext=(1.8, 2.5), arrowprops=dict(arrowstyle='-|>', color=FG, lw=1.4))
        ax.text(1.75, 2.5, 'wind', color=FG, fontsize=10.5, ha='right', va='center')
    ax = axes['trace']
    ax.plot(t, c, color=BLUE, lw=1.6, label='at the blue point, every 0.1 s')
    ax.axhline(mean_at_probe, color=ORANGE, lw=1.6, ls=(0, (5, 3)), label='long-run average at that point')
    ax.set(xlabel='time (s)', ylabel='concentration (arbitrary units)', xlim=(0, 60),
           title=f'What a fast sensor at the blue point sees: signal present {intermittency:.0%} of the time')
    ax.grid(True, alpha=0.4)
    ax.legend(loc='upper right', fontsize=10.5)
    save(fig, 'nav-plume-instant-vs-mean', 'A meandering plume: one instant, the time average, and a point sensor trace',
         'Three panels from a synthetic puff model with wind from left to right. Top left: at one instant the '
         'plume is a thin, wandering filament. Top right: averaged over four minutes it is a smooth widening '
         'cone. Bottom: the concentration at a fixed point six metres downwind arrives in short bursts '
         f'separated by zero signal; it is above threshold about {intermittency:.0%} of the time, and its peaks are '
         'several times the long-run average.')
    return intermittency


def simulate(seed, timeout=240.0, speed=0.3, start=(8.5, 1.2), sensor_tau=0.3, threshold=0.1):
    """Run a surge-cast agent and a run-and-tumble gradient follower in the same plume."""
    plume = Plume(seed)
    plume.run(30)
    dt = plume.dt
    rng = np.random.default_rng(1000 + seed)
    agents = {}
    for name in ('surge', 'gradient'):
        agents[name] = dict(p=np.array(start, float), f=0.0, path=[np.array(start, float)], done=None,
                            since=1e9, leg=0, leg_t=0.0, side=1.0 if rng.random() < 0.5 else -1.0,
                            heading=np.pi, last=0.0, clock=0.0)
    steps = int(timeout / dt)
    for i in range(steps):
        plume.step()
        for name, a in agents.items():
            if a['done'] is not None:
                continue
            c = float(plume.conc(a['p'][0], a['p'][1]))
            a['f'] += (c - a['f']) * dt / sensor_tau
            if name == 'surge':
                if a['f'] > threshold:
                    a['since'] = 0.0; a['leg'] = 0; a['leg_t'] = 0.0
                else:
                    a['since'] += dt
                if a['since'] < 1.0:
                    move = np.array([-1.0, 0.0])                      # surge upwind
                else:
                    a['leg_t'] += dt
                    if a['leg_t'] > 1.5 * (a['leg'] + 1):             # widening crosswind cast
                        a['leg'] += 1; a['leg_t'] = 0.0; a['side'] *= -1.0
                    move = np.array([0.0, a['side']])
            else:
                a['clock'] += dt
                if a['clock'] >= 1.0:                                 # compare once per second
                    if a['f'] <= a['last']:
                        a['heading'] = rng.uniform(0, 2 * np.pi)      # no improvement: tumble
                    a['last'] = a['f']; a['clock'] = 0.0
                move = np.array([np.cos(a['heading']), np.sin(a['heading'])])
            a['p'] = a['p'] + speed * dt * move
            if a['p'][0] < 0 or a['p'][0] > XMAX:
                a['p'][0] = np.clip(a['p'][0], 0, XMAX); a['heading'] = np.pi - a['heading']
            if abs(a['p'][1]) > YMAX:
                a['p'][1] = np.clip(a['p'][1], -YMAX, YMAX); a['heading'] = -a['heading']; a['side'] *= -1.0
            a['path'].append(a['p'].copy())
            if np.hypot(*(a['p'] - SOURCE)) < 0.25:
                a['done'] = (i + 1) * dt
    return {k: (np.array(v['path']), v['done']) for k, v in agents.items()}, plume


def search_strategies(mean):
    runs = 60
    results = [simulate(seed)[0] for seed in range(runs)]
    found = {k: [r[k][1] for r in results if r[k][1] is not None] for k in ('surge', 'gradient')}
    rate = {k: len(v) / runs for k, v in found.items()}
    median = {k: (float(np.median(v)) if v else float('nan')) for k, v in found.items()}
    print('success', rate, 'median time', median)
    assert rate['surge'] > rate['gradient'] + 0.3, rate
    show = next(s for s in range(runs) if results[s]['surge'][1] is not None and results[s]['gradient'][1] is None)
    paths, plume = simulate(show)
    fig, ax = figure(size=(10.5, 6.0))
    ax.imshow(mean, origin='lower', extent=(0, XMAX, -YMAX, YMAX), cmap='magma', vmin=0,
              vmax=np.percentile(mean, 99.7), aspect='equal', alpha=0.55)
    for name, color, label in [('gradient', ORANGE, 'compare-and-turn (follows increases)'),
                               ('surge', TEAL, 'surge upwind on contact, cast crosswind on loss')]:
        path, done = paths[name]
        ax.plot(path[:, 0], path[:, 1], color=color, lw=1.8, label=label)
        ax.plot(*path[-1], marker='o' if done else 'x', color=color, ms=9, mew=2.2)
    ax.plot(*SOURCE, marker='*', color=FG, ms=17, mec=BG, ls='none', label='source')
    ax.plot(8.5, 1.2, marker='s', color=BLUE, ms=9, mec=BG, ls='none', label='start')
    ax.annotate('', xy=(4.2, 2.65), xytext=(2.7, 2.65), arrowprops=dict(arrowstyle='-|>', color=FG, lw=1.4))
    ax.text(2.65, 2.65, 'wind', color=FG, fontsize=11, ha='right', va='center')
    ax.set(xlabel='downwind distance (m)', ylabel='crosswind (m)', xlim=(0, XMAX), ylim=(-YMAX, YMAX),
           title=f'Same plume, same sensor, two rules: {rate["surge"]:.0%} against {rate["gradient"]:.0%} of {runs} runs reach the source')
    ax.legend(loc='lower right', fontsize=10.5)
    save(fig, 'nav-search-strategies', 'Two search rules in the same synthetic plume',
         'Map of one synthetic run over a faint time-averaged plume, wind from left to right. Both agents '
         'start 7.5 metres downwind of the source and move at 0.3 metres per second with the same sensor. The '
         'agent that surges upwind on contact and casts crosswind when it loses the signal zigzags to the '
         'source. The agent that keeps its heading only while the reading increases wanders and does not '
         f'arrive within four minutes. Over {runs} runs the first rule reached the source in '
         f'{rate["surge"]:.0%} of cases and the second in {rate["gradient"]:.0%}.')
    return rate, median, runs


def gas_distribution_map(mean):
    plume = Plume(21)
    plume.run(30)
    speed, dt = 0.3, plume.dt
    lanes = np.arange(-2.5, 2.51, 0.5)
    way = []
    for i, y in enumerate(lanes):
        xs = (1.5, 9.5) if i % 2 == 0 else (9.5, 1.5)
        way += [(xs[0], y), (xs[1], y)]
    way = np.array(way)
    pos = way[0].copy(); k = 1
    sx, sy, sr = [], [], []
    step = 0
    while k < len(way):
        plume.step(); step += 1
        d = way[k] - pos
        dist = np.hypot(*d)
        if dist < speed * dt:
            pos = way[k].copy(); k += 1
        else:
            pos = pos + speed * dt * d / dist
        if step % 5 == 0:                                            # one reading every 0.5 s
            sx.append(pos[0]); sy.append(pos[1]); sr.append(float(plume.conc(pos[0], pos[1])))
    sx, sy, sr = map(np.array, (sx, sy, sr))

    # Kernel DM+V: kernel-weighted mean, a confidence from the summed weights, and a variance map.
    sigma, sigma_omega = 0.35, 1.0
    w = np.exp(-((GXX[..., None] - sx) ** 2 + (GYY[..., None] - sy) ** 2) / (2 * sigma ** 2))
    omega = w.sum(-1)
    alpha = 1 - np.exp(-omega ** 2 / sigma_omega ** 2)
    r0 = sr.mean()
    mean_map = alpha * (w * sr).sum(-1) / np.maximum(omega, 1e-12) + (1 - alpha) * r0
    iy = np.abs(GY[:, None] - sy).argmin(0); ix = np.abs(GX[:, None] - sx).argmin(0)
    resid2 = (sr - mean_map[iy, ix]) ** 2
    var_map = alpha * (w * resid2).sum(-1) / np.maximum(omega, 1e-12) + (1 - alpha) * resid2.mean()
    inside = (GXX >= 1.5) & (GXX <= 9.5) & (np.abs(GYY) <= 2.5)
    corr = float(np.corrcoef(mean_map[inside], mean[inside])[0, 1])
    print('map correlation with time-average', round(corr, 2), 'samples', sr.size)
    assert corr > 0.5, corr

    fig, axes = figure(2, 2, size=(10.5, 7.0))
    ext = (0, XMAX, -YMAX, YMAX)
    ax = axes[0, 0]
    ax.imshow(mean, origin='lower', extent=ext, cmap='magma', vmin=0, vmax=np.percentile(mean, 99.7), aspect='equal')
    ax.set_title('Reference: four-minute average')
    ax = axes[0, 1]
    ax.set_facecolor(BG)
    ax.plot(way[:, 0], way[:, 1], color=GRID, lw=1.0)
    hit = sr > 0.02
    ax.scatter(sx[~hit], sy[~hit], s=5, color=MUTED, alpha=0.6, linewidths=0)
    ax.scatter(sx[hit], sy[hit], s=18 + 60 * np.clip(sr[hit] / sr.max(), 0, 1), color=ORANGE, alpha=0.9, linewidths=0)
    ax.set(xlim=(0, XMAX), ylim=(-YMAX, YMAX), aspect='equal',
           title=f'{sr.size} readings on one sweep ({hit.mean():.0%} non-zero)')
    ax = axes[1, 0]
    ax.imshow(mean_map, origin='lower', extent=ext, cmap='magma', vmin=0, vmax=np.percentile(mean_map, 99.7), aspect='equal')
    ax.set_title(f'Kernel mean map (r = {corr:.2f} with reference)')
    ax = axes[1, 1]
    ax.imshow(var_map, origin='lower', extent=ext, cmap='viridis', vmin=0, vmax=np.percentile(var_map, 99.7), aspect='equal')
    ax.set_title('Kernel variance map')
    for ax in axes.flat:
        ax.plot(*SOURCE, marker='*', color=TEAL, ms=12, mec=BG)
        ax.set(xlabel='downwind distance (m)', ylabel='crosswind (m)')
    save(fig, 'nav-gas-distribution-map', 'Gas distribution mapping from one sweep',
         'Four panels from a synthetic plume. Top left: the reference time-averaged concentration. Top right: '
         f'{sr.size} point readings collected on one back-and-forth sweep at 0.3 metres per second; most are zero. '
         'Bottom left: the kernel-weighted mean map built from those readings recovers the broad shape of the '
         f'plume, correlation {corr:.2f} with the reference. Bottom right: the kernel variance map is largest '
         'near the source and along the plume axis, where readings fluctuate most.')
    return corr, sr.size, float(hit.mean())


def task_diagram():
    fig, ax = diagram('Finding a source by smell: three sub-tasks and one alternative', size=(10, 5.2), ylim=(0, 5.2))
    cols = [(0.3, '1  Find the plume', 'no signal yet', 'sweep, spiral or cast\nacross the wind', BLUE),
            (3.55, '2  Track it', 'signal comes and goes', 'reactive: surge and cast\nprobabilistic: infotaxis,\nsource-term estimation\nlearned: trained policy', TEAL),
            (6.8, '3  Declare the source', 'when to stop', 'signal and its variance peak,\nbelief collapses,\na camera confirms', ORANGE)]
    for x, head, sub, body, color in cols:
        box(ax, x, 3.65, 2.9, 0.95, head + '\n' + sub, color, fontsize=11.5)
        ax.text(x + 1.45, 2.65, body, ha='center', va='center', color=FG, fontsize=10.5)
    arrow(ax, (3.24, 4.12), (3.52, 4.12), color=MUTED)
    arrow(ax, (6.49, 4.12), (6.77, 4.12), color=MUTED)
    box(ax, 1.9, 0.45, 6.2, 0.95, 'Alternative with no seeking: map the gas distribution\nfrom a planned sweep, then read the map', PURPLE, fontsize=11.5)
    save(fig, 'nav-task-diagram', 'Odour-source localisation as three sub-tasks',
         'Diagram. Three boxes in sequence: find the plume, when there is no signal yet, by sweeping, '
         'spiralling or casting across the wind; track it, when the signal comes and goes, with reactive '
         'surge-and-cast rules, probabilistic methods such as infotaxis and source-term estimation, or a '
         'learned policy; declare the source, deciding when to stop, from a peak in signal and variance, a '
         'collapsed belief, or camera confirmation. A fourth box shows the alternative of mapping the gas '
         'distribution from a planned sweep and reading the map, with no seeking.')


if __name__ == '__main__':
    mean = mean_field()
    task_diagram()
    plume_structure(mean)
    search_strategies(mean)
    gas_distribution_map(mean)
