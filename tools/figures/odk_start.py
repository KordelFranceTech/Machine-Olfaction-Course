"""Figures for the "ODK: Getting Started" page.

Run from the repository root:  python3 tools/figures/odk_start.py

Everything here is a concept picture or seeded synthetic data. Nothing is a kit recording.
"""
from style import *  # noqa: F401,F403
from style import figure, diagram, box, arrow, save

GREEN = '#a6e36e'
YELLOW = '#ffd166'


def _save(fig, slug, title, description):
    save(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().split('\n')))


INTERFACES = [
    ('See live readings,\nrecord and export', 'Mobile app', 'a phone\nno code, no key', GREEN),
    ('Read one or more nearby kits\nfrom a short script', 'Bluetooth API', 'an API key\nBluetooth 4.0 or later', TEAL),
    ('Feed readings to a networked\napplication or a ground robot', 'Sockets API', 'an API key\na network link to the kit', BLUE),
    ('Fly with scent\nin the loop', 'UAV Sockets API', 'an API key\na drone and a safe test space', ORANGE),
    ('Turn readings into words,\nvectors or regions of a photo', 'Models', 'app: nothing more\nlocal: pip extras · hosted: a key',
     PURPLE),
    ('Practise before\nthe hardware arrives', 'Simulation\nenvironments', 'Python\nGymnasium or Isaac Sim', YELLOW),
]


def which_interface():
    rows = len(INTERFACES)
    rowh = 0.98
    height = 0.55 + rows * rowh
    fig, ax = diagram('Which interface, when', size=(10, 0.95 + 0.98 * height), xlim=(0, 10), ylim=(0, height))
    cols = [(0.1, 3.75), (4.45, 2.35), (7.25, 2.65)]
    for (x, w), head in zip(cols, ['YOU WANT TO', 'USE', 'YOU NEED']):
        ax.text(x + w / 2, height - 0.22, head, ha='center', va='center', color=MUTED, fontsize=10.5,
                fontweight='bold')
    for i, (want, use, need, color) in enumerate(INTERFACES):
        y = height - 0.55 - (i + 1) * rowh + 0.1
        h = rowh - 0.2
        box(ax, cols[0][0], y, cols[0][1], h, want, GRID, fontsize=10.5, lw=1.3)
        box(ax, cols[1][0], y, cols[1][1], h, use, color, fontsize=11.5, text_color=color, lw=2.0)
        ax.text(cols[2][0] + 0.1, y + h / 2, need, ha='left', va='center', color=FG, fontsize=10, linespacing=1.35)
        arrow(ax, (cols[0][0] + cols[0][1] + 0.08, y + h / 2), (cols[1][0] - 0.08, y + h / 2), color=color, lw=1.6)
        ax.plot([cols[1][0] + cols[1][1] + 0.1, cols[2][0] - 0.02], [y + h / 2, y + h / 2], color=GRID, lw=1.2)
    _save(fig, 'odk-start-interfaces', 'Which Scentience ODK interface to use for which job',
          'Six rows, each a job, the interface to use and what it needs. See live readings, record and export: the '
          'mobile app, which needs a phone and no code or key. Read one or more nearby kits from a short script: the '
          'Bluetooth API, which needs an API key and Bluetooth 4.0 or later. Feed readings to a networked application '
          'or a ground robot: the Sockets API, which needs an API key and a network link to the kit. Fly with scent in '
          'the loop: the UAV Sockets API, which needs an API key, a drone and a safe test space. Turn readings into '
          'words, vectors or regions of a photo: the models, which need nothing more in the app, pip extras when run '
          'locally and a key when hosted. Practise before the hardware arrives: the simulation environments, which '
          'need Python with Gymnasium or Isaac Sim.')


