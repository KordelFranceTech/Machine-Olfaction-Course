"""Six diagrams that map the course: labs, schedule, build stages, prerequisites, marking and the dossier.

Run from the repository root:

    python3 tools/figures/course_maps.py             # everything
    python3 tools/figures/course_maps.py labs build  # only the groups named

Each diagram is read from the page it sits on. The lab map takes every lab's stage, modules and ODK
checkpoint from that lab's front matter and ODK box; the course map parses the schedule tables of
docs/curriculum.md; the build diagram parses the stage table of docs/build-ladder.md; the marks come from
the table in docs/teaching-guide.md. If a page changes, rerun this script and the diagram follows. Where a
page is too free in form to parse (the prerequisite questions, the dossier sections) the content is
written out below and checked against the page with assertions.
"""
import re
import sys
import textwrap

from matplotlib.patches import FancyArrowPatch

from style import diagram, box, arrow, save, plt, ROOT, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

DOCS = ROOT / 'docs'
SMALL = 10.5
DASH = (0, (5, 3))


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


def span(text):
    """'3–4' -> (3, 4); '8' -> (8, 8)."""
    numbers = [int(v) for v in re.findall(r'\d+', text)]
    return numbers[0], numbers[-1]


def parts():
    """The five parts, each with its name and its first and last module, from the course plan."""
    found = []
    for cells in table_rows(page('curriculum.md'), 'Five parts'):
        number, name = cells[0].split(' · ')
        first, last = span(re.search(r'Modules \[(\d+–\d+)\]', cells[1]).group(1))
        found.append((int(number), name, first, last))
    assert [(p[0], p[2], p[3]) for p in found] == [(1, 1, 3), (2, 4, 6), (3, 7, 11), (4, 12, 15), (5, 16, 20)]
    return found


# ---------------------------------------------------------------- labs/index.md
def lab_facts():
    """Stage, modules and ODK checkpoint of each lab, read from the lab's own page."""
    facts = []
    for path in sorted((DOCS / 'labs').glob('[0-9][0-9]-*.md')):
        text = path.read_text()
        title, kicker, meta = (re.search(rf'^{key}: "(.+)"', text, re.M).group(1) for key in ('title', 'kicker', 'meta'))
        number = int(re.search(r'Lab (\d+)', kicker).group(1))
        stages = list(range(10)) if 'all ten stages' in kicker else [int(v) for v in re.findall(r'B(\d)', kicker)]
        needs = re.search(r'needs Modules? ([^·]+)', meta).group(1)
        run = re.match(r'(\d+) to (\d+)', needs)
        modules = list(range(int(run.group(1)), int(run.group(2)) + 1)) if run else [int(v) for v in re.findall(r'\d+', needs)]
        odk_box = re.search(r'^> \*\*ODK application · (.+?)\*\*', text, re.M)
        if odk_box:
            stage = re.match(r'O(\d)(?:–O(\d))?', odk_box.group(1))
        else:                                                              # Lab 08 names its checkpoint on the labs index
            stage = None
        odk = list(range(int(stage.group(1)), int(stage.group(2) or stage.group(1)) + 1)) if stage else []
        facts.append(dict(number=number, title=title, stages=stages, modules=modules, odk=odk, applied=[]))
    assert [f['number'] for f in facts] == list(range(1, 12))
    index = page('labs/index.md')
    for cells in table_rows(index, 'ODK integration'):                      # two rows the lab pages leave to the index
        if cells[0].startswith('03 ·'):
            assert 'Keep the synthetic exercise' in cells[1]
            facts[2]['applied'] = [int(v) for v in re.findall(r'\[O(\d)', cells[1])]
        if cells[0].startswith('08 ·') and not facts[7]['odk']:
            facts[7]['odk'] = [int(v) for v in re.findall(r'\[O(\d)', cells[1])]
    for cells, fact in zip(table_rows(index, 'The labs'), facts):           # the index must agree with the lab pages
        assert cells[0].startswith(f'[{fact["number"]:02d} · {fact["title"]}]'), cells[0]
        listed = list(range(10)) if cells[1] == 'All ten' else [int(v) for v in re.findall(r'\[B(\d)\]', cells[1])]
        assert listed == fact['stages'], (fact['number'], listed)
    return facts


