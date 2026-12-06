"""Complementary learning routes and the local ODK recording-to-evidence workflow."""
from style import diagram, box, arrow, save as save_figure, OUT, FG, MUTED, TEAL, ORANGE, BLUE

ODK_STAGES = [
    ('O0', 'First\nrecording'),
    ('O1', 'Trustworthy\ndataset'),
    ('O2', 'Baseline +\nenvironment'),
    ('O3', 'Response +\nrecovery'),
    ('O4', 'Held-out\nsessions'),
    ('O5', 'SDK +\napplication'),
    ('O6', 'Olfactory\nrobotics'),
    ('O7', 'OVLM +\ncapstone'),
]


def save(fig, slug, title, description):
    save_figure(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().splitlines()) + '\n')


def routes():
    fig, ax = diagram('Two practical paths, one scientific foundation',
                      size=(11.5, 5.7), xlim=(0, 12.6), ylim=(0, 6.0))
    ax.text(0.2, 5.55, 'PATH A  ·  Scentience ODK (recommended)',
            color=TEAL, fontsize=12, fontweight='bold', va='center')
    x0, w, gap, y, h = 0.2, 1.35, 0.2, 3.85, 1.32
    for i, (stage, label) in enumerate(ODK_STAGES):
        x = x0 + i * (w + gap)
        box(ax, x, y, w, h, '', color=TEAL, lw=2)
        ax.text(x + w / 2, y + 1.02, stage, ha='center', va='center',
                color=TEAL, fontsize=12.5, fontweight='bold')
        ax.text(x + w / 2, y + 0.48, label, ha='center', va='center',
                color=FG, fontsize=10, linespacing=1.15)
        if i < len(ODK_STAGES) - 1:
            arrow(ax, (x + w + 0.035, y + h / 2),
                  (x + w + gap - 0.035, y + h / 2), color=TEAL, lw=1.3)

    ax.text(0.2, 3.22, 'PATH B  ·  Independent reference build', color=ORANGE,
            fontsize=12, fontweight='bold', va='center')
    box(ax, 0.2, 1.85, 12.2, 0.95,
        'B0–B3  Model + sensing element     →     B4–B7  Instrument + calibration     →     B8–B9  Array + robot',
        color=ORANGE, fontsize=11)
    ax.text(6.3, 1.12, 'Shared: scientific modules · computational labs · reproducible evidence',
            color=FG, fontsize=12, ha='center', va='center')
    ax.text(6.3, 0.5, 'Public data, replay and labelled simulations support either path when hardware is unavailable.',
            color=MUTED, fontsize=10.5, ha='center', va='center')
    save(fig, 'odk-routes', 'Two practical paths with shared scientific foundations',
         'Recommended Path A uses the Scentience ODK across eight stages: first recording, '
         'dataset, environment, recovery, held-out evaluation, programming, robotics and capstone. '
         'Path B builds an independent teaching instrument across B0 to B9. Both share the '
         'scientific modules, computational labs and evidence methods. Public data, replay '
         'and labelled simulations provide access when hardware is unavailable.')



def data_flow():
    fig, ax = diagram('Keep a local evidence trail from the first recording',
                      size=(11.5, 5.5), xlim=(0, 12.6), ylim=(0, 5.8))
    x0, w, gap, y, h = 0.15, 2.1, 0.45, 3.45, 1.35
    steps = [
        ('ODK\ncompound outputs\ntemperature + humidity', TEAL),
        ('Local app or SDK\nobserve and record', TEAL),
        ('Untouched export\n+ session notes', TEAL),
        ('Quality checks\nunits · timing · gaps', BLUE),
        ('Analysis\n+ held-out evaluation', BLUE),
    ]
    ax.text(0.15, 5.28, 'LOCAL RECORDING AND ANALYSIS', color=TEAL,
            fontsize=12, fontweight='bold', va='center')
    for i, (label, color) in enumerate(steps):
        x = x0 + i * (w + gap)
        box(ax, x, y, w, h, label, color=color, fontsize=10.5)
        if i < len(steps) - 1:
            arrow(ax, (x + w + 0.04, y + h / 2),
                  (x + w + gap - 0.04, y + h / 2), color=MUTED, lw=1.5)

    # Cloud inference is a deliberate branch from recorded inputs, not a
    # requirement of local acquisition or the core analysis workflow.
    branch_x = x0 + 2 * (w + gap) + w / 2
    arrow(ax, (branch_x, y - 0.06), (branch_x, 2.08), color=ORANGE, lw=1.8)
    ax.text(branch_x + 0.18, 2.75, 'Optional · choose inputs to send',
            color=ORANGE, fontsize=10.5, va='center')
    box(ax, 3.85, 0.8, 4.9, 1.2,
        'Cloud inference\nOpt-in data transfer · service access required',
        color=ORANGE, fontsize=11.5)
    ax.text(6.3, 0.22, 'Keep model outputs separate from observations; record the inference mode.',
            color=MUTED, fontsize=10.5, ha='center', va='center')
    save(fig, 'odk-data-flow', 'From a local ODK recording to reproducible evidence',
         'A left-to-right local workflow: ODK compound, temperature and humidity outputs; '
         'a local app or SDK that observes and records; an untouched export with session notes; '
         'quality checks of units, timing and gaps; and analysis with held-out evaluation. '
         'An optional branch sends chosen recorded inputs to cloud inference with deliberate '
         'opt-in transfer and service access. Cloud inference is separate from the core local workflow. '
         'Model outputs remain separate from observations, with the inference mode recorded.')


if __name__ == '__main__':
    routes()
    data_flow()