COLUMNS = ['App', 'Bluetooth\nAPI', 'Sockets\nAPI', 'UAV\nSockets', 'Models', 'Simulation']
# 2 = needed, 1 = optional, 0 = not used
APPS = [
    ('1 · Room-air diary', [2, 0, 0, 0, 0, 0], '10 minutes', GREEN),
    ('2 · Ventilation rate of a room', [2, 0, 0, 0, 0, 0], '1 hour', GREEN),
    ('3 · Fermentation and ripening', [2, 0, 0, 0, 0, 0], 'an evening', GREEN),
    ('4 · Tell two smells apart', [2, 1, 0, 0, 0, 0], 'three short days', TEAL),
    ('5 · A scent trigger', [0, 2, 0, 0, 0, 0], '1 hour', TEAL),
    ('6 · Two kits, one source', [0, 2, 0, 0, 0, 0], 'an afternoon', TEAL),
    ('7 · A rover that follows its nose', [0, 0, 2, 0, 0, 1], 'a weekend', ORANGE),
    ('8 · Drone search, simulated first', [0, 0, 0, 2, 0, 2], 'a day, simulated', ORANGE),
    ('9 · Ask what a smell means', [1, 0, 0, 0, 2, 0], '15 minutes', PURPLE),
    ('10 · Search places by smell and sight', [0, 2, 0, 0, 2, 0], 'an afternoon', PURPLE),
]


def ten_applications():
    n = len(APPS)
    rowh, headh = 0.52, 0.95
    left, colw, right = 3.85, 0.86, 1.75
    width = left + len(COLUMNS) * colw + right
    height = headh + n * rowh + 0.5
    fig, ax = diagram('Ten applications and what each one uses', size=(10, 0.8 + 0.62 * height),
                      xlim=(0, width), ylim=(0, height))
    for j, name in enumerate(COLUMNS):
        ax.text(left + (j + 0.5) * colw, height - headh / 2, name, ha='center', va='center', color=MUTED,
                fontsize=9.5, fontweight='bold', linespacing=1.2)
    ax.text(left + len(COLUMNS) * colw + 0.2, height - headh / 2, 'First result\n(estimate)', ha='left',
            va='center', color=MUTED, fontsize=9.5, fontweight='bold', linespacing=1.2)
    for i, (name, uses, time, color) in enumerate(APPS):
        y = height - headh - (i + 1) * rowh
        ax.plot([0.05, width - 0.05], [y + rowh, y + rowh], color=GRID, lw=0.8)
        ax.add_patch(Rectangle((0.05, y + 0.08), 0.09, rowh - 0.16, facecolor=color, edgecolor='none'))
        ax.text(0.28, y + rowh / 2, name, ha='left', va='center', color=FG, fontsize=11)
        for j, use in enumerate(uses):
            cx, cy = left + (j + 0.5) * colw, y + rowh / 2
            if use == 2:
                ax.plot([cx], [cy], marker='o', markersize=11, color=color)
            elif use == 1:
                ax.plot([cx], [cy], marker='o', markersize=10, markerfacecolor=BG, markeredgecolor=color,
                        markeredgewidth=1.8)
        ax.text(left + len(COLUMNS) * colw + 0.2, y + rowh / 2, time, ha='left', va='center', color=FG, fontsize=10)
    ybase = height - headh - n * rowh
    ax.plot([0.05, width - 0.05], [ybase, ybase], color=GRID, lw=0.8)
    ax.plot([0.25], [0.22], marker='o', markersize=10, color=MUTED)
    ax.text(0.45, 0.22, 'needed', ha='left', va='center', color=MUTED, fontsize=9.5)
    ax.plot([1.6], [0.22], marker='o', markersize=9, markerfacecolor=BG, markeredgecolor=MUTED, markeredgewidth=1.8)
    ax.text(1.8, 0.22, 'optional', ha='left', va='center', color=MUTED, fontsize=9.5)
    legend = [(GREEN, 'app only'), (TEAL, 'a short script'), (ORANGE, 'a robot'), (PURPLE, 'a model')]
    x = 3.3
    for color, label in legend:
        ax.add_patch(Rectangle((x, 0.12), 0.09, 0.2, facecolor=color, edgecolor='none'))
        ax.text(x + 0.18, 0.22, label, ha='left', va='center', color=MUTED, fontsize=9.5)
        x += 0.5 + 0.105 * len(label)

    words = {2: 'needs', 1: 'can also use'}
    parts = []
    for name, uses, time, _ in APPS:
        bits = []
        for level in (2, 1):
            cols = [COLUMNS[j].replace('\n', ' ') for j, u in enumerate(uses) if u == level]
            if cols:
                bits.append(f"{words[level]} {' and '.join(cols)}")
        parts.append(f"{name.replace(' · ', ', ')}: {'; '.join(bits)}; first result in about {time}")
    _save(fig, 'odk-start-ten-applications', 'Ten quick applications of the Scentience ODK and the interface each uses',
          'Grid of ten applications against six interfaces: the app, the Bluetooth API, the Sockets API, the UAV '
          'Sockets API, the models and the simulation environments, with an estimated time to a first result. '
          + '. '.join(parts) + '. The times are estimates for planning, not measurements.')