def labs_map():
    facts = lab_facts()
    fig, ax = diagram('', size=(11, 5.3), xlim=(0, 16.3), ylim=(-0.55, 7.25))
    cell, row_h, top = 0.3, 0.5, 5.6
    x_mod, x_build, x_odk = 4.05, 10.4, 13.75
    blocks = [(x_mod, 20, BLUE, 'Needs modules', lambda k: f'{k + 1:02d}'),
              (x_build, 10, ORANGE, 'Goes with build stage', lambda k: f'B{k}'),
              (x_odk, 8, TEAL, 'ODK checkpoint', lambda k: f'O{k}')]
    for x0, count, color, heading, name in blocks:
        ax.text(x0 + count * cell / 2, 7.0, heading, color=color, fontsize=12, fontweight='bold', ha='center', va='center')
        for k in range(count):
            ax.text(x0 + (k + 0.5) * cell, top + 0.28, name(k), color=MUTED, fontsize=8.5, ha='center', va='center')
    for number, name, first, last in parts():
        left, right = x_mod + (first - 1) * cell + 0.04, x_mod + last * cell - 0.04
        ax.plot([left, right], [6.2, 6.2], color=BLUE, lw=1.4, alpha=0.7)
        ax.text((left + right) / 2, 6.42, f'Part {number}', color=BLUE, fontsize=9.5, ha='center', va='center')
    for r, fact in enumerate(facts):
        y = top - (r + 1) * row_h
        if r % 2 == 0:
            ax.add_patch(plt.Rectangle((0, y), 16.3, row_h, facecolor=GRID, edgecolor='none', alpha=0.22))
        ax.text(0.12, y + row_h / 2, f'{fact["number"]:02d}', color=MUTED, fontsize=SMALL, ha='left', va='center', fontweight='bold')
        ax.text(0.62, y + row_h / 2, fact['title'], color=FG, fontsize=SMALL, ha='left', va='center')
        marks = ([(x_mod, m - 1, BLUE, True) for m in fact['modules']] + [(x_build, s, ORANGE, True) for s in fact['stages']]
                 + [(x_odk, o, TEAL, True) for o in fact['odk']] + [(x_odk, o, TEAL, False) for o in fact['applied']])
        taken = {(x0, k) for x0, k, _, _ in marks}
        for x0, count, _, _, _ in blocks:
            for k in range(count):
                if (x0, k) not in taken:
                    ax.plot(x0 + (k + 0.5) * cell, y + row_h / 2, '.', color=GRID, ms=3)
        for x0, k, color, solid in marks:
            ax.add_patch(plt.Rectangle((x0 + k * cell + 0.035, y + 0.1), cell - 0.07, row_h - 0.2, facecolor=color if solid else BG,
                                       edgecolor=color, linewidth=1.4))
    ax.add_patch(plt.Rectangle((0.14, -0.45), cell - 0.07, row_h - 0.2, facecolor=BG, edgecolor=TEAL, linewidth=1.4))
    ax.text(0.62, -0.3, 'Outlined: Lab 03 stays a synthetic exercise; its lesson on what a fit can identify is applied at this '
            'checkpoint.', color=MUTED, fontsize=9.5, ha='left', va='center')
    lines = '. '.join(
        f'Lab {f["number"]:02d}, {f["title"]}: modules {", ".join(f"{m:02d}" for m in f["modules"])}; '
        + ('all ten build stages' if len(f['stages']) == 10 else 'stage ' + ' and '.join(f'B{s}' for s in f['stages']))
        + ('; ODK ' + ' and '.join(f'O{o}' for o in f['odk']) if f['odk'] else
           '; exercise stays synthetic, lesson applied at ' + ' and '.join(f'O{o}' for o in f['applied']))
        for f in facts)
    save(fig, 'labs-map', 'The eleven labs against modules, build stages and ODK checkpoints',
         'A grid with one row for each of the eleven labs and three blocks of columns: the twenty modules grouped into '
         'five parts, the ten build stages B0 to B9 of the independent reference build, and the eight ODK checkpoints '
         'O0 to O7. A filled cell marks a module the lab needs, the stage it goes with, or the checkpoint its ODK '
         f'application belongs to. {lines}.')


