"""Figures and "Did you know?" spots for the study pages: assessments, problem set, solutions,
mathematics reference, site map, course plan, teaching guide and benchmark card.

Run from the repository root:

    python3 tools/figures/visuals_study.py                 # everything
    python3 tools/figures/visuals_study.py solutions math  # only the groups named

Where a page states a number in a table, the figure reads it from that page; where the text is too free
in form to parse, the value is written out below and checked against the page with an assertion. Charts
of worked answers are computed from the formulas on the solutions page and checked against its numbers.
"""
import math
import re
import sys
import textwrap

import matplotlib.colors
from matplotlib.patches import Ellipse, FancyArrowPatch

from style import (plt, np, figure, diagram, box, arrow, save as save_figure, ROOT, OUT, BG, FG, MUTED, GRID,
                   TEAL, ORANGE, BLUE, PURPLE, RED, Rectangle, Circle, Polygon, FancyBboxPatch)
from spot import spot, save_spot, PINK, GREEN

DOCS = ROOT / 'docs'
SMALL = 11                      # the smallest text on a full-width figure
DASH = (0, (5, 3))
R_GAS, FARADAY, T25 = 8.314, 96485.0, 298.15


def save(fig, slug, title, description):
    save_figure(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().split('\n')))


def tint(color, alpha=0.16):
    """A translucent fill that keeps the outline of a patch at full strength."""
    return matplotlib.colors.to_rgba(color, alpha)


def page(name):
    return (DOCS / name).read_text()


def table_rows(text, heading):
    """Cells of every body row of the first table after a '## heading'."""
    section = text.split(f'## {heading}', 1)[1].split('\n## ', 1)[0]
    rows = [line for line in section.splitlines() if line.startswith('|')]
    return [[cell.strip() for cell in line.strip('|').split('|')] for line in rows[2:]]


def plain(cell):
    """Markdown link and emphasis syntax removed."""
    return re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', cell).replace('**', '').replace('*', '')


def wrap(text, width):
    return '\n'.join(textwrap.wrap(text, width, break_long_words=False))


def label(ax, x, y, text, color=FG, size=SMALL, ha='center', va='center', weight='normal', **kw):
    return ax.text(x, y, text, color=color, fontsize=size, ha=ha, va=va, fontweight=weight, **kw)


def parts():
    """Number, name and module span of the five parts, from the course plan."""
    found = []
    for cells in table_rows(page('curriculum.md'), 'Five parts'):
        number, name = cells[0].split(' · ')
        first, last = (int(v) for v in re.search(r'Modules \[(\d+)–(\d+)\]', cells[1]).groups())
        found.append((int(number), name, first, last))
    assert [(p[0], p[2], p[3]) for p in found] == [(1, 1, 3), (2, 4, 6), (3, 7, 11), (4, 12, 15), (5, 16, 20)]
    return found


def problems_by_part():
    """Problem numbers under each '## Part N' heading of the problem set."""
    text = page('assessments/problem-set.md')
    found = {}
    for chunk in text.split('\n## Part ')[1:]:
        found[int(chunk[0])] = [int(v) for v in re.findall(r'^\*\*(\d+) · ', chunk, re.M)]
    assert sum(len(v) for v in found.values()) == 24 and found[1] == [1, 2, 3, 4] and found[5][-1] == 24
    return found


def run(numbers):
    """[1, 2, 3, 4] -> '1–4'."""
    return f'{numbers[0]}–{numbers[-1]}' if len(numbers) > 1 else str(numbers[0])


# ---------------------------------------------------------------- assessments/index.md
def marked_evidence():
    rows = table_rows(page('assessments/index.md'), 'What is marked')
    found = [(plain(cells[0]), int(cells[1].split()[0])) for cells in rows]
    assert [w for _, w in found] == [30, 25, 20, 25]
    return found


def assess_evidence_by_part():
    """Which checkpoints, labs and problems belong to each part; read from the course plan and the problem set."""
    weights = marked_evidence()
    plan = table_rows(page('curriculum.md'), 'Five parts')
    path_a = [', '.join(re.findall(r'\[(O\d(?:–O\d)?)\]', cells[3])) for cells in plan]
    path_b = [', '.join(re.findall(r'\[(B\d(?:–B\d)?)\]', cells[4])) for cells in plan]
    assert path_a == ['O0–O1', 'O2–O3', 'O1–O3, O5', 'O4', 'O6–O7'] and path_b == ['B0–B1', 'B2–B3', 'B4–B7', 'B8', 'B9']
    labs = []
    for cells in plan:
        found = re.search(r'Labs? (.+)$', cells[1]).group(1)
        span = re.search(r'\[(\d+)–(\d+)\]', found)
        numbers = list(range(int(span.group(1)), int(span.group(2)) + 1)) if span else [int(v) for v in re.findall(r'\[(\d+)\]', found)]
        labs.append([n for n in numbers if n != 8])                        # Lab 08 is the capstone: the dossier row
    assert labs == [[1], [3], [2, 4], [5, 6], [7, 9, 10, 11]]
    assert 'Labs 01 to 07 and 09 to 11' in weights[1][0] and 'Lab 08' in page('assessments/index.md')
    problems = problems_by_part()

    fig, ax = diagram('', size=(11, 5.7), xlim=(0, 16), ylim=(0, 8.55))
    x0, width, gap = 4.25, 2.25, 0.09
    xs = [x0 + k * (width + gap) for k in range(5)]
    label(ax, 0.1, 8.25, 'WHAT IS MARKED, AND THE PART OF THE COURSE IT COMES FROM', TEAL, 12, ha='left', weight='bold')
    for (number, name, _, _), x in zip(parts(), xs):
        ax.add_patch(Rectangle((x, 0.55), width, 7.3, facecolor=GRID, edgecolor='none', alpha=0.22))
        label(ax, x + width / 2, 7.5, f'Part {number}', FG, 12, weight='bold')
        label(ax, x + width / 2, 6.92, wrap(name, 14), MUTED, SMALL, linespacing=1.1)

    def row(y, h, weight, name, color, cells):
        label(ax, 0.1, y + h / 2, f'{weight} %', color, 15, ha='left', weight='bold')
        label(ax, 1.3, y + h / 2, name, FG, SMALL, ha='left', linespacing=1.1)
        for x, text in zip(xs, cells):
            if text:
                box(ax, x + 0.1, y, width - 0.2, h, text, color=color, fontsize=SMALL, lw=1.6)
                ax.texts[-1].set_linespacing(1.1)

    label(ax, 0.1, 5.62, '30 %', FG, 15, ha='left', weight='bold')
    label(ax, 1.3, 5.62, 'Acceptance\ntests', FG, SMALL, ha='left', linespacing=1.1)
    for x, a, b in zip(xs, path_a, path_b):
        box(ax, x + 0.1, 5.7, width - 0.2, 0.62, a, color=TEAL, fontsize=SMALL, lw=1.6)
        box(ax, x + 0.1, 4.92, width - 0.2, 0.62, b, color=ORANGE, fontsize=SMALL, lw=1.6)
    label(ax, 4.1, 6.01, 'A · ODK', TEAL, SMALL, ha='right')
    label(ax, 4.1, 5.23, 'B · build', ORANGE, SMALL, ha='right')
    row(3.6, 0.92, 25, 'Labs', PURPLE,
        [wrap(('Lab ' if len(n) == 1 else 'Labs ') + ', '.join(f'{v:02d}' for v in n), 13) for n in labs])
    row(2.5, 0.72, 20, 'Problem set', BLUE, ['Problems\u00a0' + run(problems[k]) for k in range(1, 6)])
    row(1.0, 0.92, 25, 'Design dossier\nand defence', RED, ['', '', '', '', 'Lab 08,\nthe capstone'])
    arrow(ax, (xs[0] + 0.15, 1.3), (xs[4] + 0.02, 1.3), color=RED, lw=1.4)
    label(ax, (xs[0] + xs[4]) / 2, 1.6, 'evidence from every part goes into the dossier', RED, SMALL)
    assert sum(w for _, w in weights) == 100
    label(ax, 0.1, 0.2, 'Choose Path A or Path B for the 30 %. The other three pieces are the same on both.', MUTED, SMALL, ha='left')
    save(fig, 'assess-evidence-by-part', 'The four kinds of marked evidence against the five parts of the course',
         'A grid with the five parts of the course as columns and the marked evidence as rows. Acceptance tests, 30 percent, '
         'on one path: Path A, the ODK checkpoints ' + '; '.join(f'Part {k + 1} {v}' for k, v in enumerate(path_a))
         + '. Path B, the build stages ' + '; '.join(f'Part {k + 1} {v}' for k, v in enumerate(path_b))
         + '. Labs, 25 percent: ' + '; '.join(f'Part {k + 1} lab {" and ".join(f"{v:02d}" for v in n)}' for k, n in enumerate(labs))
         + '. Problem set, 20 percent: ' + '; '.join(f'Part {k} problems {run(problems[k])}' for k in range(1, 6))
         + '. Design dossier and defence, 25 percent: Lab 08, the capstone, in Part 5, drawing on evidence from every part.')


def assess_marks_inside():
    """How the marks divide inside each piece; every number is read from the tables on the assessments page."""
    text = page('assessments/index.md')
    odk = [(cells[0].split(' · ')[0], int(cells[2])) for cells in table_rows(text, 'Path A · ODK evidence portfolio')]
    dossier = [(cells[0], int(cells[2])) for cells in table_rows(text, 'Design dossier and defence')]
    assert sum(m for _, m in odk) == 30 and 'totals 30 marks' in text
    assert sum(m for _, m in dossier) == 25 and len(dossier) == 7
    assert 'Each selected B stage counts equally' in text and 'Each lab counts equally' in text
    assert 'marked out of four: two for the method, one for units and stated assumptions, one for the result' in text
    assert 'Twenty-four problems' in text

    fig, ax = diagram('', size=(11, 6.5), xlim=(0, 16), ylim=(0, 9.75))
    left, full, h = 0.15, 15.7, 0.98

    def bar(y, segments, color, heading, note=None, size=SMALL):
        label(ax, left, y + h + 0.3, heading, color, 12, ha='left', weight='bold')
        if note:
            label(ax, left + full, y + h + 0.3, note, MUTED, SMALL, ha='right')
        total = sum(share for _, share in segments)
        x = left
        for text, share in segments:
            w = full * share / total
            ax.add_patch(Rectangle((x + 0.04, y), w - 0.08, h, facecolor=tint(color), edgecolor=color, linewidth=1.5))
            name, _, marks = text.rpartition('\n')
            name = wrap(name, max(5, int(w * 7.2))) + '\n' if name else ''
            label(ax, x + w / 2, y + h / 2, name + marks, FG, size, linespacing=1.12)
            x += w

    bar(8.0, [(f'{name}\n{marks}', marks) for name, marks in odk], TEAL,
        'ACCEPTANCE TESTS, PATH A · 30 %', 'marks in the full O0–O7 example')
    bar(6.2, [(f'B{k}', 1) for k in range(10)], ORANGE, 'ACCEPTANCE TESTS, PATH B · 30 %', 'each selected stage counts equally')
    bar(4.4, [(f'{k:02d}', 1) for k in (1, 2, 3, 4, 5, 6, 7, 9, 10, 11)], PURPLE, 'LABS · 25 %', 'each lab counts equally')
    bar(2.6, [('method\n2', 2), ('units and stated assumptions\n1', 1), ('result\n1', 1)], BLUE,
        'PROBLEM SET · 20 %', 'twenty-four problems, each marked out of four')
    bar(0.8, [(f'{name}\n{marks}', marks) for name, marks in dossier], RED,
        'DESIGN DOSSIER AND DEFENCE · 25 %', 'marks out of 25')
    label(ax, left, 0.3, 'A correct number with no working earns one mark of the four. A failed test that is diagnosed and repeated earns full marks.',
          MUTED, SMALL, ha='left')
    assert 'A correct number with no working earns one mark' in text
    assert 'A failed test that is diagnosed and repeated earns full marks' in text
    save(fig, 'assess-marks-inside', 'How the marks divide inside each piece of assessed evidence',
         'Five bars, each divided into its shares. Acceptance tests on Path A, 30 percent, in the full O0 to O7 example: '
         + ', '.join(f'{name} {marks} marks' for name, marks in odk) + '. Acceptance tests on Path B, 30 percent: each selected '
         'stage from B0 to B9 counts equally. Labs, 25 percent: the ten labs 01 to 07 and 09 to 11 count equally. Problem '
         'set, 20 percent: twenty-four problems, each marked out of four, two for the method, one for units and stated '
         'assumptions and one for the result. Design dossier and defence, 25 percent: '
         + ', '.join(f'{name} {marks}' for name, marks in dossier) + '.')