def scent_trigger():
    """Baseline, threshold and three-in-a-row rule. Synthetic, seeded."""
    rng = np.random.default_rng(7)
    t = np.arange(0, 20 * 60, 2.0)                       # one reading every 2 s for 20 min
    y = 600 + rng.normal(0, 6, t.size)
    y += 2.0 * np.sin(2 * np.pi * t / 900)               # slow wobble inside the noise
    spike = np.argmin(np.abs(t - 7.5 * 60))
    y[spike] += 70                                       # one stray reading
    start = 12 * 60
    on = t >= start
    rise = 1 - np.exp(-(t[on] - start) / 25)
    fall = np.exp(-np.clip(t[on] - start - 150, 0, None) / 110)
    y[on] += 95 * rise * fall

    base = y[t < 4 * 60]
    mu, sd = base.mean(), base.std(ddof=1)
    limit = mu + 5 * sd
    above = y > limit
    streak = np.zeros(t.size, dtype=int)
    for i in range(t.size):
        streak[i] = (streak[i - 1] + 1 if i else 1) if above[i] else 0
    fire = int(np.argmax(streak >= 3))

    fig, ax = figure(size=(10, 4.9))
    tm = t / 60
    ax.axvspan(0, 4, color=TEAL, alpha=0.10, lw=0)
    ax.text(2, y.max() + 4, 'baseline window', ha='center', va='bottom', color=TEAL, fontsize=11)
    ax.plot(tm, y, color=FG, lw=1.3)
    ax.axhline(mu, color=TEAL, lw=1.6)
    ax.axhline(limit, color=ORANGE, lw=1.8, ls='--')
    ax.text(0.15, limit + 2.5, 'threshold: mean + 5 standard deviations', ha='left', va='bottom', color=ORANGE,
            fontsize=10.5)
    ax.text(19.9, mu - 3.5, 'baseline mean', ha='right', va='top', color=TEAL, fontsize=11)
    ax.plot([tm[spike]], [y[spike]], marker='o', markersize=9, markerfacecolor=BG, markeredgecolor=MUTED,
            markeredgewidth=1.8)
    ax.annotate('one stray reading:\nignored', (tm[spike], y[spike]), xytext=(5.6, y[spike] + 14), color=MUTED,
                fontsize=11, ha='center', va='bottom', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.2))
    ax.plot([tm[fire]], [y[fire]], marker='o', markersize=10, color=RED)
    ax.annotate('third reading in a row\nabove the threshold:\ntrigger', (tm[fire], y[fire]),
                xytext=(9.6, y[fire] + 26), color=RED, fontsize=11, ha='center', va='bottom',
                arrowprops=dict(arrowstyle='-', color=RED, lw=1.2))
    ax.set(xlim=(0, 20), ylim=(mu - 30, y.max() + 22), xlabel='time (minutes)',
           ylabel='one channel (reported units)')
    ax.set_title('A scent trigger needs a baseline, a threshold and a rule for stray readings')
    ax.grid(alpha=0.35)
    _save(fig, 'odk-start-scent-trigger', 'A scent trigger: baseline, threshold and a three-in-a-row rule',
          f'Synthetic data. One channel recorded every 2 seconds for 20 minutes. The first 4 minutes are the baseline '
          f'window, with mean {mu:.0f} and standard deviation {sd:.1f} in the reported units. A dashed threshold sits '
          f'5 standard deviations above the mean, at {limit:.0f}. A single stray reading at 7.5 minutes crosses the '
          f'threshold and is ignored. An event that begins at 12 minutes crosses it for three readings in a row at '
          f'{tm[fire]:.1f} minutes, which is where the trigger fires.')
    return mu, sd, limit, tm[fire]