# ---------------------------------------------------------------- curriculum.md
def course_map():
    text = page('curriculum.md')
    weeks = {}
    for cells in table_rows(text, 'Fourteen weeks at the bench'):
        weeks[int(cells[0])] = dict(read=[int(v) for v in re.findall(r'\d+', cells[1])],
                                    bench=sorted(set(re.findall(r'B\d', cells[2]))), note=cells[2],
                                    labs=[int(v) for v in re.findall(r'\d+', cells[3])])
    assert sorted(weeks) == list(range(1, 15))
    odk = [(re.search(r'\[(O\d)\]', cells[1]).group(1), *span(cells[0])) for cells in table_rows(text, 'ODK alongside the course')]
    assert [stage for stage, _, _ in odk] == ['O0', 'O1', 'O2', 'O3', 'O5', 'O4', 'O6', 'O7']
    part_of = {m: number for number, _, first, last in parts() for m in range(first, last + 1)}

    fig, ax = diagram('', size=(11.5, 6.3), xlim=(0, 16.75), ylim=(0, 9.75))
    x0 = 2.55                                                              # left edge of week 1; one unit per week

    def bar(first, last, y, h, label, color, fontsize=SMALL, weight='normal'):
        box(ax, x0 + first - 1 + 0.05, y, last - first + 0.9, h, label, color=color, fontsize=fontsize, lw=1.5)
        if weight == 'bold':
            ax.texts[-1].set_fontweight('bold')

    # Path A above the shared spine.
    ax.text(0.05, 9.45, 'PATH A  ·  Scentience ODK (recommended): checkpoints O0–O7', color=TEAL, fontsize=12, fontweight='bold',
            va='center')
    names = {'O2': 'O2 · baselines', 'O3': 'O3 · response, recovery', 'O4': 'O4 · a held-out day', 'O6': 'O6 · robotics',
             'O7': 'O7 · OVLM comparison, dossier'}
    for stage, first, last in odk:
        upper = stage != 'O7'                                              # O7 overlaps O4 and O6, so it takes its own row
        bar(first, last, 8.3 if upper else 7.45, 0.68, names.get(stage, stage), TEAL)
    ax.text(0.05, 8.64, 'kit activity', color=TEAL, fontsize=SMALL, va='center')

    # The spine both paths share: parts, weeks, reading and labs.
    ax.add_patch(plt.Rectangle((0, 3.02), 16.75, 4.2, facecolor=GRID, edgecolor='none', alpha=0.2))
    ax.text(0.05, 6.75, 'part', color=FG, fontsize=SMALL, va='center')
    week_part = {w: part_of[min(info['read'])] if info['read'] else 5 for w, info in weeks.items()}
    for number, name, _, _ in parts():
        mine = [w for w, p in week_part.items() if p == number]
        bar(min(mine), max(mine), 6.45, 0.6, f'Part {number}', FG, weight='bold')
    ax.text(0.05, 5.95, 'week', color=FG, fontsize=SMALL, va='center')
    ax.text(0.05, 5.1, 'read modules', color=BLUE, fontsize=SMALL, va='center')
    ax.text(0.05, 3.85, 'labs', color=PURPLE, fontsize=SMALL, va='center')
    for w, info in weeks.items():
        xc = x0 + w - 0.5
        ax.text(xc, 5.95, str(w), color=MUTED, fontsize=11, ha='center', va='center')
        ax.text(xc, 5.1, '\n'.join(f'{m:02d}' for m in info['read']), color=BLUE, fontsize=SMALL, ha='center', va='center',
                linespacing=1.1)
        short = [lab for lab in info['labs'] if lab != 8]
        if short:
            ax.text(xc, 4.05, '\n'.join(f'{lab:02d}' for lab in short), color=PURPLE, fontsize=SMALL, ha='center', va='center',
                    linespacing=1.1, fontweight='bold')
    capstone = [w for w, info in weeks.items() if 8 in info['labs']]
    bar(min(capstone), max(capstone), 3.12, 0.5, 'Lab 08 · capstone', PURPLE)

    # Path B below it.
    ax.text(0.05, 2.62, 'PATH B  ·  Independent reference build: stages B0–B9', color=ORANGE, fontsize=12, fontweight='bold',
            va='center')
    ax.text(0.05, 1.72, 'bench session', color=ORANGE, fontsize=SMALL, va='center')
    runs = []                                                              # consecutive weeks on the same stages become one box
    for w in sorted(weeks):
        stages = tuple(weeks[w]['bench'])
        if runs and runs[-1][0] == stages:
            runs[-1][2] = w
        else:
            runs.append([stages, w, w])
    for stages, first, last in runs:
        if stages:
            bar(first, last, 1.38, 0.68, '  '.join(stages), ORANGE)
        elif 'Dossier defence' in weeks[first]['note']:
            bar(first, last, 1.38, 0.68, 'defence', ORANGE, fontsize=9.5)
    key = '   ·   '.join(f'{number} {name}' for number, name, _, _ in parts())
    ax.text(8.4, 0.7, 'Parts:  ' + key, color=FG, fontsize=SMALL, ha='center', va='center')
    ax.text(8.4, 0.22, 'Choose one path for the practical work. Reading and labs are the same for both.', color=MUTED,
            fontsize=SMALL, ha='center', va='center')
    described = '; '.join(f'week {w}: read {", ".join(f"{m:02d}" for m in info["read"]) or "nothing"}'
                          + (f', lab {" and ".join(f"{lab:02d}" for lab in info["labs"])}' if info['labs'] else '')
                          + (f', bench {" and ".join(info["bench"])}' if info['bench'] else '') for w, info in weeks.items())
    save(fig, 'course-map', 'Course map: five parts over fourteen weeks, with the ODK checkpoints above and the build stages below',
         'A fourteen-week timeline. In the middle, shared by both practical paths: the five parts, the modules read each '
         'week and the labs. Part 1 fills week 1, Part 2 weeks 2 and 3, Part 3 weeks 4 to 7, Part 4 weeks 8 to 10 and Part '
         '5 weeks 11 to 14; Lab 08, the capstone, runs from week 11 to week 14. Above, Path A, the Scentience ODK: '
         + ', '.join(f'{stage} in week{"" if a == b else "s"} {a}{"" if a == b else f" to {b}"}' for stage, a, b in odk)
         + '. Below, Path B, the independent reference build, with the dossier defence in week 14. ' + described + '.')


