"""Figures for "What you will build": signal chain, sensing element, exploded view."""
import numpy as np
from style import (diagram, box, arrow, save, Rectangle, FancyBboxPatch, Circle,
                   BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE)


def signal_chain():
    fig, ax = diagram('The reference build as a signal chain', size=(10, 5.6), ylim=(0, 5.6))
    w, h = 1.62, 0.95
    top = [(0.15, 'Sample\n(test gas or\nsimulated breath)', TEAL, 'B5'),
           (2.15, 'Inlet and\nparticle filter', TEAL, 'B5'),
           (4.15, 'Dryer with\nbypass', TEAL, 'B5'),
           (6.15, 'Straight-through\nflow cell', TEAL, 'B4'),
           (8.15, 'Exhaust', TEAL, '')]
    y = 4.15
    for x, text, color, stage in top:
        box(ax, x, y, w, h, text, color, fontsize=10.5)
        if stage:
            ax.text(x + w / 2, y + h + 0.16, stage, ha='center', color=ORANGE, fontsize=10.5, fontweight='bold')
    for (x, *_), (x2, *_) in zip(top[:-1], top[1:]):
        arrow(ax, (x + w + 0.04, y + h / 2), (x2 - 0.04, y + h / 2), color=TEAL)

    # Sensing element under the flow cell
    box(ax, 6.15, 2.35, w, 1.05, 'Cartridge:\nionic-liquid film\non gold electrode', ORANGE, fontsize=10.5)
    ax.text(6.15 + w + 0.12, 2.87, 'B2, B3', ha='left', va='center', color=ORANGE, fontsize=10.5, fontweight='bold')
    arrow(ax, (6.96, y - 0.04), (6.96, 3.44), color=TEAL, label=None)
    ax.text(7.05, 3.78, 'vapour', color=TEAL, fontsize=10, ha='left', va='center')

    bottom = [(6.15, 'Potentiostat:\ncurrent and\nimpedance', BLUE, 'B1'),
              (4.15, 'Microcontroller\nand timing', BLUE, 'B6'),
              (2.15, 'Radio and\ndata log', BLUE, 'B6'),
              (0.15, 'Calibrated\nreading with\nuncertainty', PURPLE, 'B7')]
    yb = 0.55
    for x, text, color, stage in bottom:
        box(ax, x, yb, w, h, text, color, fontsize=10.5)
        ax.text(x + w / 2, yb - 0.26, stage, ha='center', color=ORANGE, fontsize=10.5, fontweight='bold')
    arrow(ax, (6.96, 2.31), (6.96, yb + h + 0.04), color=BLUE)
    ax.text(7.05, 1.9, 'spring contacts', color=BLUE, fontsize=10, ha='left', va='center')
    for (x, *_), (x2, *_) in zip(bottom[:-1], bottom[1:]):
        arrow(ax, (x - 0.04, yb + h / 2), (x2 + w + 0.04, yb + h / 2), color=BLUE)

    ax.text(8.2, 1.25, 'B8: four elements\nin one cell\nB9: two units\non a mobile base', color=MUTED, fontsize=10, ha='left', va='center')
    ax.text(0.15, 3.25, 'Gas path', color=TEAL, fontsize=11, ha='left')
    ax.text(0.15, 2.9, 'Sensing element', color=ORANGE, fontsize=11, ha='left')
    ax.text(0.15, 2.55, 'Electronics', color=BLUE, fontsize=11, ha='left')
    ax.text(0.15, 2.2, 'B0–B9: build stage', color=ORANGE, fontsize=11, ha='left', fontweight='bold')
    save(fig, 'device-signal-chain',
         'The reference build as a signal chain',
         'Block diagram. Gas path, left to right: sample, inlet and particle filter, dryer with bypass, '
         'straight-through flow cell, exhaust. Under the flow cell sits a cartridge holding an ionic-liquid '
         'film on a gold electrode. Spring contacts connect it to a potentiostat that measures current and '
         'impedance, then a microcontroller, a radio and data log, and a calibrated reading with uncertainty. '
         'Each block is labelled with the build stage, B1 to B7, that produces it; stage B8 adds a four-element '
         'array and stage B9 puts two units on a mobile base.')