def two_kits():
    """Two kits either side of one source: the nearer one rises first. Synthetic, seeded."""
    rng = np.random.default_rng(21)
    t = np.arange(-30, 240, 1.0)

    def trace(delay, gain, tau):
        y = np.zeros_like(t)
        on = t >= delay
        y[on] = gain * (1 - np.exp(-(t[on] - delay) / tau))
        return y

    near = trace(18, 60, 28) + rng.normal(0, 1.6, t.size)
    far = trace(54, 34, 40) + rng.normal(0, 1.6, t.size)

    def onset(y):
        base = y[t < 0]
        limit = base.mean() + 5 * base.std(ddof=1)
        above = y > limit
        for i in range(2, t.size):
            if above[i] and above[i - 1] and above[i - 2]:
                return t[i - 2]
        return np.nan

    t_near, t_far = onset(near), onset(far)
    fig, ax = figure(size=(10, 4.9))
    ax.axvline(0, color=MUTED, lw=1.4, ls=':')
    ax.text(-2, 66, 'source uncovered', ha='right', va='top', color=MUTED, fontsize=11)
    ax.plot(t, near, color=TEAL, lw=2.2, label='kit A, 0.5 m from the source')
    ax.plot(t, far, color=ORANGE, lw=2.2, label='kit B, 1.5 m from the source')
    for tt, color in ((t_near, TEAL), (t_far, ORANGE)):
        ax.axvline(tt, color=color, lw=1.2, ls='--')
    ax.annotate('', (t_far, -9), (t_near, -9), arrowprops=dict(arrowstyle='<->', color=FG, lw=1.4))
    ax.text((t_near + t_far) / 2, -11.5, f'{t_far - t_near:.0f} s between first rises', ha='center', va='top',
            color=FG, fontsize=11)
    ax.set(xlim=(-30, 240), ylim=(-20, 70), xlabel='time since the source was uncovered (s)',
           ylabel='change from baseline (reported units)')
    ax.set_title('Two kits, one source: the nearer kit rises first and higher')
    ax.legend(loc='lower right')
    ax.grid(alpha=0.35)
    _save(fig, 'odk-start-two-kits', 'Two kits either side of one source: the nearer kit rises first',
          f'Synthetic data. The change from baseline of one channel on two kits, plotted against time since a source '
          f'was uncovered. Kit A, 0.5 metres from the source, first rises at {t_near:.0f} seconds and levels off near '
          f'60 units. Kit B, 1.5 metres away, first rises at {t_far:.0f} seconds and reaches about 34 units. The gap '
          f'between first rises is {t_far - t_near:.0f} seconds.')
    return t_near, t_far


if __name__ == '__main__':
    which_interface()
    ten_applications()
    print('trigger: mean %.1f, sd %.2f, limit %.1f, fires at %.2f min' % scent_trigger())
    print('two kits: first rises at %.0f s and %.0f s' % two_kits())