# ---------------------------------------------------------------- build-ladder.md
def build_dependency():
    text = page('build-ladder.md')
    stages = [(re.search(r'\[(B\d)\]', cells[0]).group(1), plain(cells[1]), plain(cells[2]))
              for cells in table_rows(text, 'The ten stages')]
    assert [s[0] for s in stages] == [f'B{k}' for k in range(10)]
    assert 'within a factor of two of the B3 result' in stages[0][2]         # the two links drawn at the left
    assert 'that number bounds every detection limit that follows' in text and 'Detection limit' in stages[7][2]

    fig, ax = diagram('', size=(10.5, 7.6), xlim=(0, 12), ylim=(0, 11.9))
    ax.text(2.2, 11.55, 'Stage', color=ORANGE, fontsize=12, fontweight='bold', ha='left', va='center')
    ax.text(3.55, 11.55, 'You make, and the test it must pass before the next stage starts', color=FG, fontsize=12,
            fontweight='bold', ha='left', va='center')
    ys = [10.55 - 1.08 * k for k in range(10)]
    for k, ((stage, make, test), y) in enumerate(zip(stages, ys)):
        box(ax, 2.2, y - 0.33, 0.95, 0.66, stage, color=ORANGE, fontsize=12.5, text_color=ORANGE, lw=1.8)
        ax.texts[-1].set_fontweight('bold')
        ax.text(3.55, y + 0.2, make, color=FG, fontsize=11.5, ha='left', va='center', fontweight='bold')
        ax.text(3.55, y - 0.22, test, color=MUTED, fontsize=SMALL, ha='left', va='center')
        if k < 9:
            arrow(ax, (2.675, y - 0.37), (2.675, ys[k + 1] + 0.37), color=MUTED, lw=1.5)

    def link(start, end, color, rad, label, lx, ly):
        ax.add_patch(FancyArrowPatch((2.12, ys[start]), (2.12, ys[end]), connectionstyle=f'arc3,rad={rad}', arrowstyle='-|>',
                                     mutation_scale=13, color=color, lw=1.5, linestyle=DASH))
        ax.text(lx, ly, label, color=color, fontsize=9.5, ha='center', va='center', linespacing=1.15)

    link(3, 0, TEAL, -0.42, 'the B3 result\nchecks the\nB0 prediction', 1.02, (ys[0] + ys[3]) / 2 + 1.0)
    link(1, 7, BLUE, 0.3, 'the B1 noise\nfloor bounds\nthe detection\nlimit at B7', 0.72, (ys[1] + ys[7]) / 2 - 1.3)
    save(fig, 'build-dependency', 'The ten build stages in order, each with its acceptance test',
         'A ladder of ten stages from B0 at the top to B9 at the bottom, joined by arrows: a stage starts only when the one '
         'before it has passed. ' + ' '.join(f'{stage}: {make}; test: {test}.' for stage, make, test in stages)
         + ' Two dashed links mark results that reach across stages: the oxygen current measured at B3 checks the '
         'prediction made at B0, and the noise floor recorded at B1 bounds the detection limit estimated at B7.')


