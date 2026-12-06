"""Original sampler and decision-workflow diagrams for the independent reference build."""
from style import diagram, box, arrow, save as save_figure, OUT, FG, MUTED, TEAL, ORANGE, BLUE, RED


def save(fig, slug, title, description):
    save_figure(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().splitlines()) + '\n')


def sample_workflow():
    fig, ax = diagram('A stored sample needs its own history', size=(11, 5.8),
                      xlim=(0, 12), ylim=(0, 6))
    x = [0.15, 4.2, 8.25]
    labels = [
        'FILL\nControlled test gas → inlet\nOutlet closed\nRecord fill time and volume',
        'SEAL + STORE\nBoth ports closed\nKeep the same sample ID\nRecord duration and conditions',
        'RECONNECT + REPLAY\nInlet closed; outlet open\nBag → cell → meter → pump\nRecord delivery and reading time',
    ]
    for xpos, label in zip(x, labels):
        box(ax, xpos, 3.45, 3.6, 1.65, label, color=TEAL, fontsize=11.3)
    arrow(ax, (3.82, 4.28), (4.13, 4.28), color=TEAL)
    arrow(ax, (7.87, 4.28), (8.18, 4.28), color=TEAL)
    ax.text(6, 2.9, 'Use rated closures and valves; verify their direction before sampling.',
            ha='center', va='center', fontsize=11, color=MUTED)
    box(ax, 0.45, 0.95, 4.9, 1.25,
        'MATCHED BLANK\nSame bag type, fill volume, storage and path',
        color=BLUE, fontsize=11.5)
    box(ax, 6.65, 0.95, 4.9, 1.25,
        'FRESH REFERENCE\nMeasured before and after the stored sample',
        color=ORANGE, fontsize=11.5)
    ax.text(6, 0.35, 'Compare blank, reference and sample: storage loss, background and drift are different questions.',
            ha='center', va='center', fontsize=10.5, color=FG)
    save(fig, 'build-sample-fill-seal-replay', 'Fill, seal, store and replay a test-gas sample',
         'Three stages for a purchased low-pressure sampling bag. Fill with controlled test gas through its inlet '
         'while the outlet is closed, recording time and volume. Seal both ports, retain a sample identifier, '
         'and log storage duration and conditions. Reconnect with inlet closed and outlet open; a downstream pump '
         'draws the sample through the cell and flow meter. Verify valve directions and ratings. A matched blank '
         'and fresh references before and after the sample distinguish background, storage change and instrument drift.')


def decision_workflow():
    fig, ax = diagram('Acquisition and event decisions are separate states', size=(11.5, 6),
                      xlim=(0, 12.6), ylim=(0, 6.5))
    ax.text(0.15, 6.05, 'ACQUISITION  ·  Log the state with every record',
            color=TEAL, fontsize=12, fontweight='bold', va='center')
    stages = ['Check\nidentity + self-test', 'Flush + settle\nreference conditions',
              'Measure\nvalid observations', 'Purge / recover\nheat only if allowed',
              'Cool + recheck\nblank + reference']
    for i, label in enumerate(stages):
        xpos = 0.15 + i * 2.55
        box(ax, xpos, 4.4, 2.1, 1.15, label, color=TEAL, fontsize=10.5)
        if i < 4:
            arrow(ax, (xpos + 2.15, 4.975), (xpos + 2.5, 4.975), color=TEAL)
    ax.text(6.3, 3.95, 'Recheck passes → next measurement cycle. Any fault → invalidate the chemical decision.',
            ha='center', va='center', color=MUTED, fontsize=10.8)
    ax.text(0.15, 3.25, 'DECISION  ·  A classroom indicator, separate from measurement validity',
            color=ORANGE, fontsize=11.7, fontweight='bold', va='center')
    box(ax, 0.15, 1.35, 3.05, 1.2, 'INVALID / WARMING\nNo chemical decision\nKeep the reason', color=RED, fontsize=11)
    box(ax, 4.1, 1.35, 3.05, 1.2, 'READY\nValid measurements\nOn-condition not met', color=BLUE, fontsize=11)
    box(ax, 9.35, 1.35, 3.05, 1.2, 'EVENT\nValid measurements\nOn-condition met', color=ORANGE, fontsize=11)
    arrow(ax, (7.23, 2.2), (9.27, 2.2), color=ORANGE,
          label='on threshold + dwell', fontsize=9.5, dy=0.25)
    arrow(ax, (9.27, 1.6), (7.23, 1.6), color=BLUE,
          label='off threshold + dwell', fontsize=9.5, dy=-0.34)
    ax.text(6.3, 0.53, 'Freeze thresholds before evaluation. Count false events, missed events and invalid periods.',
            ha='center', va='center', color=FG, fontsize=10.7)
    save(fig, 'build-acquisition-decision-states', 'Separate acquisition states from a recorded event indicator',
         'The acquisition cycle checks identity, flushes and settles, measures, purges or regenerates only when allowed, '
         'then cools and rechecks a blank and reference before repeating. Every record retains its acquisition state. '
         'A separate decision is invalid or warming whenever quality checks fail, ready for valid measurements '
         'without the on-condition, or event when a predefined threshold and dwell are met. A lower off threshold '
         'and its dwell return the decision to ready. This is a classroom indicator, not a safety alarm.')


if __name__ == '__main__':
    sample_workflow()
    decision_workflow()
