"""Figures for the ODK route page: which stages each route does in hardware, and how a kit recording reaches the analyses."""
from style import diagram, box, arrow, save, BG, FG, MUTED, GRID, TEAL, BLUE

GREEN = '#a6e36e'
STAGES = ['B0', 'B1', 'B2', 'B3', 'B4', 'B5', 'B6', 'B7', 'B8', 'B9']
NAMES = ['model', 'potentio-\nstat', 'film', 'potential', 'cartridge', 'sampling\npath', 'base', 'calibra-\ntion',
         'array', 'robot']

# What each route does at each stage: 'build' = make and test hardware, 'kit' = record with a ready-made kit,
# 'data' = analyse the stage's synthetic dataset, 'model' = a calculation that needs no hardware on any route.
ROUTES = [
    ('Bench build', ['model'] + ['build'] * 9),
    ('ODK', ['model'] + ['data'] * 4 + ['kit'] * 5),
    ('Data only', ['model'] + ['data'] * 9),
]
LOOK = {
    'build': (TEAL, 'build'),
    'kit': (GREEN, 'kit'),
    'data': (BLUE, 'data'),
    'model': (MUTED, 'model'),
}


def routes():
    assert all(len(cells) == len(STAGES) for _, cells in ROUTES)
    assert ROUTES[1][1].count('kit') == 5 and ROUTES[1][1].index('kit') == 5      # the kit takes over at B5
    fig, ax = diagram('Three routes through the ten stages', size=(10.5, 4.9), xlim=(0, 12.6), ylim=(0, 5.4))
    x0, w, gap = 2.35, 0.9, 0.1
    for i, (stage, name) in enumerate(zip(STAGES, NAMES)):
        cx = x0 + i * (w + gap) + w / 2
        ax.text(cx, 4.95, stage, ha='center', va='center', color=FG, fontsize=12.5, fontweight='bold')
        ax.text(cx, 4.42, name, ha='center', va='center', color=MUTED, fontsize=9.2, linespacing=1.05)
    for r, (label, cells) in enumerate(ROUTES):
        y = 3.15 - r * 1.0
        ax.text(2.1, y + 0.36, label, ha='right', va='center', color=FG, fontsize=12.5)
        for i, kind in enumerate(cells):
            color, text = LOOK[kind]
            box(ax, x0 + i * (w + gap), y, w, 0.72, text, color=color, fontsize=10.5,
                text_color=color if kind != 'model' else MUTED, lw=1.9 if kind in ('build', 'kit') else 1.3)
    legend = [('build', 'make and test the hardware'), ('kit', 'record with the ready-made kit'),
              ('data', "analyse the stage's synthetic dataset"), ('model', 'calculation only')]
    lx = [0.15, 3.45, 6.7, 10.5]
    for (kind, text), x in zip(legend, lx):
        color, _ = LOOK[kind]
        ax.plot([x, x + 0.32], [0.42, 0.42], color=color, lw=5, solid_capstyle='round')
        ax.text(x + 0.45, 0.42, text, va='center', color=MUTED, fontsize=10)
    save(fig, 'odk-routes', 'Three routes through the ten build stages',
         'A grid of ten build stages, B0 to B9, against three routes. The bench build makes hardware at stages B1 to B9. '
         'The ODK route analyses synthetic data for stages B1 to B4 and records with a ready-made kit for stages B5 to B9. '
         'The data-only route analyses synthetic data at every stage. Stage B0 is a calculation on all three routes.')


def data_flow():
    fig, ax = diagram('From a kit recording to the course analyses', size=(10.5, 5.0), xlim=(0, 12.6), ylim=(0, 5.5))
    h = 1.15
    ya, yb, yc = 3.75, 2.2, 0.65
    box(ax, 0.2, ya, 2.5, h, 'Kit\ngas channels,\ntemperature, humidity,\npressure', color=GREEN, fontsize=10.5)
    box(ax, 3.75, ya, 2.2, h, 'Python client\nstream and log', color=GREEN, fontsize=10.5)
    box(ax, 7.0, ya, 2.5, h, 'session.csv\nUID, TIMESTAMP,\none column a channel', color=FG, fontsize=10.5)
    arrow(ax, (2.75, ya + h / 2), (3.7, ya + h / 2), color=GREEN, label='Bluetooth', fontsize=9.5, dy=0.2)
    arrow(ax, (6.0, ya + h / 2), (6.95, ya + h / 2), color=MUTED, label='export', fontsize=9.5, dy=0.2)
    box(ax, 0.2, yb, 2.5, h, 'Reference build\nfilm, potentiostat,\nbase electronics', color=TEAL, fontsize=10.5)
    box(ax, 3.75, yb, 2.2, h, 'Its own log\nstage B6', color=TEAL, fontsize=10.5)
    arrow(ax, (2.75, yb + h / 2), (3.7, yb + h / 2), color=TEAL)
    box(ax, 3.75, yc, 2.2, h, 'Synthetic dataset\nfor every stage', color=BLUE, fontsize=10.5)
    box(ax, 10.15, yb, 2.25, h, 'Stage analyses\nand lab\nnotebooks', color=BLUE, fontsize=10.5)
    arrow(ax, (9.55, ya + 0.25), (10.5, yb + h + 0.05), color=MUTED)
    arrow(ax, (6.0, yb + h / 2), (10.1, yb + h / 2), color=MUTED)
    arrow(ax, (6.0, yc + h / 2), (10.5, yb - 0.05), color=MUTED)
    ax.text(6.3, 0.18, 'Three sources, one analysis: readings against time, with the conditions logged beside them.',
            ha='center', va='center', color=MUTED, fontsize=10)
    save(fig, 'odk-data-flow', 'How a kit recording reaches the course analyses',
         'Block diagram. A ready-made kit sends gas, temperature, humidity and pressure readings over Bluetooth to a Python '
         'client, which exports a CSV file with a device identifier, a timestamp and one column per channel. The reference '
         'build writes its own log at stage B6, and every stage also has a synthetic dataset. All three feed the same stage '
         'analyses and lab notebooks.')


if __name__ == '__main__':
    routes()
    data_flow()