# ---------------------------------------------------------------- getting-started.md
def prereq_map():
    text = page('getting-started.md')
    topics = [('Chemistry', 'questions 8–9', TEAL, [1, 2]), ('Calculus', 'questions 1–2', BLUE, [3, 7, 14]),
              ('Circuits', 'question 10', ORANGE, [6, 10]), ('Linear algebra', 'questions 5–6', PURPLE, [13]),
              ('Probability', 'questions 3–4', RED, [12, 13, 19]), ('Programming', 'question 7', FG, [])]
    answers = re.split(r'\n\d+\. \*\*', text.split('## Ten questions', 1)[1].split('\n## ', 1)[0])[1:]
    assert len(answers) == 10
    for name, _, _, modules in topics:                                    # every module drawn is one the answers name
        mine = ' '.join(a for a in answers if a.startswith(name))
        assert sorted(set(int(v) for v in re.findall(r'\[Module (\d+)\]', mine))) == modules, (name, modules)
    assert 'the labs use Python' in text

    fig, ax = diagram('', size=(10.5, 4.7), xlim=(0, 14.4), ylim=(0, 6.4))
    ax.text(0.1, 6.1, 'UNDERGRADUATE FOUNDATIONS THE TEN QUESTIONS CHECK', color=FG, fontsize=11.5, fontweight='bold', va='center')
    chip, x_first, y_chip = 0.53, 0.3, 1.75
    centre = {m: x_first + (m - 1) * chip + chip / 2 + 0.22 * (next(n for n, _, a, b in parts() if a <= m <= b) - 1)
              for m in range(1, 21)}
    x_labs = centre[20] + chip / 2 + 0.35
    used = {m for _, _, _, modules in topics for m in modules}
    width, gap = 2.15, 0.2
    for k, (name, questions, color, modules) in enumerate(topics):
        x = 0.1 + k * (width + gap)
        box(ax, x, 4.55, width, 1.15, '', color=color, lw=1.8)
        ax.text(x + width / 2, 5.3, name, color=color, fontsize=12, fontweight='bold', ha='center', va='center')
        ax.text(x + width / 2, 4.88, questions, color=MUTED, fontsize=SMALL, ha='center', va='center')
        targets = [centre[m] for m in modules] or [x_labs + 0.85]
        for target in targets:
            ax.add_patch(FancyArrowPatch((x + width / 2, 4.5), (target, y_chip + chip + 0.06), arrowstyle='-|>',
                                         mutation_scale=11, color=color, lw=1.5, alpha=0.9))
    for m in range(1, 21):
        edge = FG if m in used else GRID
        ax.add_patch(plt.Rectangle((centre[m] - chip / 2 + 0.04, y_chip), chip - 0.08, chip, facecolor=BG, edgecolor=edge,
                                   linewidth=1.5 if m in used else 1.0))
        ax.text(centre[m], y_chip + chip / 2, f'{m:02d}', color=FG if m in used else MUTED, fontsize=10, ha='center', va='center',
                fontweight='bold' if m in used else 'normal')
    box(ax, x_labs, y_chip, 1.7, chip, 'eleven labs', color=FG, fontsize=SMALL, lw=1.5)
    for number, name, first, last in parts():
        left, right = centre[first] - chip / 2 + 0.06, centre[last] + chip / 2 - 0.06
        ax.plot([left, right], [1.5, 1.5], color=MUTED, lw=1.3)
        ax.text((left + right) / 2, 1.02, '\n'.join(textwrap.wrap(f'Part {number} · {name}', 16)), color=MUTED, fontsize=9.5,
                ha='center', va='center', linespacing=1.15)
    ax.text(x_labs + 0.85, 1.02, 'Python, in\nevery notebook', color=MUTED, fontsize=9.5, ha='center', va='center', linespacing=1.15)
    ax.text(0.1, 0.15, 'Numbered boxes are the twenty modules. An arrow ends on a module that an answer to that question names.', color=MUTED,
            fontsize=9.5, va='center')
    save(fig, 'prereq-map', 'Prerequisite map: six undergraduate foundations and the modules that use them',
         'Six boxes across the top name the undergraduate foundations checked by the ten diagnostic questions. Below, the '
         'twenty modules stand in a row grouped into the five parts of the course, with the labs at the end. Arrows run '
         'from each foundation to the modules its answers name. '
         + ' '.join(f'{name} ({questions}): ' + (', '.join(f'Module {m:02d}' for m in modules) if modules else 'the eleven labs,'
                                               ' which use Python') + '.' for name, questions, _, modules in topics))