# ---------------------------------------------------------------- assessments/problem-set.md
def clock(ax, x, y, r, color):
    ax.add_patch(Circle((x, y), r, facecolor=BG, edgecolor=color, linewidth=1.8))
    ax.plot([x, x], [y, y + 0.68 * r], color=color, lw=1.8, solid_capstyle='round')
    ax.plot([x, x + 0.5 * r], [y, y - 0.18 * r], color=color, lw=1.8, solid_capstyle='round')


def ps_two_clocks():
    text = page('assessments/problem-set.md')
    problem = re.search(r'\*\*4 · Two clocks\.\*\* (.+)', text).group(1)
    for phrase in ('2 µL film in the 37 mm² well', 'read by impedance', '5 mL dryer at 100 mL/min', '0.5 mL filter housing',
                   'On bypass'):
        assert phrase in problem, phrase
    fig, ax = diagram('', size=(11, 4.9), xlim=(0, 16), ylim=(0, 7.1))
    yc = 3.5
    label(ax, 0.1, 6.8, 'PROBLEM 4 · TWO CLOCKS BETWEEN THE VAPOUR AND THE READING', TEAL, 12, ha='left', weight='bold')
    box(ax, 0.1, yc - 0.6, 1.75, 1.2, 'Vapour\nstep', color=FG, fontsize=SMALL)
    box(ax, 2.6, yc - 0.6, 2.2, 1.2, 'Filter housing\n0.5 mL', color=BLUE, fontsize=SMALL)
    box(ax, 6.0, yc - 0.6, 1.9, 1.2, 'Dryer\n5 mL', color=BLUE, fontsize=SMALL)
    arrow(ax, (1.9, yc), (2.55, yc), color=BLUE)
    arrow(ax, (4.85, yc), (5.95, yc), color=BLUE)
    arrow(ax, (7.95, yc), (9.05, yc), color=BLUE)
    # the bypass: a parallel branch round the dryer, flowing the same way
    ax.plot([5.4, 5.4, 8.5], [yc, yc + 1.25, yc + 1.25], color=BLUE, lw=1.8, ls=DASH)
    arrow(ax, (8.5, yc + 1.25), (8.5, yc + 0.04), color=BLUE, lw=1.8)
    label(ax, 6.95, yc + 1.52, 'bypass', BLUE, SMALL)
    # the flow cell: one straight channel over a flat chip
    ax.add_patch(FancyBboxPatch((9.1, yc - 0.95), 3.7, 1.9, boxstyle='round,pad=0.02,rounding_size=0.10', facecolor=BG,
                                edgecolor=TEAL, linewidth=1.7))
    ax.add_patch(Rectangle((9.5, yc - 0.7), 2.9, 0.26, facecolor=GRID, edgecolor='none'))
    ax.add_patch(Rectangle((9.9, yc - 0.44), 2.1, 0.1, facecolor=ORANGE, edgecolor='none'))
    ax.add_patch(Rectangle((9.9, yc - 0.34), 2.1, 0.22, facecolor=TEAL, edgecolor='none', alpha=0.75))
    arrow(ax, (9.35, yc + 0.42), (12.55, yc + 0.42), color=BLUE, lw=1.5)
    label(ax, 10.95, yc + 0.7, 'gas', BLUE, SMALL)
    label(ax, 10.95, yc - 1.25, 'flow cell: a film on the chip', TEAL, SMALL)
    arrow(ax, (12.85, yc), (13.75, yc), color=BLUE)
    box(ax, 13.8, yc - 0.6, 2.05, 1.2, 'Pump\n100 mL/min', color=FG, fontsize=SMALL)
    # the two clocks
    clock(ax, 2.95, 5.75, 0.33, BLUE)
    label(ax, 3.45, 5.93, 'Clock 1 · the gas path', BLUE, 12, ha='left', weight='bold')
    label(ax, 3.45, 5.52, 'How long does each volume take to flush?', FG, SMALL, ha='left')
    clock(ax, 9.85, 1.3, 0.33, TEAL)
    label(ax, 10.35, 1.48, 'Clock 2 · the film', TEAL, 12, ha='left', weight='bold')
    label(ax, 10.35, 1.07, '2 µL in the 37 mm² well, read by impedance', FG, SMALL, ha='left')
    label(ax, 0.1, 0.3, 'Find the 90 % time of each, then say why the times of a chain do not simply add.', MUTED, SMALL, ha='left')
    save(fig, 'ps-two-clocks', 'The gas path and the film of Problem 4',
         'A block diagram read from left to right. A vapour step passes a 0.5 millilitre filter housing, then either a 5 '
         'millilitre dryer or a bypass round it, then a straight flow cell in which gas passes over a film on a flat chip, '
         'and leaves through a pump that draws 100 millilitres per minute. Two clocks are marked: the gas path, where each '
         'volume takes time to flush, and the film, 2 microlitres in a 37 square millimetre well read by impedance, which '
         'vapour takes time to cross. No answer is shown.')


def resistor(ax, x0, x1, y, color, amplitude=0.2):
    xs = np.linspace(x0, x1, 14)
    ys = np.array([0, 0] + [amplitude * (1 if k % 2 else -1) for k in range(10)] + [0, 0]) + y
    ax.plot(xs, ys, color=color, lw=2.0, solid_joinstyle='round')


def ps_film_circuit():
    text = page('assessments/problem-set.md')
    six = re.search(r'\*\*6 · Cell constant\.\*\* (.+)', text).group(1)
    eight = re.search(r'\*\*8 · Constant-phase element\.\*\* (.+)', text).group(1)
    assert 'returns $$R_s = 11.9$$ Ω, of which 2.1 Ω is contacts' in six
    assert '$$Z = R_s + 1/(Q(j\\omega)^{\\alpha})$$' in eight and 'at 1 Hz' in eight and 'at 100 kHz' in eight
    assert 'At what frequency has the element fallen to $$R_s$$' in eight
    assert 'two-terminal spectrum' in text

    fig, ax = diagram('', size=(11, 5.4), xlim=(0, 16), ylim=(0, 7.85))
    label(ax, 0.1, 7.55, 'PROBLEMS 6, 8 AND 10 · WHAT THE FITTED CIRCUIT STANDS FOR', TEAL, 12, ha='left', weight='bold')
    # left: the film on the chip, in cross-section
    label(ax, 3.45, 6.75, 'The film on the chip, seen from the side', FG, 12)
    ax.add_patch(Rectangle((0.5, 3.3), 5.9, 0.5, facecolor=GRID, edgecolor='none'))
    label(ax, 3.45, 3.55, 'chip', MUTED, SMALL)
    ax.add_patch(Rectangle((0.9, 3.8), 5.1, 1.75, facecolor=tint(TEAL, 0.2), edgecolor=TEAL, linewidth=1.5))
    for x in (1.35, 4.45):
        ax.add_patch(Rectangle((x, 3.8), 1.1, 0.26, facecolor=ORANGE, edgecolor='none'))
        ax.plot([x + 0.08, x + 1.02], [4.19, 4.19], color=PURPLE, lw=2.4, ls=(0, (1, 1.2)))
        ax.plot([x + 0.55, x + 0.55], [3.8, 2.72], color=ORANGE, lw=1.8)
        ax.add_patch(Circle((x + 0.55, 2.63), 0.09, facecolor=BG, edgecolor=ORANGE, linewidth=1.8))
    label(ax, 3.45, 4.15, 'charged layers', PURPLE, SMALL)
    ax.add_patch(FancyArrowPatch((1.95, 4.72), (4.95, 4.72), arrowstyle='<|-|>', mutation_scale=13, color=TEAL, lw=1.6))
    label(ax, 3.45, 5.0, 'ions cross the film', TEAL, SMALL)
    label(ax, 3.45, 5.85, 'ionic-liquid film', TEAL, SMALL)
    label(ax, 3.45, 2.95, 'gold electrodes', ORANGE, SMALL)
    label(ax, 3.45, 2.2, 'two terminals to the instrument', ORANGE, SMALL)
    # right: the circuit a fit returns
    label(ax, 11.55, 6.75, 'The circuit a fit returns', FG, 12)
    y = 5.2
    ax.plot([7.55, 8.15], [y, y], color=FG, lw=2.0)
    resistor(ax, 8.15, 9.75, y, ORANGE)
    ax.plot([9.75, 10.35], [y, y], color=FG, lw=2.0)
    resistor(ax, 10.35, 11.95, y, TEAL)
    ax.plot([11.95, 13.25], [y, y], color=FG, lw=2.0)
    for dx in (0.0, 0.3):                                                    # the constant-phase element, drawn as two chevrons
        ax.plot([13.25 + dx - 0.2, 13.25 + dx, 13.25 + dx - 0.2], [y + 0.42, y, y - 0.42], color=PURPLE, lw=2.2,
                solid_joinstyle='round')
    ax.plot([13.55, 15.2], [y, y], color=FG, lw=2.0)
    for x in (7.55, 15.2):
        ax.add_patch(Circle((x, y), 0.09, facecolor=BG, edgecolor=FG, linewidth=1.8))
    label(ax, 8.95, 4.42, 'contacts\nand leads', ORANGE, SMALL, linespacing=1.1)
    label(ax, 11.15, 4.42, 'the film:\nions crossing it', TEAL, SMALL, linespacing=1.1)
    label(ax, 13.6, 4.42, 'the charged layers:\n' + r'$Q$ and $\alpha$', PURPLE, SMALL, linespacing=1.1)
    ax.plot([8.15, 8.15, 11.95, 11.95], [5.72, 5.9, 5.9, 5.72], color=FG, lw=1.3)
    label(ax, 10.05, 6.2, r'$R_s$: the fit cannot tell these two apart', FG, SMALL)
    # the frequency ruler of Problem 8
    y0 = 1.25
    decades = [1, 10, 100, 1e3, 1e4, 1e5]
    x_of = lambda f: 4.3 + 1.9 * math.log10(f)                               # noqa: E731
    ax.plot([x_of(1) - 0.5, x_of(1e5) + 0.5], [y0, y0], color=MUTED, lw=1.5)
    for f, name in zip(decades, ['1 Hz', '10 Hz', '100 Hz', '1 kHz', '10 kHz', '100 kHz']):
        ax.plot([x_of(f)] * 2, [y0 - 0.12, y0 + 0.12], color=MUTED, lw=1.5)
        label(ax, x_of(f), y0 - 0.45, name, MUTED, SMALL)
    label(ax, 0.1, y0, 'Problem 8 asks about\nthree frequencies', FG, SMALL, ha='left', linespacing=1.1)
    for f, name in ((1, '(a)'), (1e5, '(c)')):
        ax.plot(x_of(f), y0, 'o', color=PURPLE, ms=9)
        label(ax, x_of(f), y0 + 0.48, name, PURPLE, 12, weight='bold')
    label(ax, x_of(10 ** 2.5), y0 + 0.48, r'(b) where has the element fallen to $R_s$?', PURPLE, SMALL)
    save(fig, 'ps-film-circuit', 'The film on its chip and the circuit that a fit returns, for Problems 6, 8 and 10',
         'Left: a side view of an ionic-liquid film on a flat chip with two gold electrodes, ions moving through the film '
         'between them, a charged layer at each gold surface and two terminals leading to the instrument. Right: the '
         'series circuit a fit returns: a resistance for contacts and leads, a resistance for the film, and a '
         'constant-phase element with parameters Q and alpha for the charged layers at the gold surfaces. A bracket marks that the series resistance of the fit is the sum of the first two. Below, a '
         'frequency ruler from 1 hertz to 100 kilohertz marks the three frequencies Problem 8 asks about. No answer is shown.')