def sensing_element():
    fig, ax = diagram('Inside the sensing element (not to scale)', size=(10, 5.4), ylim=(0, 5.6))
    # substrate
    ax.add_patch(Rectangle((0.9, 0.55), 8.2, 0.6, facecolor='#1b2a32', edgecolor=GRID, lw=1.2))
    ax.text(5.0, 0.85, 'insulating substrate', ha='center', va='center', color=MUTED, fontsize=11)
    # gold fingers, alternating combs
    xs = np.linspace(1.9, 7.9, 13)
    for i, x in enumerate(xs):
        ax.add_patch(Rectangle((x - 0.13, 1.15), 0.26, 0.16, facecolor=ORANGE if i % 2 == 0 else BLUE, edgecolor='none'))
    # retaining rim
    for x in (1.15, 8.5):
        ax.add_patch(Rectangle((x, 1.15), 0.35, 1.9, facecolor='#33454e', edgecolor=MUTED, lw=1.0))
    ax.text(1.32, 3.25, 'retaining\nrim', ha='center', va='bottom', color=MUTED, fontsize=10.5)
    # film
    ax.add_patch(Rectangle((1.5, 1.15), 7.0, 1.55, facecolor=TEAL, alpha=0.20, edgecolor=TEAL, lw=1.4))
    ax.text(3.0, 2.38, 'ionic-liquid film', ha='center', va='center', color=TEAL, fontsize=12)
    # thickness marker
    arrow(ax, (9.35, 1.15), (9.35, 2.7), color=FG, style='<|-|>', lw=1.3)
    ax.text(9.5, 1.92, 'L', ha='left', va='center', color=FG, fontsize=13, fontstyle='italic')
    # gas phase and molecules
    rng = np.random.default_rng(4)
    for x, y in zip(rng.uniform(1.6, 8.4, 30), rng.uniform(3.65, 4.65, 30)):
        ax.add_patch(Circle((x, y), 0.055, facecolor=PURPLE, edgecolor='none'))
    for x, y in [(1.9, 2.2), (4.3, 2.5), (5.2, 1.9), (7.2, 2.45), (7.9, 1.75), (6.9, 1.6), (8.1, 2.3)]:
        ax.add_patch(Circle((x, y), 0.055, facecolor=PURPLE, edgecolor='none', alpha=0.9))
    arrow(ax, (1.6, 4.95), (8.4, 4.95), color=MUTED, label='gas flows straight across', lw=1.5)
    # three steps
    arrow(ax, (4.6, 3.35), (4.6, 2.75), color=PURPLE, lw=1.6)
    ax.text(4.75, 3.12, '1  partition into the film (K)', ha='left', va='center', color=FG, fontsize=11)
    arrow(ax, (5.9, 2.55), (5.9, 1.42), color=PURPLE, lw=1.6)
    ax.text(6.05, 2.02, '2  diffuse (D)', ha='left', va='center', color=FG, fontsize=11)
    ax.text(5.0, 0.2, '3  react at a gold finger held at the chosen potential, or change the film’s impedance',
            ha='center', va='center', color=FG, fontsize=11)
    ax.text(2.2, 1.55, 'working comb', color=ORANGE, fontsize=10.5, ha='left')
    ax.text(3.75, 1.55, 'counter comb', color=BLUE, fontsize=10.5, ha='left')
    save(fig, 'device-sensing-element',
         'Cross-section of the sensing element',
         'Schematic cross-section, not to scale. Two interleaved combs of gold fingers sit on an insulating '
         'substrate. A retaining rim holds an ionic-liquid film of thickness L over them. Gas flows straight '
         'across the top. A vapour molecule partitions into the film with coefficient K, diffuses through it '
         'with diffusion coefficient D, and then either reacts at a gold finger held at the chosen potential '
         'or changes the impedance of the film.')