# ---------------------------------------------------------------- teaching-guide.md
def teaching_evidence_and_marks():
    text = page('teaching-guide.md')
    marks = [(plain(cells[0]), int(cells[1].split()[0])) for cells in table_rows(text, 'Assessing')]
    assert [w for _, w in marks] == [30, 25, 20, 25] and sum(w for _, w in marks) == 100
    sentence = re.search(r'Collect the evidence as the course progresses: (.+?)\.', text).group(1)
    collected = [re.match(r'(?:and )?(.+) in Part (\d)', item.strip()).groups() for item in sentence.split(', ')]
    assert [int(n) for _, n in collected] == [1, 2, 3, 4, 5]
    assert 'before its validation recordings' in text and 'swap cards between groups' in text

    fig, ax = diagram('', size=(10.5, 5.2), xlim=(0, 12.6), ylim=(0, 6.5))
    ax.text(0.1, 6.2, 'FROM A DEMONSTRATION TO A BENCHMARK', color=TEAL, fontsize=12, fontweight='bold', va='center')
    box(ax, 0.1, 4.95, 9.85, 0.9, 'Benchmark card, written before the validation recordings:\ntask, independent reference, '
        'trial or session unit, split, baseline, score and failure policy', color=TEAL, fontsize=10)
    width, gap = 1.81, 0.2
    for k, (what, number) in enumerate(collected):
        x = 0.1 + k * (width + gap)
        box(ax, x, 3.5, width, 1.2, '', color=BLUE, lw=1.6)
        ax.text(x + width / 2, 4.42, f'Part {number}', color=BLUE, fontsize=11, fontweight='bold', ha='center', va='center')
        ax.text(x + width / 2, 3.93, '\n'.join(textwrap.wrap(what, 17)), color=FG, fontsize=10, ha='center', va='center',
                linespacing=1.15)
        if k < len(collected) - 1:
            arrow(ax, (x + width + 0.03, 4.1), (x + width + gap - 0.03, 4.1), color=MUTED, lw=1.3)
    arrow(ax, (9.98, 4.6), (10.42, 4.6), color=MUTED, lw=1.6)
    box(ax, 10.45, 3.5, 2.05, 2.35, 'Capstone:\ncards swapped;\na second group\nreproduces\none result', color=ORANGE, fontsize=10)

    ax.text(0.1, 2.75, 'WHERE THE MARKS GO', color=TEAL, fontsize=12, fontweight='bold', va='center')
    short = {30: 'Acceptance tests:\nbuild log or agreed\nODK integrations', 20: 'Problem set'}
    left = 0.1
    for (name, weight), color in zip(marks, (ORANGE, BLUE, PURPLE, TEAL)):
        w = 12.4 * weight / 100
        ax.add_patch(plt.Rectangle((left + 0.04, 0.75), w - 0.08, 1.55, facecolor=color, alpha=0.18, edgecolor=color, linewidth=1.6))
        label = short.get(weight) if weight in (30, 20) else None
        if label is None:
            label = 'Labs 01 to 07\nand 09 to 11' if name.startswith('Labs') else 'Design dossier and\nits defence in Lab 08'
        ax.text(left + w / 2, 1.78, f'{weight} %', color=color, fontsize=14, fontweight='bold', ha='center', va='center')
        ax.text(left + w / 2, 1.2, label, color=FG, fontsize=9.5, ha='center', va='center', linespacing=1.12)
        left += w
    ax.text(0.1, 0.3, 'A failed test that is diagnosed earns the marks; a pass with no log earns none.', color=MUTED,
            fontsize=SMALL, va='center')
    assert 'A failed test, diagnosed, earns the marks' in text and 'A pass with no log earns none' in text
    assert marks[1][0] == 'Labs 01 to 07 and 09 to 11' and marks[3][0] == 'Design dossier and its defence in Lab 08'
    save(fig, 'teaching-evidence-and-marks', 'Evidence a group collects through the five parts, and how the marks are split',
         'Top: a benchmark card, written before the validation recordings, names the task, independent reference, trial '
         'or session unit, split, baseline, score and failure policy. Under it, five boxes list the evidence collected as the course progresses: '
         + '; '.join(f'Part {number}, {what}' for what, number in collected) + '. In the capstone the cards are swapped and a '
         'second group reproduces one result. Bottom: a bar divided by assessment weight: '
         + '; '.join(f'{name}, {weight} percent' for name, weight in marks) + '.')