def ps_part3_chain():
    text = page('assessments/problem-set.md')
    part3 = text.split('## Part 3', 1)[1].split('\n## ', 1)[0]
    for phrase in ('0.50 m of 1.5 mm bore PTFE, at 100 mL/min', 'Simulated breath at 33 °C and 80 % relative humidity enters tubing at 24 °C',
                   "the filter's recovery is 0.97 and the dryer's is 0.80", 'loses the vapour at 0.02 per hour',
                   'reaches 40 µA in humid air', 'output can swing 1 V', '16-bit converter spans 2.5 V',
                   '10 kΩ, 100 kΩ and 1 MΩ'):
        assert phrase in part3, phrase
    fig, ax = diagram('', size=(11.5, 4.95), xlim=(0, 17), ylim=(0, 7.3))
    label(ax, 0.1, 7.0, 'PROBLEMS 11 TO 14 · ONE SAMPLE, FOLLOWED THROUGH THE INSTRUMENT', TEAL, 12, ha='left', weight='bold')
    names = [('Sample', 'simulated\nbreath: 33 °C,\n80 % RH', TEAL), ('Inlet tube', '0.50 m long,\n1.5 mm bore,\nat 24 °C', TEAL),
             ('Filter', 'recovery\n0.97', TEAL), ('Dryer', 'recovery\n0.80', TEAL),
             ('Flow cell', 'film current\n40 µA in\nhumid air', TEAL), ('Amplifier', r'$R_f$ to choose;' + '\noutput swings\n1 V', ORANGE),
             ('Converter', '16 bits\nover 2.5 V', ORANGE)]
    width, gap, y, h = 2.08, 0.34, 2.95, 1.95
    xs = [0.12 + k * (width + gap) for k in range(7)]
    for (head, body, color), x in zip(names, xs):
        box(ax, x, y, width, h, '', color=color, lw=1.7)
        label(ax, x + width / 2, y + h - 0.33, head, color, 12, weight='bold')
        label(ax, x + width / 2, y + (h - 0.6) / 2, body, FG, SMALL, linespacing=1.12)
    for k in range(6):
        arrow(ax, (xs[k] + width + 0.03, y + h / 2), (xs[k + 1] - 0.03, y + h / 2), color=TEAL if k < 4 else ORANGE, lw=1.6)
    label(ax, (xs[0] + xs[4] + width) / 2, y - 0.3, 'gas, at 100 mL/min', TEAL, SMALL)
    label(ax, (xs[5] + xs[6] + width) / 2, y - 0.3, 'current, then codes', ORANGE, SMALL)

    def tag(first, last, y_line, y_text, text, color, va):
        a, b = xs[first] + 0.08, xs[last] + width - 0.08
        tick = 0.14 if va == 'bottom' else -0.14
        ax.plot([a, a, b, b], [y_line - tick, y_line, y_line, y_line - tick], color=color, lw=1.4)
        label(ax, (a + b) / 2, y_text, text, FG, SMALL, va=va, linespacing=1.12)

    tag(0, 1, 5.2, 5.38, 'Problem 12 · warm, wet gas meets\ncooler tubing: does water condense?', BLUE, 'bottom')
    tag(2, 3, 5.2, 5.38, 'Problem 13 · how much ethanol\ngets through both?', BLUE, 'bottom')
    tag(5, 6, 5.2, 5.38, 'Problem 14 · which resistor, and\nwhat limits the resolution?', BLUE, 'bottom')
    tag(1, 1, 2.3, 2.1, 'Problem 11 · speed,\ntransit time and\npressure drop', BLUE, 'top')
    label(ax, xs[0] + width / 2, 2.1, 'or a stored sample,\nlosing 0.02 per hour\n(Problem 13)', MUTED, SMALL, va='top', linespacing=1.12)
    label(ax, 0.1, 0.3, 'Each problem isolates one link. The numbers are those of the reference build and of stated hypothetical cases.',
          MUTED, SMALL, ha='left')
    assert 'These problems use the public reference build and stated hypothetical cases' in text
    save(fig, 'ps-part3-chain', 'Problems 11 to 14 placed along the path of one sample through the instrument',
         'Seven blocks in a row, read from left to right. Gas at 100 millilitres per minute passes from the sample, '
         'simulated breath at 33 degrees Celsius and 80 percent relative humidity, through an inlet tube 0.50 metres '
         'long with a 1.5 millimetre bore at 24 degrees, a filter with recovery 0.97 and a dryer with recovery 0.80, to '
         'the flow cell, where the film current reaches 40 microamperes in humid air. The current then passes to an '
         'amplifier whose feedback resistor is to be chosen and whose output swings 1 volt, and to a 16-bit converter '
         'spanning 2.5 volts. Brackets mark which problem covers which link: Problem 12 the sample entering cooler '
         'tubing, Problem 11 the tube, Problem 13 the filter, the dryer and a stored sample that loses 0.02 per hour, '
         'and Problem 14 the amplifier and converter. No answer is shown.')


def ps_belief_scene():
    text = page('assessments/problem-set.md')
    problem = re.search(r'\*\*22 · A belief update\.\*\* (.+)', text).group(1)
    for phrase in ('priors 0.6, 0.3 and 0.1 for A, B and C', 'The robot records a hit', 'A is 1.0 m straight upwind of it',
                   'B is 3.0 m upwind and 0.5 m to the side', 'C is downwind'):
        assert phrase in problem, phrase
    fig, ax = figure(size=(10.5, 4.4))
    ax.set(xlim=(-1.75, 3.9), ylim=(-0.95, 1.5))
    ax.set_aspect('equal')
    ax.grid(True, lw=0.6, alpha=0.6)
    ax.set_axisbelow(True)
    ax.set_xlabel('distance upwind of the robot (m)')
    ax.set_ylabel('distance to the side (m)')
    ax.set_xticks([-1, 0, 1, 2, 3])
    ax.set_yticks([-0.5, 0, 0.5, 1.0])
    for y in (1.3, 1.12):
        arrow(ax, (3.75, y), (2.55, y), color=BLUE, lw=1.8)
    label(ax, 2.42, 1.21, 'wind', BLUE, 12, ha='right')
    ax.add_patch(Circle((0, 0), 0.13, facecolor=BG, edgecolor=TEAL, linewidth=2.2))
    ax.plot(0, 0, 'o', color=TEAL, ms=5)
    label(ax, 0, 0.22, 'robot:\nrecords a hit', TEAL, SMALL, va='bottom', linespacing=1.1)
    for name, x, y, prior in (('A', 1.0, 0.0, '0.6'), ('B', 3.0, 0.5, '0.3')):
        ax.plot(x, y, 's', color=ORANGE, ms=13)
        label(ax, x, y + 0.2, f'{name} · prior {prior}', ORANGE, 12, va='bottom', weight='bold')
    ax.plot(-1.15, 0, 's', color=ORANGE, ms=13, mfc=BG, mew=2)
    label(ax, -1.15, 0.2, 'C · prior 0.1', ORANGE, 12, va='bottom', weight='bold')
    label(ax, -1.15, -0.2, 'somewhere\ndownwind', MUTED, SMALL, va='top', linespacing=1.1)
    ax.add_patch(FancyArrowPatch((0.16, 0), (0.86, 0), arrowstyle='<|-|>', mutation_scale=11, color=MUTED, lw=1.3))
    label(ax, 0.51, -0.12, '1.0 m', MUTED, SMALL, va='top')
    ax.add_patch(FancyArrowPatch((0, -0.5), (3.0, -0.5), arrowstyle='<|-|>', mutation_scale=11, color=MUTED, lw=1.3))
    ax.plot([0, 0], [-0.17, -0.58], color=MUTED, lw=1.0, ls=DASH)
    ax.plot([3.0, 3.0], [-0.58, 0.36], color=MUTED, lw=1.0, ls=DASH)
    label(ax, 1.5, -0.6, '3.0 m upwind', MUTED, SMALL, va='top')
    label(ax, 3.08, -0.05, '0.5 m\nto the side', MUTED, SMALL, ha='left', linespacing=1.1)
    save(fig, 'ps-belief-scene', 'The scene of Problem 22: a robot, the wind and three candidate sources',
         'A plan view with the wind blowing from right to left. The robot is at the origin and has recorded a hit. '
         'Candidate A, with prior 0.6 from the camera, is 1.0 metre straight upwind. Candidate B, prior 0.3, is 3.0 '
         'metres upwind and 0.5 metres to the side. Candidate C, prior 0.1, is somewhere downwind; its distance is not '
         'given. No likelihood or posterior is shown.')


def fact_stereo_smell():
    """Rajan, Clement and Bhalla 2006: rats use inter-nostril timing differences as short as 50 ms."""
    fig, ax = spot()
    t = np.linspace(0.3, 5.7, 300)
    for y0, start, color, name in ((2.75, 2.0, TEAL, 'left nostril'), (0.95, 3.3, ORANGE, 'right nostril')):
        ax.plot(t, y0 + 0.75 / (1 + np.exp(-(t - start) / 0.07)), color=color, lw=2.8)
        label(ax, 0.3, y0 + 0.38, name, color, 12.5, ha='left')
    for x in (2.0, 3.3):
        ax.plot([x, x], [0.6, 3.75], color=MUTED, lw=1.1, ls=(0, (2, 2)))
    ax.add_patch(FancyArrowPatch((2.0, 2.3), (3.3, 2.3), arrowstyle='<|-|>', mutation_scale=12, color=FG, lw=1.5))
    label(ax, 2.65, 1.97, '50 ms', FG, 13.5, weight='bold')
    label(ax, 4.5, 0.42, 'time', MUTED, 12)
    arrow(ax, (4.95, 0.42), (5.7, 0.42), color=MUTED, lw=1.3)
    save_spot(fig, 'fact-stereo-smell', 'An odour reaches one nostril 50 milliseconds before the other',
              'Two traces against time, one for each nostril. The odour arrives at the left nostril first and at the '
              'right nostril 50 milliseconds later, a difference a rat can use to tell which side the odour comes from.')


# ---------------------------------------------------------------- assessments/solutions.md
def solution(number):
    return re.search(rf'^\*\*{number} · .+', page('assessments/solutions.md'), re.M).group(0)


def phi(z):
    """The standard normal distribution function."""
    return 0.5 * (1 + math.erf(z / math.sqrt(2)))