def exploded_view():
    fig, ax = diagram('Cartridge and flow cell, exploded side view (not to scale)', size=(10, 6.0), ylim=(0, 6.4))
    # lid with straight channel
    ax.add_patch(FancyBboxPatch((1.6, 5.0), 5.6, 0.75, boxstyle='round,pad=0.02,rounding_size=0.08',
                                facecolor=BG, edgecolor=TEAL, lw=1.7))
    ax.add_patch(Rectangle((2.0, 5.0), 4.8, 0.28, facecolor=TEAL, alpha=0.22, edgecolor='none'))
    arrow(ax, (0.5, 5.14), (1.95, 5.14), color=TEAL, lw=1.6)
    arrow(ax, (6.85, 5.14), (8.3, 5.14), color=TEAL, lw=1.6)
    ax.text(0.45, 5.42, 'in', color=TEAL, fontsize=11, ha='left')
    ax.text(8.3, 5.42, 'out', color=TEAL, fontsize=11, ha='right')
    ax.text(4.4, 5.5, 'flow lid with one straight channel', ha='center', va='center', color=FG, fontsize=11)
    # gasket
    ax.add_patch(Rectangle((1.9, 4.25), 5.0, 0.16, facecolor=PURPLE, alpha=0.7, edgecolor='none'))
    ax.text(7.45, 4.33, 'gasket', color=PURPLE, fontsize=11, va='center', ha='left')
    # cartridge
    ax.add_patch(FancyBboxPatch((1.6, 2.75), 5.6, 0.75, boxstyle='round,pad=0.02,rounding_size=0.08',
                                facecolor=BG, edgecolor=ORANGE, lw=1.7))
    ax.add_patch(Rectangle((2.6, 3.5), 2.6, 0.12, facecolor='#1b2a32', edgecolor=GRID, lw=1.0))
    ax.add_patch(FancyBboxPatch((2.9, 3.62), 2.0, 0.2, boxstyle='round,pad=0.01,rounding_size=0.09',
                                facecolor=TEAL, alpha=0.45, edgecolor=TEAL, lw=1.0))
    for x in (5.7, 6.1, 6.5):
        ax.add_patch(Rectangle((x, 2.75), 0.22, 0.1, facecolor=ORANGE, edgecolor='none'))
    ax.text(4.4, 3.12, 'removable cartridge', ha='center', va='center', color=FG, fontsize=11)
    ax.text(7.45, 3.72, 'electrode chip\nand film', color=TEAL, fontsize=11, va='center', ha='left')
    ax.text(7.45, 2.78, 'contact pads\n(underside)', color=ORANGE, fontsize=11, va='center', ha='left')
    # spring contacts
    for x in (5.81, 6.21, 6.61):
        ys = np.linspace(1.35, 2.2, 9)
        ax.plot(x + 0.09 * np.array([0, 1, -1, 1, -1, 1, -1, 1, 0]), ys, color=BLUE, lw=1.6)
    ax.text(7.45, 1.8, 'spring contacts', color=BLUE, fontsize=11, va='center', ha='left')
    # base
    ax.add_patch(FancyBboxPatch((1.6, 0.5), 5.6, 0.8, boxstyle='round,pad=0.02,rounding_size=0.08',
                                facecolor=BG, edgecolor=BLUE, lw=1.7))
    ax.text(4.4, 0.9, 'base: potentiostat, microcontroller, radio', ha='center', va='center', color=FG, fontsize=11)
    # assembly lines
    for x in (2.2, 5.3):
        ax.plot([x, x], [1.35, 4.95], color=GRID, lw=1.0, ls=(0, (4, 4)))
    save(fig, 'device-exploded-view',
         'Cartridge and flow cell, exploded side view',
         'Exploded side view, not to scale. From top to bottom: a flow lid with one straight channel, gas '
         'entering at one end and leaving at the other; a gasket; a removable cartridge that carries the '
         'electrode chip and ionic-liquid film on top and contact pads underneath; spring contacts; and a '
         'base holding the potentiostat, microcontroller and radio.')


if __name__ == '__main__':
    signal_chain()
    sensing_element()
    exploded_view()