# ---------------------------------------------------------------- design-studio.md
def dossier_sequence():
    text = page('design-studio.md')
    sections = re.findall(r'^## (\d) · (.+)$', text, re.M)
    assert [int(n) for n, _ in sections] == list(range(1, 8))
    assert 'Write sections 1 to 5 before you build or measure anything, and date them' in text
    for phrase in ('every requirement has a test', 'every design value has a source', 'every result has a rung',
                   'the open risks say what you would do next', 'Keep the failures', 'Include one test of a refusal'):
        assert phrase in text, phrase

    fig, ax = diagram('', size=(10.5, 4.9), xlim=(0, 12.6), ylim=(0, 6.1))
    width, gap, y, h = 1.5, 0.22, 2.75, 1.5
    xs = [0.2 + k * (width + gap) + (0.5 if k >= 5 else 0) for k in range(7)]
    for (number, name), x in zip(sections, xs):
        color = TEAL if int(number) <= 5 else ORANGE
        box(ax, x, y, width, h, '', color=color, lw=1.8)
        ax.text(x + width / 2, y + 1.12, number, color=color, fontsize=14, fontweight='bold', ha='center', va='center')
        ax.text(x + width / 2, y + 0.55, '\n'.join(textwrap.wrap(name, 14)), color=FG, fontsize=10, ha='center', va='center',
                linespacing=1.15)
    for a, b in zip(xs[:-1], xs[1:]):
        arrow(ax, (a + width + 0.03, y + h / 2), (b - 0.03, y + h / 2), color=MUTED, lw=1.3)
    divide = (xs[4] + width + xs[5]) / 2
    ax.plot([divide, divide], [1.0, 5.55], color=FG, lw=1.3, ls=DASH)
    ax.text(divide, 5.82, 'first build or measurement', color=FG, fontsize=SMALL, ha='center', va='center')
    ax.plot([xs[0], xs[4] + width], [4.62, 4.62], color=TEAL, lw=1.6)
    ax.text((xs[0] + xs[4] + width) / 2, 5.0, 'Written and dated before you build or measure anything', color=TEAL, fontsize=11.5,
            fontweight='bold', ha='center', va='center')
    ax.plot([xs[5], xs[6] + width], [4.62, 4.62], color=ORANGE, lw=1.6)
    ax.text((xs[5] + xs[6] + width) / 2, 5.0, 'Filled in as tests are run', color=ORANGE, fontsize=11.5, fontweight='bold',
            ha='center', va='center')
    notes = [(2, 'every requirement\nhas a test', TEAL), (3, 'every value\nhas a source', TEAL),
             (4, 'limits fixed and dated;\none test of a refusal', TEAL), (5, 'every result has a rung;\nfailures are kept', ORANGE),
             (6, 'each risk names\nthe next test', ORANGE)]
    for k, note, color in notes:
        ax.text(xs[k] + width / 2, 2.25, note, color=MUTED, fontsize=9.5, ha='center', va='center', linespacing=1.15)
    box(ax, xs[3] + 0.3, 0.45, 2.85, 0.78, 'Benchmark card, attached\nbefore evaluating', color=BLUE, fontsize=10)
    arrow(ax, (xs[4] + width / 2, 1.27), (xs[4] + width / 2, 1.82), color=BLUE, lw=1.5)
    box(ax, xs[5] + 0.35, 0.45, 2.85, 0.78, 'Then: the capstone lab,\nwhere the dossier is defended', color=PURPLE, fontsize=10)
    arrow(ax, (xs[6] + width / 2, 1.82), (xs[6] + width / 2, 1.27), color=PURPLE, lw=1.5)
    assert 'each risk' not in text and 'Next test' in text                # the last note paraphrases the risk table's heading
    save(fig, 'dossier-sequence', 'The seven sections of the design dossier, split at the first measurement',
         'Seven numbered boxes in a row: ' + ', '.join(f'{n} {name}' for n, name in sections) + '. Sections 1 to 5 are '
         'written and dated before anything is built or measured; a dashed line marks the first build or measurement; '
         'sections 6 and 7 are filled in as tests are run. Notes under the boxes give the conditions for a complete '
         'dossier: every requirement has a test, every design value has a source, limits are fixed and dated with one '
         'test of a refusal, every result has a rung with failures kept, and each open risk names the next test. A '
         'benchmark card is attached to the acceptance tests before evaluating, and the finished dossier goes to the '
         'capstone lab.')


GROUPS = {'labs': labs_map, 'course': course_map, 'build': build_dependency, 'prereq': prereq_map,
          'teaching': teaching_evidence_and_marks, 'dossier': dossier_sequence}

if __name__ == '__main__':
    wanted = sys.argv[1:] or list(GROUPS)
    unknown = [name for name in wanted if name not in GROUPS]
    if unknown:
        sys.exit(f'unknown group {unknown}; choose from {list(GROUPS)}')
    for name in wanted:
        GROUPS[name]()