def sol_cpe_bode():
    problem = re.search(r'\*\*8 · Constant-phase element\.\*\* (.+)', page('assessments/problem-set.md')).group(1)
    assert '$$R_s = 11.1$$ Ω, $$Q = 4.5\\times10^{-7}$$' in problem and '$$\\alpha = 0.90$$' in problem
    r_s, q, alpha = 11.1, 4.5e-7, 0.90
    z = lambda f: r_s + 1 / (q * (2j * np.pi * f) ** alpha)                  # noqa: E731
    f_equal = (1 / (r_s * q)) ** (1 / alpha) / (2 * np.pi)
    mag_1, phase_1 = abs(z(1.0)), np.degrees(np.angle(z(1.0)))
    mag_c, phase_c = abs(z(1e5)), np.degrees(np.angle(z(1e5)))
    answer = solution(8)
    assert f'= {mag_1 / 1e3:.0f}$$ kΩ at {phase_1:.1f}°'.replace('-', '−') in answer         # 425 kΩ at −81.0°
    assert f'gives {f_equal / 1e3:.0f} kHz' in answer and f'{mag_c:.1f} Ω at {phase_c:.0f}°'.replace('-', '−') in answer

    f = np.logspace(-1, 7, 500)
    fig, (a, b) = figure(1, 2, size=(11, 4.7))
    a.loglog(f, abs(z(f)), color=TEAL)
    a.axhline(r_s, color=ORANGE, lw=1.6, ls=DASH)
    a.text(0.15, r_s * 1.35, r'$R_s$ = 11.1 Ω, from the fit', color=ORANGE, fontsize=SMALL, va='bottom')
    a.plot([1, 1e5], [mag_1, mag_c], 'o', color=FG, ms=7, zorder=5)
    a.plot(f_equal, abs(z(f_equal)), 'o', color=PURPLE, ms=7, zorder=5)
    a.annotate(f'(a) 1 Hz:\n{mag_1 / 1e3:.0f} kΩ', (1, mag_1), (6, mag_1 * 4), color=FG, fontsize=SMALL, va='center',
               arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    a.annotate(f'(c) 100 kHz: {mag_c:.1f} Ω,\nstill above the plateau', (1e5, mag_c), (2.5e3, 2e5), color=FG, fontsize=SMALL,
               va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    a.annotate(f'(b) {f_equal / 1e3:.0f} kHz: the element\nhas fallen to ' + r'$R_s$', (f_equal, abs(z(f_equal))), (0.15, 250),
               color=PURPLE, fontsize=SMALL, va='center', arrowprops=dict(arrowstyle='-', color=PURPLE, lw=1))
    a.set(xlabel='frequency (Hz)', ylabel=r'$|Z|$ (Ω)', xlim=(0.1, 1e7), ylim=(5, 1e7), title='Magnitude')
    a.set_xticks([1, 1e2, 1e4, 1e6])
    a.grid(True, lw=0.6, alpha=0.6)
    b.semilogx(f, np.degrees(np.angle(z(f))), color=TEAL)
    b.axhline(-75, color=ORANGE, lw=1.6, ls=DASH)
    b.text(60, -73.5, 'stage B2 check at 1 Hz: −75°', color=ORANGE, fontsize=SMALL, va='bottom')
    b.plot([1, 1e5], [phase_1, phase_c], 'o', color=FG, ms=7, zorder=5)
    b.annotate(f'(a) {phase_1:.1f}°:\na pass'.replace('-', '−'), (1, phase_1), (0.18, -60), color=FG, fontsize=SMALL, va='center',
               arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    b.annotate(f'(c) {phase_c:.0f}°: half resistor,\nhalf element'.replace('-', '−'), (1e5, phase_c), (30, -30), color=FG,
               fontsize=SMALL, va='center', arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    b.set(xlabel='frequency (Hz)', ylabel='phase (degrees)', xlim=(0.1, 1e7), ylim=(-90, 0), title='Phase')
    b.set_xticks([1, 1e2, 1e4, 1e6])
    b.set_yticks([-90, -75, -60, -45, -30, -15, 0])
    b.grid(True, lw=0.6, alpha=0.6)
    save(fig, 'sol-cpe-bode', 'Solution 8: magnitude and phase of the series resistance and constant-phase element',
         'Two panels against frequency from 0.1 hertz to 10 megahertz, calculated from the fitted values of Problem 8. '
         f'Magnitude falls along a straight line on logarithmic axes from {mag_1 / 1e3:.0f} kilohms at 1 hertz and bends '
         f'towards the series resistance of 11.1 ohms only above about 1 megahertz; at {f_equal / 1e3:.0f} kilohertz the '
         f'element equals the series resistance, and at 100 kilohertz the magnitude is {mag_c:.1f} ohms. Phase is '
         f'{phase_1:.1f} degrees at 1 hertz, more negative than the check value of minus 75 degrees, and has risen to '
         f'{phase_c:.0f} degrees at 100 kilohertz.')


def sol_predictive_value():
    problem = re.search(r'\*\*15 · Predictive value\.\*\* (.+)', page('assessments/problem-set.md')).group(1)
    for phrase in ('sensitivity 0.95 and specificity 0.90', 'prevalence of 1 % and of 20 %', 'standard uncertainty of 5 ppb',
                   'true value is 30 ppb', 'below the 25 ppb cut point', 'under 5 %'):
        assert phrase in problem, phrase
    sens, spec = 0.95, 0.90
    ppv = lambda prev: sens * prev / (sens * prev + (1 - spec) * (1 - prev))  # noqa: E731
    answer = solution(15)
    assert f'= {100 * ppv(0.01):.1f}$$ %' in answer and f'= {100 * ppv(0.20):.0f}$$ %' in answer   # 8.8 % and 70 %
    below = phi((25 - 30) / 5)
    u_needed = 5 / 1.645
    assert f'= {100 * below:.0f}$$ %' in answer and f'= {u_needed:.1f}$$ ppb' in answer            # 16 % and 3.0 ppb

    fig, (a, b) = figure(1, 2, size=(11, 4.6))
    prev = np.logspace(np.log10(0.002), np.log10(0.6), 300)
    a.semilogx(100 * prev, 100 * ppv(prev), color=TEAL)
    for value, dx, dy in ((0.01, 2.6, 11), (0.20, 0.24, 66)):
        a.plot(100 * value, 100 * ppv(value), 'o', color=FG, ms=7, zorder=5)
        a.annotate(f'prevalence {100 * value:.0f} %:\n{100 * ppv(value):.{1 if value < 0.1 else 0}f} % of positives are true',
                   (100 * value, 100 * ppv(value)), (dx, dy), color=FG, fontsize=SMALL, va='center',
                   arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    a.set(xlabel='prevalence (%)', ylabel='positive predictive value (%)', xlim=(0.2, 60), ylim=(0, 100),
          title='(a) One test, two populations')
    a.set_xticks([0.2, 1, 5, 20, 50])
    a.set_xticklabels(['0.2', '1', '5', '20', '50'])
    a.minorticks_off()
    a.grid(True, lw=0.6, alpha=0.6)
    a.text(0.22, 92, 'sensitivity 0.95, specificity 0.90', color=MUTED, fontsize=SMALL)

    x = np.linspace(12, 48, 400)
    for u, color in ((5.0, ORANGE), (u_needed, TEAL)):
        pdf = np.exp(-0.5 * ((x - 30) / u) ** 2) / (u * np.sqrt(2 * np.pi))
        b.plot(x, pdf, color=color)
        b.fill_between(x, 0, pdf, where=x <= 25, color=color, alpha=0.45, lw=0)
    b.axvline(25, color=FG, lw=1.4, ls=DASH)
    b.text(24.6, 0.142, 'cut point\n25 ppb', color=FG, fontsize=SMALL, ha='right', va='top', linespacing=1.1)
    b.annotate(f'u = 5 ppb: {100 * below:.0f} %\nof readings fall below', (23.0, 0.02), (12.5, 0.088), color=ORANGE,
               fontsize=SMALL, va='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1))
    b.text(34.2, 0.118, f'u = {u_needed:.1f} ppb:\n5 % fall below', color=TEAL, fontsize=SMALL, va='center', linespacing=1.1)
    b.set(xlabel='reading (ppb)', ylabel='probability density (per ppb)', xlim=(12, 48), ylim=(0, 0.15),
          title='(b) A true value of 30 ppb')
    b.grid(True, lw=0.6, alpha=0.6)
    save(fig, 'sol-predictive-value', 'Solution 15: predictive value against prevalence, and readings on the wrong side of a cut point',
         'Left: positive predictive value against prevalence on a logarithmic axis for a test with sensitivity 0.95 and '
         f'specificity 0.90, calculated from the formula; it is {100 * ppv(0.01):.1f} percent at a prevalence of 1 percent '
         f'and {100 * ppv(0.20):.0f} percent at 20 percent. Right: two normal distributions of readings centred on a true '
         f'value of 30 parts per billion. With a standard uncertainty of 5, {100 * below:.0f} percent of readings fall '
         f'below the cut point of 25; with {u_needed:.1f}, 5 percent do.')


def sol_map_by_hand():
    problem = re.search(r'\*\*19 · A map by hand\.\*\* (.+)', page('assessments/problem-set.md')).group(1)
    for phrase in ('reads 120, 480 and 60 ppm at $$x = 0.0$$, 0.5 and 1.5 m', '$$\\sigma = 0.4$$ m and $$\\sigma_\\Omega = 1.0$$',
                   'at $$x = 0.6$$ m', 'at $$x = 3.0$$ m'):
        assert phrase in problem, phrase
    xi, ri = np.array([0.0, 0.5, 1.5]), np.array([120.0, 480.0, 60.0])
    sigma, sigma_omega, mean = 0.4, 1.0, ri.mean()

    def kernel(x):
        w = np.exp(-(np.atleast_1d(x)[:, None] - xi[None, :]) ** 2 / (2 * sigma ** 2))
        omega = w.sum(axis=1)
        alpha = 1 - np.exp(-omega ** 2 / sigma_omega ** 2)
        local = (w * ri).sum(axis=1) / omega
        return w, omega, alpha, local, alpha * local + (1 - alpha) * mean

    answer = solution(19)
    w, omega, alpha, local, value = kernel(0.6)
    assert 'Weights ' + ', '.join(f'{v:.3f}' for v in w[0][:2]) + f' and {w[0][2]:.3f}' in answer        # 0.325, 0.969 and 0.080
    assert f'\\Omega = {omega[0]:.2f}' in answer and f'= {alpha[0]:.2f}$$' in answer                      # 1.37 and 0.85
    assert f'kernel mean is {local[0]:.0f} ppm' in answer and f'= {value[0]:.0f}$$ ppm' in answer         # 371 and 348
    far = kernel(3.0)
    assert f'\\bar r = {mean:.0f}' in answer and f'\\hat r = {far[4][0]:.0f}$$ ppm' in answer and far[2][0] < 2e-6

    x = np.linspace(-0.7, 3.6, 500)
    _, _, alpha_x, local_x, value_x = kernel(x)
    fig, (a, b) = figure(2, 1, size=(10.5, 5.9), sharex=True, gridspec_kw={'height_ratios': [3, 1.25]})
    a.axhline(mean, color=BLUE, lw=1.6, ls=DASH)
    a.text(3.56, mean - 12, f'overall mean, {mean:.0f} ppm', color=BLUE, fontsize=SMALL, ha='right', va='top')
    a.plot(x, local_x, color=MUTED, lw=1.8, ls=(0, (2, 2)), label='kernel mean alone')
    a.plot(x, value_x, color=TEAL, label='map value')
    a.vlines(xi, 0, ri, color=ORANGE, lw=1.6)
    a.plot(xi, ri, 'o', color=ORANGE, ms=9, label='readings', zorder=5)
    for xq, v, dx, dy, ha in ((0.6, value[0], 0.95, 425, 'left'), (3.0, far[4][0], 3.0, 330, 'center')):
        a.plot(xq, v, 'D', color=FG, ms=8, zorder=6)
        a.annotate(f'x = {xq:.1f} m: {v:.0f} ppm', (xq, v), (dx, dy), color=FG, fontsize=SMALL, ha=ha, va='center',
                   arrowprops=dict(arrowstyle='-', color=MUTED, lw=1))
    a.text(2.72, 96, 'the kernel mean alone would\nrepeat the nearest reading, 60 ppm', color=MUTED, fontsize=SMALL,
           ha='center', va='center', linespacing=1.1)
    a.set(ylabel='concentration (ppm)', ylim=(0, 540), xlim=(-0.7, 3.6))
    a.legend(loc='upper right', ncols=3, frameon=False, fontsize=SMALL)
    a.grid(True, lw=0.6, alpha=0.6)
    b.plot(x, alpha_x, color=PURPLE)
    b.fill_between(x, 0, alpha_x, color=PURPLE, alpha=0.2, lw=0)
    b.plot([0.6, 3.0], [alpha[0], far[2][0]], 'D', color=FG, ms=8, zorder=6, clip_on=False)
    b.text(0.72, alpha[0] - 0.02, f'{alpha[0]:.2f}', color=FG, fontsize=SMALL, va='top')
    b.text(3.0, 0.14, 'about 0', color=FG, fontsize=SMALL, ha='center', va='bottom')
    b.set(xlabel='position x (m)', ylabel='confidence α', ylim=(0, 1.08))
    b.set_yticks([0, 0.5, 1])
    b.grid(True, lw=0.6, alpha=0.6)
    save(fig, 'sol-map-by-hand', 'Solution 19: the Kernel DM+V map along the line, with its confidence',
         'Top: three readings of 120, 480 and 60 parts per million at 0.0, 0.5 and 1.5 metres, the kernel mean, and the '
         f'map value calculated from the formulas of the solution. Near the readings the map follows them: at 0.6 metres '
         f'it is {value[0]:.0f} parts per million. Beyond about 2.5 metres it returns to the overall mean of {mean:.0f}, '
         'which is its value at 3.0 metres, whereas the kernel mean alone stays at the nearest reading, 60. Bottom: the '
         f'confidence alpha, {alpha[0]:.2f} at 0.6 metres and about zero at 3.0 metres.')


# ---------------------------------------------------------------- math-reference.md
def math_rows():
    """The 'Result' names of every equation table on the mathematics reference, by part."""
    text = page('math-reference.md')
    found = {}
    for number in range(1, 6):
        heading = re.search(rf'^## (Part {number} · .+)$', text, re.M).group(1)
        found[number] = [cells[0] for cells in table_rows(text, heading)]
    return found


def math_curve_gallery():
    text = page('math-reference.md')
    rows = math_rows()
    panels = [('Wave shape', 1), ('Cottrell', 1), ('Mixing volume', 3), ('Wrong side of a cut point', 4), ('Kernel DM+V', 5),
              ('Allan deviation', 5)]
    for name, number in panels:
        assert name in rows[number], name
    for phrase in ('e^{F(E - E_{1/2})/RT}', 'valid until $$t^{*} = L^2/\\pi D$$', 't_{90} = 2.3\\,\\tau',
                   'L_C = 1.645\\,\\sigma_0', '5 % false positives', 'e^{-\\lVert \\mathbf x_i - \\mathbf x_k\\rVert^2/2\\sigma^2}',
                   '\\sigma_s^2\\,\\dfrac{\\Delta t}{T} + \\dfrac{(rT)^2}{2}'):
        assert phrase in text, phrase
    budget = re.search(r'\*\*24 · Budgets and averaging\.\*\* (.+)', page('assessments/problem-set.md')).group(1)
    assert 'white noise of 0.10 µA per sample, one sample every 0.2 s, and drifts at 0.0006 µA/s' in budget
    sigma_s, dt, drift = 0.10, 0.2, 0.0006

    fig, axes = figure(2, 3, size=(11, 6.6))
    colors = {1: TEAL, 3: ORANGE, 4: BLUE, 5: PURPLE}

    def dress(ax, k, xlabel, ylabel):
        name, number = panels[k]
        ax.set_title(name, fontsize=12.5, color=colors[number], loc='left')
        ax.set_xlabel(xlabel, fontsize=SMALL)
        ax.set_ylabel(ylabel, fontsize=SMALL)
        ax.tick_params(labelsize=SMALL)
        ax.grid(True, lw=0.6, alpha=0.55)
        for side in ('top', 'right'):
            ax.spines[side].set_visible(False)

    ax = axes[0, 0]
    e = np.linspace(-200, 200, 300)
    ax.plot(e, 1 / (1 + np.exp(e / (1e3 * R_GAS * T25 / FARADAY))), color=TEAL)
    ax.plot(0, 0.5, 'o', color=FG, ms=7)
    ax.text(12, 0.56, 'half the plateau\n' + r'at $E_{1/2}$', color=FG, fontsize=SMALL, va='bottom', linespacing=1.1)
    ax.set(xlim=(-200, 200), ylim=(0, 1.08))
    dress(ax, 0, r'$E - E_{1/2}$ (mV)', r'$i/i_\mathrm{ss}$')

    ax = axes[0, 1]
    t = np.linspace(0.012, 0.8, 400)
    cottrell = 1 / np.sqrt(np.pi * t)
    ax.plot(t[t <= 1 / np.pi], cottrell[t <= 1 / np.pi], color=TEAL)
    ax.plot(t[t >= 1 / np.pi], cottrell[t >= 1 / np.pi], color=TEAL, ls=(0, (2, 2)), lw=1.8)
    ax.axhline(1, color=MUTED, lw=1.5, ls=DASH)
    ax.plot(1 / np.pi, 1, 'o', color=FG, ms=7)
    ax.text(0.34, 1.75, r'valid until $t^{*} = L^2/\pi D$,' + '\nwhere it meets the\nsteady current', color=FG, fontsize=SMALL,
            va='bottom', linespacing=1.1)
    ax.plot([1 / np.pi, 0.36], [1.05, 1.7], color=MUTED, lw=1)
    ax.set(xlim=(0, 0.8), ylim=(0, 5))
    dress(ax, 1, r'time, in units of $L^2/D$', r'$i/i_\mathrm{ss}$')

    ax = axes[0, 2]
    t = np.linspace(0, 5, 300)
    ax.plot(t, 1 - np.exp(-t), color=ORANGE)
    ax.plot(2.3, 0.9, 'o', color=FG, ms=7)
    ax.plot([2.3, 2.3, 0], [0, 0.9, 0.9], color=MUTED, lw=1.2, ls=DASH)
    ax.text(2.45, 0.8, r'$t_{90} = 2.3\,\tau$', color=FG, fontsize=12, va='top')
    ax.set(xlim=(0, 5), ylim=(0, 1.08))
    dress(ax, 2, r'time, in units of $\tau = V/Q$', r'$c/c_\mathrm{in}$ after a step')

    ax = axes[1, 0]
    d = np.linspace(0, 3, 300)
    ax.plot(d, [phi(-v) for v in d], color=BLUE)
    ax.plot(1.645, 0.05, 'o', color=FG, ms=7)
    ax.plot([1.645, 1.645], [0, 0.05], color=MUTED, lw=1.2, ls=DASH)
    ax.text(1.72, 0.085, '5 % at 1.645 u', color=FG, fontsize=SMALL, va='bottom')
    ax.text(0.5, 0.52, 'even odds at\nthe cut point', color=FG, fontsize=SMALL, va='top', linespacing=1.1)
    ax.set(xlim=(0, 3), ylim=(0, 0.54))
    dress(ax, 3, r'distance from the cut point, $|x - c|/u$', 'chance of the wrong side')

    ax = axes[1, 1]
    d = np.linspace(-3.6, 3.6, 300)
    ax.plot(d, np.exp(-d ** 2 / 2), color=PURPLE)
    ax.fill_between(d, 0, np.exp(-d ** 2 / 2), color=PURPLE, alpha=0.18, lw=0)
    ax.plot(1, np.exp(-0.5), 'o', color=FG, ms=7)
    ax.text(1.15, 0.64, f'{np.exp(-0.5):.2f} at one\nkernel width', color=FG, fontsize=SMALL, va='bottom', linespacing=1.1)
    ax.set(xlim=(-3.6, 3.6), ylim=(0, 1.08))
    dress(ax, 4, r'distance from a reading, in units of $\sigma$', r'weight $w$')

    ax = axes[1, 2]
    big_t = np.logspace(-0.5, 3, 300)
    white, ramp = sigma_s * np.sqrt(dt / big_t), drift * big_t / np.sqrt(2)
    ax.loglog(big_t, white, color=MUTED, lw=1.6, ls=(0, (2, 2)))
    ax.loglog(big_t, ramp, color=MUTED, lw=1.6, ls=(0, (2, 2)))
    ax.loglog(big_t, np.sqrt(white ** 2 + ramp ** 2), color=PURPLE)
    best = (sigma_s ** 2 * dt / drift ** 2) ** (1 / 3)
    assert f'T = {best:.1f}$$ s' in solution(24)                              # 17.7 s
    ax.plot(best, np.sqrt(sigma_s ** 2 * dt / best + (drift * best) ** 2 / 2), 'o', color=FG, ms=7)
    ax.text(best, 0.032, 'best averaging\ntime', color=FG, fontsize=SMALL, ha='center', va='bottom', linespacing=1.1)
    ax.text(110, 0.0072, 'white noise\nalone', color=MUTED, fontsize=SMALL, va='center', linespacing=1.1)
    ax.text(4.6, 0.0046, 'drift\nalone', color=MUTED, fontsize=SMALL, ha='right', va='center', linespacing=1.1)
    ax.set(xlim=(0.3, 1000), ylim=(0.003, 0.5))
    dress(ax, 5, r'averaging time $T$ (s)', r'$\sigma(T)$ (µA)')
    fig.legend(handles=[Rectangle((0, 0), 1, 1, facecolor=color, edgecolor='none', label=f'Part {number} table')
                        for number, color in colors.items()], loc='outside lower center', ncols=4, frameon=False, fontsize=SMALL,
               labelcolor='linecolor', handlelength=1.2)
    save(fig, 'math-curve-gallery', 'Six curves from the equation tables of the mathematics reference',
         'Six small charts, each calculated from an equation on the page. Wave shape, Part 1: current as a fraction of '
         'the plateau falls from one to zero as the potential rises through the half-wave potential, where it is one '
         'half. Cottrell, Part 1: current after a potential step falls as one over the square root of time and meets '
         'the steady current at the time L squared over pi D. Mixing volume, Part 3: concentration after a step rises '
         'as one minus a decaying exponential and reaches 90 percent at 2.3 time constants. Wrong side of a cut point, '
         'Part 4: the chance falls from one half at the cut point to 5 percent at 1.645 standard uncertainties. Kernel '
         'DM+V, Part 5: the weight of a reading falls as a Gaussian of distance, to 0.61 at one kernel width. Allan '
         'deviation, Part 5: on logarithmic axes it falls with averaging time while white noise dominates and rises '
         f'once drift does, with a minimum between; drawn with the values of Problem 24, the minimum is at {best:.1f} seconds.')


def math_chain():
    text = page('math-reference.md')
    rows = math_rows()
    links = [('Gas amounts', 1), ("Henry's law", 1), ('Steady current', 1), ('Transimpedance', 3), ('Calibration', 3)]
    limits = [(2, 3, ['Response time', "Fick's laws"], 1), (3, 4, ['Thermal and shot noise', 'Averaging window'], 3),
              (4, 5, ['Uncertainty of $$\\hat c$$', 'Detection', 'Propagation'], 3)]
    whole = ['Error budget', 'Allan deviation']
    for name, number in links + [(n, k) for _, _, names, k in limits for n in names] + [(n, 5) for n in whole]:
        assert name in rows[number], name
    assert 'Oxygen in [EMIM][NTf₂]: $$K = 0.095$$' in text and '1 µL on 37 mm² is 27 µm' in text and '27 µA for oxygen in air' in text
    fig, ax = diagram('', size=(11.5, 5.0), xlim=(0, 17), ylim=(0, 7.35))
    label(ax, 0.1, 7.05, 'FROM AN AMOUNT IN THE GAS TO A REPORTED NUMBER: WHICH ROW DOES WHICH STEP', TEAL, 12, ha='left', weight='bold')
    colors = {1: TEAL, 3: ORANGE, 5: PURPLE}
    quantities = [('Amount\nfraction', r'$x$'), ('Gas\nconcentration', r'$c_g$'), ('Concentration\nin the film', r'$Kc_g$'),
                  ('Current', r'$i$'), ('Voltage', r'$V_\mathrm{out}$'), ('Reported\nvalue', r'$\hat c \pm u$')]
    width, gap, y, h = 2.12, 0.82, 4.05, 1.5
    xs = [0.12 + k * (width + gap) for k in range(6)]
    for (name, symbol), x in zip(quantities, xs):
        box(ax, x, y, width, h, '', color=FG, lw=1.6)
        label(ax, x + width / 2, y + h - 0.47, name, FG, SMALL, linespacing=1.1)
        label(ax, x + width / 2, y + 0.36, symbol, FG, 13)
    for k, (name, number) in enumerate(links):
        xm = xs[k] + width + gap / 2
        arrow(ax, (xs[k] + width + 0.04, y + h / 2), (xs[k + 1] - 0.04, y + h / 2), color=colors[number], lw=2.0)
        label(ax, xm, y + h + 0.62, name, colors[number], SMALL, weight='bold')
        ax.plot([xm, xm], [y + h / 2 + 0.2, y + h + 0.38], color=colors[number], lw=1.1, ls=(0, (2, 2)))
    label(ax, 0.12, 2.95, 'What limits\nthe step', MUTED, SMALL, ha='left', linespacing=1.1)
    for first, last, names, number in limits:
        a, b = xs[first] + width / 2 + 0.14, xs[last] + width / 2 - 0.14
        ax.plot([a, a, b, b], [3.75, 3.55, 3.55, 3.75], color=colors[number], lw=1.4)
        shown = [n.replace('$$\\hat c$$', 'ĉ') for n in names]
        label(ax, (a + b) / 2, 3.35, '\n'.join(shown), colors[number], SMALL, va='top', linespacing=1.2)
    a, b = xs[0], xs[5] + width
    ax.plot([a, a, b, b], [1.72, 1.52, 1.52, 1.72], color=PURPLE, lw=1.4)
    label(ax, (a + b) / 2, 1.2, 'The whole chain:  ' + '  ·  '.join(whole), PURPLE, SMALL)
    x = 0.12
    for number, name in ((1, 'Part 1 table'), (3, 'Part 3 table'), (5, 'Part 5 table')):
        ax.add_patch(Rectangle((x, 0.28), 0.34, 0.26, facecolor=colors[number], edgecolor='none'))
        label(ax, x + 0.48, 0.41, name, colors[number], SMALL, ha='left')
        x += 2.35
    label(ax, 16.9, 0.41, 'Oxygen in air on the reference build: K = 0.095, a 27 µm film, 27 µA.', MUTED, SMALL, ha='right')
    save(fig, 'math-chain', 'The chain from an amount in the gas to a reported number, with the equation that makes each step',
         'Six quantities in a row joined by arrows: amount fraction, gas concentration, concentration in the film, '
         'current, voltage and the reported value with its uncertainty. Each arrow carries the name of the row that '
         'makes the step: ' + ', '.join(f'{name} (Part {number})' for name, number in links) + '. Brackets below name '
         'the rows that limit a step: response time and Fick\'s laws for the film, thermal and shot noise and the '
         'averaging window for the readout, and uncertainty of the estimate, detection and propagation for the '
         'calibration. The error budget and the Allan deviation, from the Part 5 table, apply to the whole chain. For '
         'oxygen in air on the reference build the page gives a partition coefficient of 0.095, a 27 micrometre film '
         'and a steady current of 27 microamperes.')


def fact_olfactory_white():
    """Weiss et al. 2012: mixtures of about 30 equal-intensity odorants spanning odour space smell alike."""
    fig, ax = spot()
    rng = np.random.default_rng(30)
    palettes = ((TEAL, BLUE, GREEN, '#7fe3ff'), (ORANGE, PINK, PURPLE, RED))
    for cx, palette in zip((1.45, 4.55), palettes):
        ax.add_patch(Circle((cx, 2.35), 1.22, facecolor=BG, edgecolor=MUTED, linewidth=1.6))
        placed = []
        while len(placed) < 30:
            r, a = 1.05 * np.sqrt(rng.random()), 2 * np.pi * rng.random()
            px, py = cx + r * np.cos(a), 2.35 + r * np.sin(a)
            if all((px - qx) ** 2 + (py - qy) ** 2 > 0.3 ** 2 for qx, qy in placed):
                placed.append((px, py))
        for k, (px, py) in enumerate(placed):
            ax.add_patch(Circle((px, py), 0.105, facecolor=palette[k % 4], edgecolor='none'))
        label(ax, cx, 0.72, '30 odorants', FG, 12.5)
    label(ax, 3.0, 2.35, '≈', FG, 26, weight='bold')
    label(ax, 3.0, 0.2, 'nothing shared, same smell', MUTED, 12.5)
    save_spot(fig, 'fact-olfactory-white', 'Two mixtures of 30 odorants with no shared component smell alike',
              'Two circles, each holding thirty dots. The dots on the left are drawn in one set of colours and those on '
              'the right in another, to show that the two mixtures share no component. An approximately-equals sign '
              'between them marks that the two mixtures smell alike.')


# ---------------------------------------------------------------- navigation.md
def site_sections():
    """Each '## section' of the site map with the link texts it lists, in page order."""
    text = page('navigation.md')
    found = {}
    for chunk in text.split('\n## ')[1:]:
        heading, body = chunk.split('\n', 1)
        found[heading.strip()] = body
    assert list(found) == ['Start', 'Practical paths', 'Modules', 'Labs', 'Projects', 'Assessments', 'Library']
    return found


def site_map():
    sections = site_sections()
    links = lambda body: re.findall(r'\[([^\]]+)\]\([^)]+\)', body)           # noqa: E731
    start = links(sections['Start'])
    assert len(start) == 10 and start[0] == 'Course home' and start[-1] == 'Mathematics reference'
    paths = sections['Practical paths']
    assert '**Path A · Scentience ODK (recommended):**' in paths and '**Path B · Independent reference build:**' in paths
    assert 'O0–O7' in paths and [f'B{k}' for k in range(10)] == re.findall(r'\[(B\d) · ', paths)
    path_a = [name for name in links(paths.split('**Path B', 1)[0])]
    assert path_a == ['start with the kit', 'ODK experiment track', 'Your first ODK dataset']
    assert 'each with an acceptance test and a synthetic dataset' in paths
    modules = re.findall(r'^- \[(\d\d) · ', sections['Modules'], re.M)
    assert modules == [f'{k:02d}' for k in range(1, 21)] and 'Module index' in sections['Modules']
    part_names = re.findall(r'^\*\*Part (\d) · (.+)\*\*$', sections['Modules'], re.M)
    assert [(int(n), name) for n, name in part_names] == [(n, name) for n, name, _, _ in parts()]
    labs = re.findall(r'^- \[Lab (\d\d) · ', sections['Labs'], re.M)
    assert labs == [f'{k:02d}' for k in range(1, 12)] and 'Lab index' in sections['Labs']
    projects, assessments, library = links(sections['Projects']), links(sections['Assessments']), links(sections['Library'])
    assert projects[0] == 'Project hub' and len(projects) == 6 and len(assessments) == 3 and len(library) == 6

    fig, ax = diagram('', size=(11.5, 7.4), xlim=(0, 17), ylim=(0, 10.95))

    def panel(x, y, w, h, color, heading, note=None):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.12', facecolor=tint(color, 0.07),
                                    edgecolor=color, linewidth=1.6))
        label(ax, x + 0.25, y + h - 0.36, heading, color, 12, ha='left', weight='bold')
        if note:
            label(ax, x + w - 0.25, y + h - 0.36, note, MUTED, SMALL, ha='right')

    def chips(x, y, names, color, cell=0.6, h=0.5):
        for k, name in enumerate(names):
            ax.add_patch(Rectangle((x + k * cell + 0.04, y), cell - 0.08, h, facecolor=BG, edgecolor=color, linewidth=1.3))
            label(ax, x + (k + 0.5) * cell, y + h / 2, name, FG, SMALL)

    # Start
    panel(0.15, 9.2, 16.7, 1.6, FG, 'START', 'search finds any page by keyword')
    label(ax, 0.4, 9.88, '  ·  '.join(start[:6]), FG, SMALL, ha='left')
    label(ax, 0.4, 9.48, '  ·  '.join(start[6:]), FG, SMALL, ha='left')
    assert 'To search every page by keyword, use [search]' in page('navigation.md')
    # the two practical paths
    panel(0.15, 6.55, 8.2, 2.2, TEAL, 'PATH A · Scentience ODK (recommended)')
    label(ax, 0.4, 7.83, 'Start with the kit  ·  ' + '  ·  '.join(path_a[1:]), FG, SMALL, ha='left')
    chips(0.4, 6.8, [f'O{k}' for k in range(8)], TEAL)
    label(ax, 5.35, 7.05, 'experiment track', TEAL, SMALL, ha='left')
    panel(8.65, 6.55, 8.2, 2.2, ORANGE, 'PATH B · Independent reference build')
    label(ax, 8.9, 7.83, 'Ten stages, each with an acceptance test and a dataset', FG, SMALL, ha='left')
    chips(8.9, 6.8, [f'B{k}' for k in range(10)], ORANGE)
    for x in (4.25, 12.75):
        arrow(ax, (x, 9.16), (x, 8.8), color=MUTED, lw=1.5)
        arrow(ax, (x, 6.5), (x, 6.14), color=MUTED, lw=1.5)
    # modules and labs: the same on both paths
    panel(0.15, 3.3, 16.7, 2.8, BLUE, 'MODULES')
    label(ax, 8.5, 6.33, 'both paths use the same twenty modules and eleven labs', MUTED, SMALL)
    assert 'same twenty modules and eleven labs' in page('curriculum.md')
    cell, x0 = 0.47, 0.4
    x = x0
    for number, name, first, last in parts():
        count = last - first + 1
        chips(x, 4.6, [f'{m:02d}' for m in range(first, last + 1)], BLUE, cell=cell)
        ax.plot([x + 0.06, x + count * cell - 0.06], [4.47, 4.47], color=BLUE, lw=1.3)
        label(ax, x + count * cell / 2, 4.32, f'Part {number}', BLUE, SMALL, va='top', weight='bold')
        label(ax, x + count * cell / 2, 3.98, wrap(name, 13 if count < 5 else 15), MUTED, SMALL, va='top', linespacing=1.05)
        x += count * cell + 0.16
    x_labs = x + 0.3
    label(ax, x_labs, 5.74, 'LABS', PURPLE, 12, ha='left', weight='bold')
    ax.plot([x_labs - 0.22, x_labs - 0.22], [3.5, 5.55], color=GRID, lw=1.2)
    chips(x_labs, 4.6, labs, PURPLE, cell=cell)
    label(ax, x_labs + 5.5 * cell, 4.25, 'Lab 08 is the capstone studio', MUTED, SMALL, va='top')
    assert 'Lab 08 · Capstone studio' in sections['Labs']
    for x in (4.25, 12.75):
        arrow(ax, (x, 3.26), (x, 2.9), color=MUTED, lw=1.5)
    # projects, assessments, library
    panel(0.15, 0.1, 4.6, 2.75, FG, 'PROJECTS')
    label(ax, 0.4, 2.12, '\n'.join(projects[1:]), FG, SMALL, ha='left', va='top', linespacing=1.3)
    panel(5.0, 0.1, 3.5, 2.75, RED, 'ASSESSMENTS')
    label(ax, 5.25, 2.12, '\n'.join(assessments), FG, SMALL, ha='left', va='top', linespacing=1.3)
    panel(8.75, 0.1, 8.1, 2.75, GREEN, 'LIBRARY')
    label(ax, 9.0, 2.12, '\n'.join(['Reading routes by part and theme'] + library[1:]), FG, SMALL, ha='left', va='top',
          linespacing=1.3)
    assert library[0] == 'Library' and 'reading routes by part and theme' in sections['Library']
    save(fig, 'site-map', 'Site map: start pages, two practical paths, shared modules and labs, then projects, assessments and library',
         'A diagram of the site in four tiers. Start: ' + ', '.join(start) + '. Two practical paths: Path A, the '
         'Scentience ODK, recommended, with a page to start with the kit, the experiment track of checkpoints O0 to O7 '
         'and a first dataset; Path B, the independent reference build, with ten stages B0 to B9, each with an '
         'acceptance test and a dataset. Both paths lead to the same twenty modules, grouped as '
         + '; '.join(f'Part {n}, {name}, modules {a:02d} to {b:02d}' for n, name, a, b in parts())
         + ', and the same eleven labs, of which Lab 08 is the capstone studio. Below: projects (' + ', '.join(projects[1:])
         + '), assessments (' + ', '.join(assessments) + ') and the library (reading routes, ' + ', '.join(library[1:]) + ').')


def fact_mole_nostrils():
    """Catania 2013: a mole compares its two nostrils; with one blocked it errs toward the open side."""
    fig, ax = spot()
    ax.plot(2.6, 3.3, 'o', color=GREEN, ms=15)
    label(ax, 2.6, 3.75, 'odour source', GREEN, 12.5)
    t = np.linspace(0, 1, 80)
    sway = 0.2 * np.sin(4 * np.pi * t) * (1 - t)
    ax.plot(2.6 + sway, 0.45 + 2.68 * t, color=TEAL, lw=2.8)
    ax.plot(2.6 + 2.1 * t ** 1.6 + sway, 0.45 + 2.45 * t, color=ORANGE, lw=2.8)
    ax.add_patch(FancyArrowPatch((4.6, 2.78), (4.82, 3.08), arrowstyle='-|>', mutation_scale=16, color=ORANGE, lw=2.4))
    ax.plot(2.6, 0.45, 'o', color=FG, ms=8)
    label(ax, 2.2, 1.75, 'both\nnostrils', TEAL, 12.5, ha='right', linespacing=1.1)
    label(ax, 3.75, 1.0, 'left one\nblocked', ORANGE, 12.5, ha='left', linespacing=1.1)
    save_spot(fig, 'fact-mole-nostrils', 'With one nostril blocked a mole veers toward the open side',
              'Two paths from one starting point toward an odour source at the top. With both nostrils open the path '
              'sways a little and reaches the source. With the left nostril blocked the path veers to the right, the '
              'open side, and misses.')


# ---------------------------------------------------------------- curriculum.md
def curriculum_bench_load():
    text = page('curriculum.md')
    rows = table_rows(text, 'Fourteen weeks at the bench')
    bench = {int(cells[0]): cells[2] for cells in rows}
    assert sorted(bench) == list(range(1, 15))
    expected = {1: 'None', 2: 'B0 at a desk; B1', 3: 'B2, with an overnight check', 4: 'B3', 5: 'B4', 6: 'B5, first session',
                7: 'B5, second session', 8: 'B6: two sessions, then the eight-hour run', 9: 'B7: two sessions on different days',
                10: 'B8, days 1 to 3', 11: 'B8, days 4 to 6', 12: 'B9: lag match and parked tests',
                13: 'B9: search and control trials', 14: 'Dossier defence'}
    assert bench == expected, bench
    # One session a week unless the table says otherwise; week 13 takes the second of B9's "2 or 3" so the total is nineteen.
    sessions = {1: 0, 2: 1, 3: 1, 4: 1, 5: 1, 6: 1, 7: 1, 8: 2, 9: 2, 10: 3, 11: 3, 12: 1, 13: 2, 14: 0}
    assert sum(sessions.values()) == 19 and 'Up to nineteen bench sessions in fourteen weeks' in text
    assert [w for w, n in sessions.items() if n > 1] == [8, 9, 10, 11, 13] and 'Weeks 8 to 11 and 13 need more than one' in text
    assert 'One three-hour bench session a week' in text and 'A B8 day is a run of two and a half hours' in text
    hours = re.search(r'modules total about (\d+) hours of reading, the labs about (\d+) before the capstone, the bench about (\d+)', text)
    reading, labs, bench_hours = (int(v) for v in hours.groups())
    assert 'Plan on 12 hours a week, more in weeks 10 and 11' in text

    fig, (a, b) = figure(1, 2, size=(11, 4.9), gridspec_kw={'width_ratios': [3.1, 1]})
    weeks = list(range(1, 15))
    for w in weeks:
        for k in range(sessions[w]):
            a.add_patch(Rectangle((w - 0.36, k + 0.06), 0.72, 0.88, facecolor=tint(ORANGE, 0.3), edgecolor=ORANGE, linewidth=1.5))
        stage = ' '.join(re.findall(r'B\d', bench[w])[-1:])
        if stage:
            a.text(w, sessions[w] + 0.12, stage, color=ORANGE, fontsize=12, ha='center', va='bottom', fontweight='bold')
    a.text(1, 0.12, 'no\nbench', color=MUTED, fontsize=SMALL, ha='center', va='bottom', linespacing=1.1)
    a.text(14, 0.12, 'dossier\ndefence', color=MUTED, fontsize=SMALL, ha='center', va='bottom', linespacing=1.1)
    a.text(2, 1.5, 'B0 at\na desk', color=MUTED, fontsize=SMALL, ha='center', va='bottom', linespacing=1.1)
    a.text(3.15, 2.2, '+ overnight\ncheck', color=MUTED, fontsize=SMALL, ha='center', va='bottom', linespacing=1.1)
    a.plot([3, 3], [1.42, 2.14], color=MUTED, lw=1)
    a.text(8, 2.55, '+ eight-hour\nrun', color=MUTED, fontsize=SMALL, ha='center', va='bottom', linespacing=1.1)
    a.text(10.5, 3.62, 'six days of 2½-hour runs,\nshared by rota', color=MUTED, fontsize=SMALL, ha='center', va='bottom', linespacing=1.1)
    a.axvspan(9.5, 11.5, color=GRID, alpha=0.3, lw=0)
    a.set(xlim=(0.4, 14.6), ylim=(0, 4.6), xlabel='week', ylabel='bench sessions in the week',
          title='Path B: up to nineteen bench sessions')
    a.set_xticks(weeks)
    a.set_yticks([0, 1, 2, 3])
    a.grid(True, axis='y', lw=0.6, alpha=0.6)
    a.set_axisbelow(True)
    for side in ('top', 'right'):
        a.spines[side].set_visible(False)
    names, values, colors = ['reading', 'labs', 'bench'], [reading, labs, bench_hours], [BLUE, PURPLE, ORANGE]
    for k, (value, color) in enumerate(zip(values, colors)):
        b.add_patch(Rectangle((k - 0.34, 0), 0.68, value, facecolor=tint(color, 0.3), edgecolor=color, linewidth=1.5))
        b.text(k, value + 2, f'{value} h', color=color, fontsize=12, ha='center', va='bottom', fontweight='bold')
    b.set(xlim=(-0.6, 2.6), ylim=(0, 100), ylabel='hours over the course', title='Where the hours go')
    b.set_xticks([0, 1, 2])
    b.set_xticklabels(names, fontsize=12)
    b.grid(True, axis='y', lw=0.6, alpha=0.6)
    b.set_axisbelow(True)
    for side in ('top', 'right'):
        b.spines[side].set_visible(False)
    save(fig, 'curriculum-bench-load', 'Bench sessions in each week of the fourteen-week plan, and the hours of the course',
         'Left: bench sessions per week on Path B. ' + ' '.join(f'Week {w}: {sessions[w]} ({bench[w]}).' for w in weeks)
         + ' The total is nineteen; weeks 8 to 11 and 13 need more than one, and the six B8 days in weeks 10 and 11 are '
         f'runs of two and a half hours that a group can share by rota. Right: about {reading} hours of reading, {labs} '
         f'hours of labs before the capstone and {bench_hours} hours at the bench.')


def curriculum_ten_weeks():
    text = page('curriculum.md')
    rows = table_rows(text, 'Ten weeks on data')
    plan = {int(c[0]): dict(read=[int(v) for v in re.findall(r'\d+', c[1])], data=c[2], labs=c[3]) for c in rows}
    assert sorted(plan) == list(range(1, 11))
    part_of = {m: number for number, _, first, last in parts() for m in range(first, last + 1)}
    week_part = {w: part_of[min(info['read'])] if info['read'] else 5 for w, info in plan.items()}
    assert [w for w, n in week_part.items() if n == 5] == [7, 8, 9, 10] and 'Part 5 takes four of the ten weeks' in text
    assert 'Plan on 13 hours a week; weeks 2 and 3 are the heaviest' in text
    assert plan[8]['labs'] == '10; 08 begins' and plan[10]['labs'] == '08 ends' and plan[10]['data'] == 'Dossier defence'
    assert plan[5]['data'] == 'B8: response matrix and rank' and plan[6]['data'] == 'B8: the unseen day'

    fig, ax = diagram('', size=(11.5, 5.4), xlim=(0, 17), ylim=(0, 7.95))
    x0, cell = 2.85, 1.405
    label(ax, 0.1, 7.65, 'TEN WEEKS ON DATA: THE SAME FIVE PARTS, WITH STAGE DATASETS IN PLACE OF THE BENCH', TEAL, 12, ha='left',
          weight='bold')
    ax.add_patch(Rectangle((x0 + 1 * cell, 1.0), 2 * cell, 5.55, facecolor=GRID, edgecolor='none', alpha=0.3))
    label(ax, x0 + 2 * cell, 1.25, 'the heaviest weeks', MUTED, SMALL)
    for number, name, _, _ in parts():
        mine = [w for w, n in week_part.items() if n == number]
        box(ax, x0 + (min(mine) - 1) * cell + 0.05, 6.6, (max(mine) - min(mine) + 1) * cell - 0.1, 0.62, f'Part {number}',
            color=FG, fontsize=SMALL, lw=1.5)
        ax.texts[-1].set_fontweight('bold')
    for y, name, color in ((6.91, 'part', FG), (6.05, 'week', MUTED), (5.2, 'read modules', BLUE), (4.23, 'stage datasets', ORANGE),
                           (2.55, 'labs', PURPLE)):
        label(ax, 0.1, y, name, color, SMALL, ha='left')
    for w, info in plan.items():
        xc = x0 + (w - 0.5) * cell
        label(ax, xc, 6.05, str(w), MUTED, 12)
        label(ax, xc, 5.2, ', '.join(f'{m:02d}' for m in info['read']), BLUE, SMALL)
        stages = re.findall(r'B\d', info['data'])
        if stages:
            box(ax, xc - cell / 2 + 0.06, 3.95, cell - 0.12, 0.56, ', '.join(stages), color=ORANGE, fontsize=SMALL, lw=1.5)
            note = info['data'].split(': ', 1)[1] if ': ' in info['data'] else ''
            if note:
                label(ax, xc, 3.82, wrap(note, 12), MUTED, SMALL, va='top', linespacing=1.05)
        short = [v for v in re.findall(r'\d+', info['labs']) if v != '08']
        if short:
            label(ax, xc, 2.55, ', '.join(short), PURPLE, 12, weight='bold')
    box(ax, x0 + 9 * cell + 0.06, 3.95, cell - 0.12, 0.56, 'defence', color=ORANGE, fontsize=SMALL, lw=1.5)
    box(ax, x0 + 7 * cell + 0.05, 1.72, 3 * cell - 0.1, 0.5, 'Lab 08 · capstone', color=PURPLE, fontsize=SMALL, lw=1.5)
    label(ax, 0.1, 0.4, 'Part 5 takes four of the ten weeks: search, alignment and fusion need no bench.  Plan on 13 hours a week.',
          MUTED, SMALL, ha='left')
    assert 'search, alignment and fusion are where a reader with no bench can do original work' in text
    save(fig, 'curriculum-ten-weeks', 'The ten-week plan on data: parts, reading, stage datasets and labs by week',
         'A ten-week timeline for the data-only access mode. Part 1 fills week 1, Part 2 week 2, Part 3 weeks 3 and 4, '
         'Part 4 weeks 5 and 6 and Part 5 weeks 7 to 10. '
         + ' '.join(f'Week {w}: read {", ".join(f"{m:02d}" for m in info["read"]) or "nothing new"}; '
                    f'{info["data"] or "no stage dataset"}; lab {info["labs"] or "none"}.' for w, info in plan.items())
         + ' Weeks 2 and 3 are the heaviest. Lab 08, the capstone, runs from week 8 to week 10 and ends with the dossier defence.')


# ---------------------------------------------------------------- teaching-guide.md
def teaching_build_lab():
    text = page('teaching-guide.md')
    for phrase in ('**Groups of three.** One potentiostat serves one group. One student handles the cell, one keeps the build log, '
                   'one runs the analysis. Rotate at every stage.',
                   'four interdigitated chips for the B2 thickness series, one three-electrode chip for B3, four films for the '
                   'B8 array, two units for B9. Add spares.',
                   'A film takes 1 µL, which is 1.5 mg. A one-gram bottle of each liquid serves a whole class.',
                   'nitrogen and dry air, a balance reading 0.01 mg, humidity jars, and for B9 a clear lane of about 5 m by 3 m '
                   'with a fan', 'Allow three hours a session', 'Order chips and liquids first'):
        assert phrase in text, phrase
    rows = [(plain(cells[0]), cells[1]) for cells in table_rows(text, 'The build in a teaching lab')]
    assert [stage for stage, _ in rows] == [f'B{k}' for k in range(10)]
    counts = {'B0': (0, 'an afternoon at a desk'), 'B1': (1, ''), 'B2': (1, '+ an overnight check'), 'B3': (1, ''), 'B4': (1, ''),
              'B5': (2, ''), 'B6': (2, '+ an eight-hour run'), 'B7': (2, 'on different days'), 'B8': (6, 'on six days'),
              'B9': (2, 'or 3')}
    for stage, cell in rows:                                               # the drawn counts are the table's
        n, note = counts[stage]
        assert cell.startswith(str(n)) or (n == 0 and cell == 'One afternoon at a desk'), (stage, cell)
        assert not note or note.lstrip('+ ').replace('an afternoon', 'afternoon') in cell.replace('plus ', '').replace('One ', ''), (stage, cell)

    fig, (a, b) = figure(1, 2, size=(11.5, 5.7), gridspec_kw={'width_ratios': [1.55, 1]})
    a.set(xlim=(0, 10), ylim=(0, 8.1))
    a.axis('off')
    label(a, 0.05, 7.8, 'ONE GROUP OF THREE, ONE POTENTIOSTAT', BLUE, 12, ha='left', weight='bold')
    roles = ['handles\nthe cell', 'keeps the\nbuild log', 'runs the\nanalysis']
    xs = [0.1, 3.55, 7.0]
    for x, role in zip(xs, roles):
        box(a, x, 6.25, 2.85, 1.05, role, color=BLUE, fontsize=SMALL)
        a.texts[-1].set_linespacing(1.1)
    for x in xs[:2]:
        arrow(a, (x + 2.9, 6.78), (x + 3.4, 6.78), color=BLUE, lw=1.5)
    a.add_patch(FancyArrowPatch((8.4, 6.2), (1.5, 6.2), connectionstyle='arc3,rad=-0.16', arrowstyle='-|>', mutation_scale=14,
                                color=BLUE, lw=1.5, linestyle=DASH))
    label(a, 4.95, 5.32, 'rotate at every stage', BLUE, SMALL)

    def stock(y, heading, color, items):
        label(a, 0.05, y + 1.38, heading, color, 12, ha='left', weight='bold')
        for k, item in enumerate(items):
            box(a, 0.1 + k * 2.47, y, 2.37, 1.0, item, color=color, fontsize=SMALL)
            a.texts[-1].set_linespacing(1.1)

    stock(3.25, 'ORDER FIRST, COUNTED FROM THE STAGE PAGES', ORANGE,
          ['4 interdigitated\nchips · B2', '1 three-electrode\nchip · B3', '4 films\nB8 array', '2 units\nB9'])
    label(a, 0.05, 2.82, 'Add spares. A film takes 1 µL, 1.5 mg: a one-gram bottle of each liquid serves a class.', MUTED, SMALL,
          ha='left')
    stock(0.75, 'SHARED BY THE CLASS', PURPLE,
          ['nitrogen\nand dry air', 'a balance\nreading 0.01 mg', 'humidity\njars', 'a lane 5 m by 3 m\nwith a fan · B9'])
    label(a, 0.05, 0.3, 'A group starts a stage only when the one before it has passed.', MUTED, SMALL, ha='left')
    assert 'Do not let a group start a stage until the one before it passes' in text

    for k, (stage, _) in enumerate(rows):
        n, note = counts[stage]
        for j in range(n):
            b.add_patch(Rectangle((j + 0.07, k - 0.3), 0.86, 0.6, facecolor=tint(ORANGE, 0.3), edgecolor=ORANGE, linewidth=1.5))
        if stage == 'B9':
            b.add_patch(Rectangle((2.07, k - 0.3), 0.86, 0.6, facecolor=BG, edgecolor=ORANGE, linewidth=1.5, linestyle=DASH))
        if note:
            b.text(n + (1.2 if stage == 'B9' else 0.2), k, note, color=MUTED, fontsize=SMALL, va='center')
    b.set(xlim=(0, 7.4), ylim=(9.6, -0.6), xlabel='sessions of three hours', title='What each stage costs')
    b.set_yticks(range(10))
    b.set_yticklabels([stage for stage, _ in rows], fontsize=12, color=ORANGE, fontweight='bold')
    b.set_xticks(range(0, 7))
    b.grid(True, axis='x', lw=0.6, alpha=0.6)
    b.set_axisbelow(True)
    b.tick_params(axis='y', length=0)
    for side in ('top', 'right', 'left'):
        b.spines[side].set_visible(False)
    save(fig, 'teaching-build-lab', 'Staffing, stock and session count for the reference build in a teaching lab',
         'Left: a group of three shares one potentiostat; one student handles the cell, one keeps the build log and one '
         'runs the analysis, and the roles rotate at every stage. To order first, counted from the stage pages: four '
         'interdigitated chips for stage B2, one three-electrode chip for B3, four films for the B8 array and two units '
         'for B9, plus spares; a film takes 1 microlitre, 1.5 milligrams. Shared by the class: nitrogen and dry air, a '
         'balance reading 0.01 milligrams, humidity jars and, for B9, a clear lane of about 5 metres by 3 metres with a '
         'fan. Right: sessions of three hours for each stage: '
         + '; '.join(f'{stage} {cell[0].lower() + cell[1:]}' for stage, cell in rows) + '.')


def teaching_odk_session():
    text = page('teaching-guide.md')
    section = text.split('## The ODK in a teaching lab', 1)[1].split('\n## ', 1)[0]
    for phrase in ('**Groups of two or three.** One student records, one maintains the session notes and one reviews the analysis. '
                   'Rotate roles.', 'a cloud API key is not a prerequisite for local recording or the app\'s edge model',
                   'check that each group can power its ODK, install the app, connect and export a short recording',
                   'Confirm the fields and units on the installed version',
                   "Prepare a local folder for each group's unmodified exports and a shared metadata template",
                   'Select the relevant activities for each group; do not require all ODK activities in addition to the '
                   'complete bench route'):
        assert phrase in section, phrase
    stages = [(re.search(r'\[(O\d)\]', cells[0]).group(1), cells[1]) for cells in table_rows(text, 'The ODK in a teaching lab')]
    assert [stage for stage, _ in stages] == [f'O{k}' for k in range(8)]

    fig, ax = diagram('', size=(11.5, 6.0), xlim=(0, 17), ylim=(0, 8.9))

    def band(y, heading, color, items, note, w=2.75):
        label(ax, 0.1, y + 1.42, heading, color, 12, ha='left', weight='bold')
        for k, item in enumerate(items):
            x = 0.12 + k * (w + 0.45)
            box(ax, x, y, w, 1.0, item, color=color, fontsize=SMALL)
            ax.texts[-1].set_linespacing(1.1)
            if k < len(items) - 1:
                arrow(ax, (x + w + 0.04, y + 0.5), (x + w + 0.41, y + 0.5), color=color, lw=1.5)
        label(ax, 16.88, y + 0.5, note, MUTED, SMALL, ha='right', linespacing=1.15)

    band(7.1, 'BEFORE THE FIRST SESSION, CHECK THAT EACH GROUP CAN', TEAL,
         ['power its ODK', 'install the app', 'connect', 'export a short\nrecording'],
         'No cloud API key is\nneeded for local\nrecording.')
    band(4.95, 'IN A SESSION: GROUPS OF TWO OR THREE, ROLES ROTATE', BLUE,
         ['one records', 'one maintains the\nsession notes', 'one reviews\nthe analysis'],
         "Unmodified exports go to the group's local folder,\nwith the shared metadata template. Confirm fields\nand units on the installed version.",
         w=2.95)
    label(ax, 0.1, 4.25, 'EVIDENCE, CHECKPOINT BY CHECKPOINT', ORANGE, 12, ha='left', weight='bold')
    width, gap = 1.8, 0.31
    for k, (stage, activity) in enumerate(stages):
        x = 0.12 + k * (width + gap)
        box(ax, x, 1.15, width, 2.7, '', color=ORANGE, lw=1.6)
        label(ax, x + width / 2, 3.47, stage, ORANGE, 12.5, weight='bold')
        label(ax, x + width / 2, 2.15, wrap(activity, 12), FG, SMALL, linespacing=1.12)
        if k < 7:
            arrow(ax, (x + width + 0.02, 2.5), (x + width + gap - 0.02, 2.5), color=ORANGE, lw=1.3)
    label(ax, 0.1, 0.5, 'Select the activities that serve each group; do not require them all on top of the complete bench route.',
          MUTED, SMALL, ha='left')
    save(fig, 'teaching-odk-session', 'Running Path A in a teaching lab: checks before the first session, roles, and the checkpoints',
         'Three bands. Before the first session, check that each group can power its ODK, install the app, connect and '
         'export a short recording; no cloud API key is needed for local recording. In a session, groups of two or three '
         'rotate three roles: one records, one maintains the session notes and one reviews the analysis; unmodified '
         'exports go to the group\'s local folder with the shared metadata template, and fields and units are confirmed '
         'on the installed version. Evidence is collected checkpoint by checkpoint: '
         + '; '.join(f'{stage}, {activity[0].lower() + activity[1:]}' for stage, activity in stages) + '.')


# ---------------------------------------------------------------- benchmark-card.md
def benchmark_card_layout():
    text = page('benchmark-card.md')
    fields = [cells[0] for cells in table_rows(text, 'Fill in the card')]
    assert len(fields) == 13 and fields[0] == 'Question and decision' and fields[-1] == 'Sources and reuse'
    for phrase in ('Date the plan before evaluation and retain later amendments',
                   'Fit preprocessing on training data; tune on validation data; freeze choices before testing',
                   'archive the predictions and exclusions before interpreting them',
                   'If a test result prompts a new model choice, mark that iteration as development and obtain a new held-out test',
                   'Declare the primary metric before selecting the best-looking result', 'retain their counts'):
        assert phrase in text, phrase

    fig, ax = diagram('', size=(11.5, 6.0), xlim=(0, 17), ylim=(0, 8.9))
    # the card, as one page
    ax.add_patch(FancyBboxPatch((0.2, 0.35), 8.0, 8.3, boxstyle='round,pad=0.02,rounding_size=0.12', facecolor=tint(TEAL, 0.06),
                                edgecolor=TEAL, linewidth=1.7))
    label(ax, 0.55, 8.18, 'BENCHMARK CARD', TEAL, 12.5, ha='left', weight='bold')
    label(ax, 7.85, 8.18, 'dated before evaluation: ________', MUTED, SMALL, ha='right')
    ax.plot([0.5, 7.9], [7.82, 7.82], color=TEAL, lw=1.2)
    for k, field in enumerate(fields):
        y = 7.4 - k * 0.54
        ax.add_patch(Rectangle((0.6, y - 0.12), 0.24, 0.24, facecolor=BG, edgecolor=TEAL, linewidth=1.3))
        label(ax, 1.08, y, field, FG, SMALL, ha='left')
        ax.plot([4.75, 7.8], [y - 0.13, y - 0.13], color=GRID, lw=1.2)
    # the order of work
    label(ax, 9.1, 8.18, 'THE ORDER OF WORK', ORANGE, 12.5, ha='left', weight='bold')
    steps = [('1', 'Fill in the card and date the plan', TEAL), ('2', 'Fit on training data,\ntune on validation data', TEAL),
             ('3', 'Freeze every choice', TEAL), ('4', 'Run the sealed test once; archive\npredictions and exclusions', ORANGE),
             ('5', 'Interpret and report, with all\nfailure counts retained', ORANGE)]
    ys = [6.78, 5.52, 4.26, 2.72, 1.46]
    for (number, step, color), y in zip(steps, ys):
        box(ax, 9.1, y, 7.7, 0.98, '', color=color, lw=1.7)
        label(ax, 9.55, y + 0.49, number, color, 14, weight='bold')
        label(ax, 10.05, y + 0.49, step, FG, SMALL, ha='left', linespacing=1.12)
    for upper, lower in zip(ys[:-1], ys[1:]):
        arrow(ax, (12.95, upper - 0.04), (12.95, lower + 1.02), color=MUTED, lw=1.5)
    ax.plot([9.1, 16.8], [3.98, 3.98], color=FG, lw=1.3, ls=DASH)
    label(ax, 16.8, 3.98, ' test results opened', FG, SMALL, ha='right')
    ax.texts[-1].set_bbox(dict(facecolor=BG, edgecolor='none', pad=1.5))
    label(ax, 9.1, 0.68, 'If a result prompts a new model choice, that iteration is\ndevelopment: obtain a new held-out test before a confirmatory claim.',
          RED, SMALL, ha='left', linespacing=1.15)
    save(fig, 'benchmark-card-layout', 'The thirteen fields of a benchmark card and the order of work around the sealed test',
         'Left: the card drawn as one page, headed with the date of the plan and listing thirteen fields to record before '
         'evaluation: ' + ', '.join(fields) + '. Right: the order of work in five steps. First, fill in the card and date '
         'the plan. Second, fit on training data and tune on validation data. Third, freeze every choice. A dashed line '
         'marks the opening of the test results. Fourth, run the sealed test once and archive the predictions and '
         'exclusions. Fifth, interpret and report, with all failure counts retained. A note adds that if a result '
         'prompts a new model choice, that iteration is development and a new held-out test is needed before a '
         'confirmatory claim.')


# ---------------------------------------------------------------- registry
GROUPS = {
    'assessments': [assess_evidence_by_part, assess_marks_inside],
    'problems': [ps_two_clocks, ps_film_circuit, ps_part3_chain, ps_belief_scene, fact_stereo_smell],
    'solutions': [sol_cpe_bode, sol_predictive_value, sol_map_by_hand],
    'math': [math_curve_gallery, math_chain, fact_olfactory_white],
    'navigation': [site_map, fact_mole_nostrils],
    'curriculum': [curriculum_bench_load, curriculum_ten_weeks],
    'teaching': [teaching_build_lab, teaching_odk_session],
    'benchmark': [benchmark_card_layout],
}

if __name__ == '__main__':
    wanted = sys.argv[1:] or list(GROUPS)
    unknown = [name for name in wanted if name not in GROUPS]
    if unknown:
        sys.exit(f'unknown group {unknown}; choose from {list(GROUPS)}')
    for name in wanted:
        for draw in GROUPS[name]:
            draw()
