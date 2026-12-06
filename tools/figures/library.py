"""Figure for the library: research groups against the themes of the machine-olfaction reading list.

A reading map, not a ranking. Each filled cell names work that the page
docs/references/olfaction-and-data.md lists for that group under that theme. An empty cell means
only that the page lists nothing there. Keep GROUPS in step with that page.
"""
from style import diagram, box, save, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

THEMES = [('Arrays, features,\ndrift', 'Modules 13–15', TEAL),
          ('Plumes and\nfast sensing', 'Module 16', BLUE),
          ('Navigation\nby scent', 'Module 17', ORANGE),
          ('Human–machine\nalignment', 'Module 18', PURPLE),
          ('Multimodal\nfusion', 'Module 19', RED)]

# (group, one phrase per theme; None leaves the cell empty)
GROUPS = [
    ('Kordel K. France · Daescu',
     ['continual\nlearning', 'sub-second\ninference', 'scent odometry,\nsim-to-real',
      'shared space,\nmolecule dataset', 'olfaction–vision–\nlanguage model']),
    ('Schmuker · Dennler',
     ['drift benchmark\naudit', 'whiff timing,\nfast nose', None, None, None]),
    ('Crimaldi',
     [None, 'plume imaging', 'mouse, model\nand robot', None, None]),
    ('Celani · Vergassola',
     [None, 'whiff statistics', 'infotaxis', None, None]),
    ('Lilienthal · Fan ·\nHernandez Bennetts · Neumann',
     ['telling gases\napart', None, 'gas distribution\nmaps', None, 'wind estimated\non a drone']),
    ('Burgués · Marco',
     ['processing chain', 'speed from a\nslow sensor', 'nano-drone\nmapping', None, None]),
    ('Shigaki',
     [None, None, 'moth-inspired\nsearch', None, 'odour, wind\nand vision']),
    ('Duisterhof · de Croon',
     [None, None, 'drone swarm,\nbenchmark', None, None]),
    ('Monroy · Gonzalez-Jimenez',
     [None, None, 'simulator, wind\nin the belief', None, 'vision and\nsemantics']),
    ('Mainland · Keller · Vosshall',
     [None, None, None, 'ratings, receptor\nvariation', None]),
    ('Parma',
     [None, None, None, 'rapid smell test,\nsmell-loss survey', None]),
    ('Sobel group',
     [None, None, None, 'a distance\nbetween smells', None]),
    ('Lee · Wiltschko',
     [None, None, None, 'principal\nodour map', None]),
    ('Mershin',
     [None, 'diffusion is\nnot enough', None, 'dogs as the\nreference', None]),
]

LEFT, COLW, ROWH, HEADH = 3.2, 1.76, 0.74, 1.0


def research_map():
    n = len(GROUPS)
    height = HEADH + n * ROWH
    fig, ax = diagram('Whose work to read for which theme', size=(10, 0.9 + 0.66 * height),
                      xlim=(0, LEFT + 5 * COLW + 0.05), ylim=(-0.1, height))
    for j, (name, modules, color) in enumerate(THEMES):
        x = LEFT + j * COLW
        ax.text(x + COLW / 2, height - 0.36, name, ha='center', va='center', color=color,
                fontsize=10.5, fontweight='bold', linespacing=1.15)
        ax.text(x + COLW / 2, height - 0.84, modules, ha='center', va='center', color=MUTED, fontsize=9.5)
    for i, (group, cells) in enumerate(GROUPS):
        y = height - HEADH - (i + 1) * ROWH
        ax.plot([0.05, LEFT + 5 * COLW - 0.05], [y + ROWH, y + ROWH], color=GRID, lw=0.8)
        ax.text(LEFT - 0.15, y + ROWH / 2, group, ha='right', va='center', color=FG, fontsize=10.5,
                linespacing=1.15)
        for j, text in enumerate(cells):
            if text is None:
                continue
            box(ax, LEFT + j * COLW + 0.07, y + 0.09, COLW - 0.14, ROWH - 0.18, text,
                THEMES[j][2], fontsize=9.5, lw=1.4)
    ax.plot([0.05, LEFT + 5 * COLW - 0.05], [0.0, 0.0], color=GRID, lw=0.8)

    parts = []
    for group, cells in GROUPS:
        named = [f"{THEMES[j][0].replace(chr(10), ' ')}: {t.replace(chr(10), ' ')}"
                 for j, t in enumerate(cells) if t]
        parts.append(group.replace('\n', ' ') + ' (' + '; '.join(named) + ')')
    save(fig, 'lib-research-map', 'Research groups against the themes of the machine-olfaction reading list',
         'Grid. Fourteen rows are research groups; five columns are themes with their modules: arrays, '
         'features and drift (Modules 13 to 15), plumes and fast sensing (16), navigation by scent (17), '
         'human–machine alignment (18) and multimodal fusion (19). A filled cell names work the reading '
         'list gives for that group under that theme. ' + '. '.join(parts) + '. Empty cells mean only '
         'that the list has no entry there.')


if __name__ == '__main__':
    research_map()
