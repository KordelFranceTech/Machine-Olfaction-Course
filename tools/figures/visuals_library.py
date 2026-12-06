"""Figures and "Did you know?" spots for the library pages and the glossary.

Run from the repository root:

    python3 tools/figures/visuals_library.py              # everything
    python3 tools/figures/visuals_library.py glossary     # only the groups named

Groups: index, fundamentals, systems, data, olfaction, citing, glossary, facts.

Where a figure restates a page (which reading supports which module, the entries by year, the citation),
it is read from that page, so rerun this script when the page changes. Numbers on the fact spots come from
the sources cited in the box beside each one; nothing here is a measurement made for the course.
"""
import re
import sys

from spot import *  # noqa: F401,F403
from spot import spot, save_spot, PINK, GREEN
from style import figure, diagram, box, arrow, save

YELLOW = '#ffd166'
DOCS = ROOT / 'docs'
REFS = DOCS / 'references'
DASH = (0, (5, 3))


def _save(fig, slug, title, description):
    save(fig, slug, title, description)
    path = OUT / f'{slug}.svg'
    path.write_text('\n'.join(line.rstrip() for line in path.read_text().split('\n')))


def entries(name):
    """Every reading on a library page as (section, year, tag kind, [codes], line)."""
    found, section = [], None
    for line in (REFS / name).read_text().split('\n'):
        if line.startswith('## '):
            section = line[3:].strip()
        year = re.match(r'- .+?\((\d{4})\)', line)
        if not year:
            continue
        tag = re.search(r'\*(Used in|Extends) (.+?)\.\*\s*$', line)
        assert tag, line[:80]
        found.append((section, int(year.group(1)), tag.group(1), re.findall(r'\[([^\]]+)\]\(', tag.group(2)), line))
    return found


def rounded(ax, x, y, w, h, color, lw=1.6, fill=BG, alpha=1.0):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.10', facecolor=fill,
                                edgecolor=color, linewidth=lw, alpha=alpha))


# ---------------------------------------------------------------- references/index.md
# (year, label, authors, venue, DOI or arXiv number, strand, peer reviewed)
DATES = [
    (1961, 'An instrument for measuring and classifying odours', 'Moncrieff', 'J. Appl. Physiol.',
     '10.1152/jappl.1961.16.4.742', 'nose', True),
    (1964, 'An electronic analogue for the olfactory processes', 'Wilkens & Hartman', 'Ann. N.Y. Acad. Sci.',
     '10.1111/j.1749-6632.1964.tb45092.x', 'nose', True),
    (1982, 'An electronic nose from broadly tuned semiconductor sensors', 'Persaud & Dodd', 'Nature',
     '10.1038/299352a0', 'nose', True),
    (1991, 'The odorant receptor gene family is identified', 'Buck & Axel', 'Cell',
     '10.1016/0092-8674(91)90418-X', 'biology', True),
    (2000, 'A colorimetric sensor array makes odours visible', 'Rakow & Suslick', 'Nature',
     '10.1038/35021028', 'nose', True),
    (2006, 'Chemical sensing with mobile robots is reviewed', 'Lilienthal, Loutfi & Duckett', 'Sensors',
     '10.3390/s6111616', 'robot', True),
    (2007, 'Infotaxis: searching without gradients', 'Vergassola, Villermaux & Shraiman', 'Nature',
     '10.1038/nature05464', 'robot', True),
    (2017, 'An open challenge predicts perception from molecular structure', 'Keller et al.', 'Science',
     '10.1126/science.aal2014', 'model', True),
    (2021, 'Mice discriminate odour fluctuations at up to 40 Hz', 'Ackels et al.', 'Nature',
     '10.1038/s41586-021-03514-2', 'biology', True),
    (2023, 'A principal odour map', 'Lee et al.', 'Science', '10.1126/science.ade4401', 'model', True),
    (2024, 'A miniature nose resolves pulses tens of milliseconds long', 'Dennler et al.', 'Sci. Adv.',
     '10.1126/sciadv.adp1764', 'nose', True),
    (2026, 'COLIP-2: olfaction-vision-language embeddings', 'France', 'arXiv preprint and model card',
     'arXiv:2607.17559', 'model', False),
]
STRANDS = {'nose': ('instruments', TEAL), 'biology': ('biology', PURPLE), 'robot': ('robots and search', ORANGE),
           'model': ('models of smell', BLUE)}


def timeline():
    assert len(DATES) == 12 and all(len(d[1].split()) < 10 for d in DATES)
    assert 'COLIP-2: Olfaction-Vision-Language Embeddings](https://arxiv.org/abs/2607.17559)' in \
        (REFS / 'olfaction-and-data.md').read_text()                       # cited as the course cites it
    n = len(DATES)
    fig, ax = diagram('Machine olfaction in a dozen dates', size=(10, 7.9), xlim=(0, 10), ylim=(-0.35, n + 0.6))
    x_year, x_line, x_text = 0.75, 1.5, 1.92
    ax.plot([x_line, x_line], [0.75, n + 0.25], color=GRID, lw=2.5, zorder=1)
    for i, (year, label, who, venue, _, strand, reviewed) in enumerate(DATES):
        y = n - i
        color = STRANDS[strand][1]
        ax.text(x_year, y, str(year), ha='center', va='center', fontsize=15, fontweight='bold', color=color)
        ax.plot(x_line, y, 'o', ms=12, mfc=color if reviewed else BG, mec=color, mew=2.2, zorder=3)
        ax.text(x_text, y + 0.19, label, ha='left', va='center', fontsize=12.5, color=FG)
        ax.text(x_text, y - 0.24, f'{who} · {venue}', ha='left', va='center', fontsize=11, color=MUTED)
    x = 0.45
    for name, color in STRANDS.values():
        ax.plot(x, 0.0, 'o', ms=10, mfc=color, mec=color)
        ax.text(x + 0.2, 0.0, name, ha='left', va='center', fontsize=11, color=MUTED)
        x += 0.5 + 0.1 * len(name)
    ax.plot(x, 0.0, 'o', ms=10, mfc=BG, mec=BLUE, mew=2)
    ax.text(x + 0.2, 0.0, 'not yet peer reviewed', ha='left', va='center', fontsize=11, color=MUTED)
    listing = '. '.join(f'{year}: {label} ({who}, {venue}, {doi})' for year, label, who, venue, doi, _, _ in DATES)
    _save(fig, 'lib-timeline', 'Machine olfaction in a dozen dates',
          'A vertical timeline of twelve publications, coloured by strand: instruments, biology, robots and search, '
          f'and models of smell. {listing}. The last entry is a preprint and is drawn as an open circle.')


# ---------------------------------------------------------------- references/fundamentals.md
SHORT = [  # one short name for each entry, in page order; checked against the page below
    ('BIPM', 2019, 'SI units'), ('JCGM', 2012, 'vocabulary of metrology'), ('NIST', 1997, 'Chemistry WebBook'),
    ('NIST', 2026, 'ILThermo database'), ('Sander', 2023, 'Henry’s law constants'),
    ('IUPAC', 2025, 'Gold Book definitions'), ('Bard, Faulkner & White', 2022, 'the textbook'),
    ('Buzzeo et al.', 2003, 'oxygen in an ionic liquid'), ('Tanner et al.', 2014, 'oxygen solubility, kinetics'),
    ('Elgrishi et al.', 2018, 'cyclic voltammetry guide'), ('Kornyshev', 2007, 'the double layer'),
    ('Buzzeo, Hardacre & Compton', 2004, 'the case'), ('Silvester', 2019, 'miniaturised sensors'),
    ('O’Mahony et al.', 2008, 'water and the window'), ('Freire et al.', 2010, 'hydrolysis of anions'),
    ('Rehman & Zeng', 2012, 'liquids in sensors'), ('Wang et al.', 2016, 'capacitive readout'),
    ('Lazanas & Prodromidis', 2023, 'impedance tutorial'), ('Boukamp', 1995, 'Kramers–Kronig test'),
    ('Banga et al.', 2020, 'comparing liquids'), ('Deng & Nakamoto', 2023, 'odour biosensors'),
]


def fundamentals_map():
    found = entries('fundamentals.md')
    assert len(found) == len(SHORT) == 21
    for (who, year, _), (_, y, _, _, line) in zip(SHORT, found):
        assert y == year and line[2:].replace("'", '’').startswith(who.split(' et al.')[0].split(',')[0].split(' &')[0]), line[:60]
    cols = ([(f'{m:02d}', f'{m:02d}', BLUE) for m in range(1, 12)] + [(s, s, ORANGE) for s in ('B0', 'B3', 'B7')]
            + [('Lab 01', '01', PURPLE), ('Lab 03', '03', PURPLE)])
    assert {c for _, _, _, codes, _ in found for c in codes} == {c[0] for c in cols}
    cell, row = 0.36, 0.40
    x0 = 5.45
    gaps = {11: 0.22, 14: 0.22}                                             # a little air before stages and labs
    xs, x = [], x0
    for k in range(len(cols)):
        x += gaps.get(k, 0)
        xs.append(x)
        x += cell
    sections = []
    for sec, *_ in found:
        if sec not in sections:
            sections.append(sec)
    rows = len(found) + len(sections)
    top = rows * row
    fig, ax = diagram('', size=(11, 8.6), xlim=(0, x + 0.1), ylim=(-0.75, top + 1.25))
    for name, first, last, color in (('Modules', 0, 10, BLUE), ('Build', 11, 13, ORANGE), ('Labs', 14, 15, PURPLE)):
        ax.text((xs[first] + xs[last] + cell) / 2, top + 1.0, name, color=color, fontsize=12.5, fontweight='bold',
                ha='center', va='center')
    for name, first, last in (('Part 1', 0, 2), ('Part 2', 3, 5), ('later parts', 6, 10)):
        ax.plot([xs[first] + 0.04, xs[last] + cell - 0.04], [top + 0.5, top + 0.5], color=BLUE, lw=1.3, alpha=0.7)
        ax.text((xs[first] + xs[last] + cell) / 2, top + 0.68, name, color=BLUE, fontsize=11, ha='center', va='center')
    for (_, label, color), xk in zip(cols, xs):
        ax.text(xk + cell / 2, top + 0.22, label, color=color, fontsize=11, ha='center', va='center')
    y = top
    it = iter(zip(SHORT, found))
    for sec in sections:
        y -= row
        ax.text(0.05, y + row / 2 - 0.03, sec.upper(), color=MUTED, fontsize=11, fontweight='bold', ha='left', va='center')
        ax.plot([0.05, x], [y + 0.03, y + 0.03], color=GRID, lw=0.9)
        for _ in range(sum(1 for f in found if f[0] == sec)):
            (who, year, what), (_, _, kind, codes, _) = next(it)
            y -= row
            ax.text(0.2, y + row / 2, f'{who} {year}', color=FG, fontsize=11, ha='left', va='center')
            ax.text(x0 - 0.15, y + row / 2, what, color=MUTED, fontsize=11, ha='right', va='center')
            for (code, _, color), xk in zip(cols, xs):
                if code in codes:
                    ax.add_patch(plt.Rectangle((xk + 0.045, y + 0.07), cell - 0.09, row - 0.14, linewidth=1.4,
                                               facecolor=color if kind == 'Used in' else BG, edgecolor=color))
                else:
                    ax.plot(xk + cell / 2, y + row / 2, '.', color=GRID, ms=3.5)
    ax.add_patch(plt.Rectangle((0.2, -0.56), cell - 0.09, row - 0.14, facecolor=BLUE, edgecolor=BLUE, linewidth=1.4))
    ax.text(0.62, -0.43, 'cited there', color=MUTED, fontsize=11, ha='left', va='center')
    ax.add_patch(plt.Rectangle((2.2, -0.56), cell - 0.09, row - 0.14, facecolor=BG, edgecolor=BLUE, linewidth=1.4))
    ax.text(2.62, -0.43, 'further reading for it', color=MUTED, fontsize=11, ha='left', va='center')
    lines = '. '.join(f'{who} {year}, {what}: {"used in" if kind == "Used in" else "extends"} {", ".join(codes)}'
                      for (who, year, what), (_, _, kind, codes, _) in zip(SHORT, found))
    _save(fig, 'lib-fundamentals-map', 'Which reading supports which module, build stage and lab',
          'A grid. Twenty-one rows are the readings on this page, grouped under its six headings. Sixteen columns are '
          'Modules 01 to 11, build stages B0, B3 and B7, and Labs 01 and 03. A filled cell marks a module, stage or lab '
          f'that cites the reading; an outlined cell marks further reading. {lines}.')


# ---------------------------------------------------------------- references/systems-and-validation.md
CHAIN = [  # (link, question, where the page's route starts, colour)
    ('Sampling, humidity\nand storage', 'Did the vapour reach the sensor unchanged?', 'Pagonis et al. 2017', TEAL),
    ('Electronics', 'Was the current recorded faithfully?', 'Dryden & Wheeler 2015', BLUE),
    ('Calibration and\nuncertainty', 'What level does the reading mean,\nand how sure is that?',
     'Burgués et al. 2018,\nthen JCGM 2008', ORANGE),
    ('Breath and\nclinical evidence', 'Was the claim tested on the right group\nand reported in full?',
     'Horváth et al. 2017', PURPLE),
    ('System design\nand evidence', 'Was the whole system verified\nagainst its requirements?', 'NASA 2016', RED),
]


def evidence_chain():
    text = (REFS / 'systems-and-validation.md').read_text()
    for key in ('Pagonis first', 'Start with DStat', 'Burgués for the method on a gas sensor, then the JCGM guide',
                'Horváth for collection', 'NASA (2016)'):
        assert key in text, key
    fig, ax = diagram('Five links between a vapour and a claim', size=(10, 5.9), xlim=(0, 10), ylim=(0, 6.3))
    ax.text(1.6, 5.95, 'Link', color=MUTED, fontsize=11.5, fontweight='bold', ha='center', va='center')
    ax.text(5.15, 5.95, 'The question its readings answer', color=MUTED, fontsize=11.5, fontweight='bold', ha='center',
            va='center')
    ax.text(8.6, 5.95, 'Start with', color=MUTED, fontsize=11.5, fontweight='bold', ha='center', va='center')
    h, pitch = 0.82, 1.14
    for i, (link, question, start, color) in enumerate(CHAIN):
        y = 4.85 - i * pitch
        box(ax, 0.2, y, 2.8, h, link, color=color, fontsize=12)
        ax.texts[-1].set_fontweight('bold')
        ax.text(5.15, y + h / 2, question, color=FG, fontsize=12, ha='center', va='center', linespacing=1.3)
        ax.text(8.6, y + h / 2, start, color=color, fontsize=11.5, ha='center', va='center', linespacing=1.3)
        if i < len(CHAIN) - 1:
            arrow(ax, (1.6, y - 0.03), (1.6, y - pitch + h + 0.05), color=MUTED)
    _save(fig, 'lib-evidence-chain', 'Five links between a vapour and a claim',
          'Diagram. Five boxes in a chain, one for each section of the page, each with the question its readings answer '
          'and the reading the page says to start with. '
          + ' '.join(f'{link.replace(chr(10), " ")}: {q.replace(chr(10), " ")} Start with {s.replace(chr(10), " ")}.'
                     for link, q, s, _ in CHAIN))


# ---------------------------------------------------------------- references/data-and-reproducibility.md
# Month numbers of each batch, from the record's own page: https://archive.ics.uci.edu/dataset/224
BATCHES = {1: [1, 2], 2: [3, 4, 8, 9, 10], 3: [11, 12, 13], 4: [14, 15], 5: [16], 6: [17, 18, 19, 20], 7: [21],
           8: [22, 23], 9: [24, 30], 10: [36]}


def drift_batches():
    text = (REFS / 'data-and-reproducibility.md').read_text()
    assert 'ten batches, 36 months' in text
    months = sorted(m for ms in BATCHES.values() for m in ms)
    assert len(BATCHES) == 10 and max(months) == 36 and len(months) == len(set(months)) == 23
    fig, ax = figure(size=(10, 3.3))
    ax.set(xlim=(0.3, 36.7), ylim=(-0.65, 1.95))
    ax.set_title('The drift record: ten batches across 36 months', pad=10)
    for m in range(1, 37):
        ax.add_patch(plt.Rectangle((m - 0.44, 0), 0.88, 1, facecolor=BG, edgecolor=GRID, linewidth=1.2))
    for b, ms in BATCHES.items():
        color = TEAL if b % 2 else ORANGE
        for m in ms:
            ax.add_patch(plt.Rectangle((m - 0.44, 0), 0.88, 1, facecolor=color, edgecolor=color, linewidth=1.2))
        runs, run = [], [ms[0]]
        for m in ms[1:]:
            if m == run[-1] + 1:
                run.append(m)
            else:
                runs.append(run)
                run = [m]
        runs.append(run)
        for run in runs:
            ax.text((run[0] + run[-1]) / 2, 1.3, str(b), color=color, fontsize=13, fontweight='bold', ha='center', va='center')
    ax.text(0.56, 1.7, 'batch number', color=MUTED, fontsize=11.5, ha='left', va='center')
    ax.annotate('no recordings', xy=(27, 0.5), xytext=(27, -0.42), color=MUTED, fontsize=11.5, ha='center', va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.1))
    ax.annotate('', xy=(6, 0.5), xytext=(6, -0.42), arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.1))
    ax.text(6, -0.42, 'no recordings', color=MUTED, fontsize=11.5, ha='center', va='center',
            bbox=dict(facecolor=BG, edgecolor='none', pad=2))
    ax.texts[-2].set_bbox(dict(facecolor=BG, edgecolor='none', pad=2))
    ax.set_xticks([1, 6, 12, 18, 24, 30, 36])
    ax.set_xlabel('month of the record')
    ax.yaxis.set_visible(False)
    for side in ('left', 'right', 'top'):
        ax.spines[side].set_visible(False)
    _save(fig, 'lib-drift-batches', 'The gas sensor array drift record: ten batches across 36 months',
          'A strip of 36 months. Months with recordings are filled and carry their batch number: '
          + '; '.join(f'batch {b}, months {", ".join(map(str, ms))}' for b, ms in BATCHES.items())
          + '. Thirteen months have no recordings: 5 to 7, 25 to 29 and 31 to 35.')


RECORD = [  # (heading, lines, checklist items, colour)
    ('Source', 'record, version,\ndate, file hash,\nlicence, citation', '1–2', TEAL),
    ('Data dictionary', 'every column:\nits unit and\nits instrument', '3', BLUE),
    ('Split', 'made before any\nprocessing; groups\nkept whole', '4–5', ORANGE),
    ('Code', 'seeds, software\nversions and\nthe commit', '6', PURPLE),
    ('Result', 'a baseline,\nan interval, the\ncases that failed', '7', GREEN),
]


def reproducible_record():
    text = (REFS / 'data-and-reproducibility.md').read_text()
    for key in ('1. Name the source', '3. Keep a data dictionary', '4. Split before you process', '5. Keep groups together',
                '6. Record seeds', '7. Report a baseline', '8. Label synthetic data', '9. Share no personal data'):
        assert key in text, key
    fig, ax = diagram('What travels with a result', size=(10, 4.1), xlim=(0, 10), ylim=(0, 4.1))
    w, gap = 1.7, 0.325
    for i, (head, lines, items, color) in enumerate(RECORD):
        x = 0.1 + i * (w + gap)
        rounded(ax, x, 1.15, w, 2.55, color)
        ax.text(x + w / 2, 3.33, head, color=color, fontsize=12.5, fontweight='bold', ha='center', va='center')
        ax.text(x + w / 2, 2.37, lines, color=FG, fontsize=11, ha='center', va='center', linespacing=1.4)
        ax.text(x + w / 2, 1.42, f'checklist {items}', color=MUTED, fontsize=11, ha='center', va='center')
        if i < len(RECORD) - 1:
            arrow(ax, (x + w + 0.03, 2.45), (x + w + gap - 0.03, 2.45), color=MUTED)
    rounded(ax, 0.1, 0.15, 9.8, 0.7, GRID)
    ax.text(5.0, 0.5, 'On every file and figure: synthetic data labelled as synthetic, and no personal data  ·  checklist 8–9',
            color=FG, fontsize=11, ha='center', va='center')
    _save(fig, 'lib-reproducible-record', 'What travels with a reproducible result',
          'Diagram. Five boxes joined by arrows, each tied to items of the reproducibility checklist. Source: record, '
          'version, date, file hash, licence and citation (items 1 and 2). Data dictionary: every column with its unit '
          'and instrument (item 3). Split: made before any processing, with groups kept whole (items 4 and 5). Code: '
          'seeds, software versions and the commit (item 6). Result: a baseline, an interval and the cases that failed '
          '(item 7). A bar beneath all five: synthetic data labelled as synthetic and no personal data, on every file '
          'and figure (items 8 and 9).')


# ---------------------------------------------------------------- references/olfaction-and-data.md
def library_text():
    return (REFS / 'olfaction-and-data.md').read_text()


# An invented pattern: which receptors respond to which odorant (2 strong, 1 weak).
CODE = [('odorant A', TEAL, {1: 2, 2: 1, 4: 2, 7: 1}), ('odorant B', ORANGE, {2: 2, 3: 2, 4: 1}),
        ('odorant C', BLUE, {1: 1, 5: 2, 6: 2, 8: 1}), ('odorant D', PURPLE, {3: 1, 4: 2, 6: 1, 7: 2, 8: 2})]
# An invented pattern: response of three broadly tuned sensors to three vapours, arbitrary units.
PATTERN = [('ethanol', TEAL, (0.9, 0.5, 0.3)), ('acetone', ORANGE, (0.4, 0.85, 0.55)),
           ('isopropanol', BLUE, (0.7, 0.3, 0.8))]


def combinatorial_code():
    text = library_text()
    assert 'The biological array: overlapping receptor responses' in text
    assert 'unselective sensors plus pattern recognition' in text
    fig, (a, b) = figure(1, 2, size=(10, 4.3), gridspec_kw={'width_ratios': [1.15, 1]})
    fig.suptitle('No single element names the smell; the combination does', fontsize=15, fontweight='bold')
    a.set(xlim=(-2.6, 8.8), ylim=(-0.75, 5.3))
    a.axis('off')
    a.set_title('In a nose: receptors', fontsize=13, color=MUTED, fontweight='normal', pad=4)
    a.text(4.5, 4.75, 'receptor', color=MUTED, fontsize=11.5, ha='center', va='center')
    for r in range(1, 9):
        a.text(r, 4.25, str(r), color=MUTED, fontsize=12, ha='center', va='center')
    for i, (name, color, hits) in enumerate(CODE):
        y = 3.4 - i
        a.text(-0.1, y, name, color=color, fontsize=12.5, ha='right', va='center')
        for r in range(1, 9):
            if r in hits:
                a.plot(r, y, 'o', ms=21 if hits[r] == 2 else 11, color=color)
            else:
                a.plot(r, y, '.', ms=4, color=GRID)
    a.plot(1.0, -0.42, 'o', ms=21, color=MUTED)
    a.text(1.5, -0.42, 'strong', color=MUTED, fontsize=11.5, ha='left', va='center')
    a.plot(4.2, -0.42, 'o', ms=11, color=MUTED)
    a.text(4.6, -0.42, 'weak response', color=MUTED, fontsize=11.5, ha='left', va='center')
    b.set(xlim=(-0.2, 11.6), ylim=(-0.62, 1.42))
    b.axis('off')
    b.set_title('In an electronic nose: sensors', fontsize=13, color=MUTED, fontweight='normal', pad=4)
    for i, (name, color, values) in enumerate(PATTERN):
        x0 = 0.5 + i * 3.9
        b.plot([x0 - 0.3, x0 + 3.0], [0, 0], color=GRID, lw=1.3)
        for k, v in enumerate(values):
            b.add_patch(plt.Rectangle((x0 + k * 0.95, 0), 0.72, v, facecolor=color, edgecolor=color))
            b.text(x0 + k * 0.95 + 0.36, -0.13, str(k + 1), color=MUTED, fontsize=12, ha='center', va='center')
        b.text(x0 + 1.3, 1.17, name, color=color, fontsize=12.5, ha='center', va='center')
    b.text(5.7, -0.42, 'sensor', color=MUTED, fontsize=11.5, ha='center', va='center')
    rows = '; '.join(f'{name} excites receptors {", ".join(str(r) for r in hits)}' for name, _, hits in CODE)
    _save(fig, 'lib-combinatorial-code', 'A combinatorial code in a nose and in an electronic nose',
          'Schematic with invented patterns. Left: four odorants against eight receptors; each odorant excites several '
          f'receptors and most receptors answer to several odorants: {rows}. Right: three bar patterns for ethanol, '
          'acetone and isopropanol on three broadly tuned sensors; every sensor responds to every vapour, and the three '
          'patterns differ.')


def claim_and_check():
    text = library_text()
    for key in ('The three-year drift benchmark and an ensemble baseline', 'Read before you trust any result on the drift benchmark',
                'The claim: odours learned online by a spiking circuit', 'The critique. Read with the [reply]',
                'Moyal, Imam & Cleland (2024)'):
        assert key in text, key
    fig, ax = diagram('Read a claim with its check', size=(10, 4.5), xlim=(0, 10), ylim=(0, 4.5))

    def card(x, y, w, head, who, note, color):
        rounded(ax, x, y, w, 1.6, color)
        ax.text(x + w / 2, y + 1.3, head, color=color, fontsize=12.5, fontweight='bold', ha='center', va='center')
        ax.text(x + w / 2, y + 0.84, who, color=FG, fontsize=11.5, ha='center', va='center', linespacing=1.25)
        ax.text(x + w / 2, y + 0.3, note, color=MUTED, fontsize=11, ha='center', va='center')

    card(0.15, 2.55, 4.3, 'A benchmark', 'Vergara et al. 2012', 'three years of drift, one baseline', BLUE)
    card(5.55, 2.55, 4.3, 'Its audit', 'Dennler et al. 2022', 'read before you trust a score on it', ORANGE)
    arrow(ax, (4.52, 3.35), (5.48, 3.35), color=MUTED)
    w = 2.95
    card(0.15, 0.35, w, 'A claim', 'Imam & Cleland 2020', 'a circuit learns odours online', BLUE)
    card(0.15 + w + 0.42, 0.35, w, 'The critique', 'Dennler, van Schaik\n& Schmuker 2024', '', ORANGE)
    card(0.15 + 2 * (w + 0.42), 0.35, w, 'The reply', 'Moyal, Imam\n& Cleland 2024', '', PURPLE)
    ax.text(0.15 + w + 0.42 + w / 2, 0.58, 'limits of what it recognises', color=MUTED, fontsize=11, ha='center', va='center')
    ax.text(0.15 + 2 * (w + 0.42) + w / 2, 0.58, 'read beside the critique', color=MUTED, fontsize=11, ha='center', va='center')
    arrow(ax, (0.15 + w + 0.05, 1.15), (0.15 + w + 0.37, 1.15), color=MUTED)
    arrow(ax, (0.15 + 2 * w + 0.47, 1.15), (0.15 + 2 * w + 0.79, 1.15), color=MUTED)
    _save(fig, 'lib-claim-and-check', 'Two claims on this page and the papers that check them',
          'Diagram in two rows. Top: a benchmark, the three-year drift record of Vergara and colleagues (2012), leads to '
          'its audit by Dennler and colleagues (2022), to read before trusting a score on it. Bottom: a claim, Imam and '
          'Cleland (2020), that a spiking circuit learns odours online, leads to the critique by Dennler, van Schaik and '
          'Schmuker (2024) on the limits of what it recognises, and then to the reply by Moyal, Imam and Cleland (2024).')


def strands(rng, n=2400, count=3):
    """A toy plume at one instant: a few wandering filaments that widen downwind. For illustration only."""
    xs, ys = [], []
    for _ in range(count):
        x = rng.uniform(0, 1, n // count)
        phase = rng.uniform(0, 2 * np.pi, 3)
        wander = sum(a * np.sin(2 * np.pi * f * x + p) for a, f, p in zip((0.16, 0.09, 0.05), (1.1, 2.7, 5.3), phase))
        xs.append(x)
        ys.append(0.5 + x * wander + rng.normal(0, 0.006 + 0.022 * x, x.size))
    return np.concatenate(xs), np.concatenate(ys)


def whiff_trace(rng, seconds=20.0, dt=0.01, rate=0.9):
    """A toy record at one point: smooth whiffs of random size and length between blanks. For illustration only."""
    t = np.arange(0, seconds, dt)
    c = np.zeros_like(t)
    centre = rng.exponential(1 / rate)
    while centre < seconds:
        width = 0.05 + rng.exponential(0.09)
        c += (0.45 + rng.exponential(0.5)) * np.exp(-0.5 * ((t - centre) / width) ** 2)
        centre += 4 * width + rng.exponential(1 / rate)
    return t, c


def plume_four_views():
    text = library_text()
    assert ('Murlis for the picture, Crimaldi & Koseff for the measurement, Celani for the statistics, '
            'Vergassola for what a searcher can do with them') in text
    rng = np.random.default_rng(16)
    fig, axes = figure(1, 4, size=(10, 3.5))
    fig.suptitle('Four readings, four views of one plume', fontsize=15, fontweight='bold')
    views = [('The picture', 'Murlis et al. 1992'), ('The measurement', 'Crimaldi & Koseff 2001'),
             ('The statistics', 'Celani et al. 2014'), ('The searcher', 'Vergassola et al. 2007')]
    for ax, (head, who), color in zip(axes, views, (TEAL, BLUE, ORANGE, PURPLE)):
        ax.set(xlim=(0, 1), ylim=(0, 1))
        ax.set_xticks([])
        ax.set_yticks([])
        for side in ax.spines.values():
            side.set_color(GRID)
        ax.set_title(head, fontsize=13, color=color, pad=6)
        ax.set_xlabel(who, fontsize=11.5, color=MUTED, labelpad=7)
    a, b, c, d = axes
    # the picture: a source, the wind and a few filaments
    x = np.linspace(0, 1, 200)
    for phase, amp in ((0.3, 0.20), (2.1, -0.16), (4.0, 0.10)):
        a.plot(0.1 + 0.85 * x, 0.45 + x * amp * np.sin(7 * x + phase) + 0.12 * x * np.sin(2.2 * x + phase), color=TEAL, lw=1.6)
    a.plot(0.1, 0.45, 'o', ms=9, color=FG)
    a.text(0.1, 0.33, 'source', color=FG, fontsize=11.5, ha='left', va='center')
    a.annotate('', xy=(0.62, 0.9), xytext=(0.3, 0.9), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.6))
    a.text(0.66, 0.9, 'wind', color=MUTED, fontsize=11.5, ha='left', va='center')
    # the measurement: the same kind of plume as an image
    px, py = strands(rng)
    image, _, _ = np.histogram2d(py, px, bins=(70, 70), range=((0, 1), (0, 1)))
    kernel = np.exp(-0.5 * (np.arange(-3, 4) / 1.0) ** 2)
    for axis in (0, 1):
        image = np.apply_along_axis(lambda v: np.convolve(v, kernel / kernel.sum(), mode='same'), axis, image)
    from matplotlib.colors import LinearSegmentedColormap
    b.imshow(image, origin='lower', extent=(0, 1, 0, 1), aspect='auto', vmax=np.percentile(image, 99.5),
             cmap=LinearSegmentedColormap.from_list('plume', [BG, '#1d5560', BLUE, FG]))
    # the statistics: whiffs and blanks at one point
    t, trace = whiff_trace(rng, seconds=12, rate=0.8)
    c.plot(0.04 + 0.92 * t / t.max(), 0.14 + 0.62 * trace / trace.max(), color=ORANGE, lw=1.6)
    c.plot([0.04, 0.96], [0.14, 0.14], color=GRID, lw=1.2)
    on = trace > 0.1
    edges = np.flatnonzero(np.diff(on.astype(int)))
    gaps = [(edges[k], edges[k + 1]) for k in range(len(edges) - 1) if not on[edges[k] + 1]]
    lo, hi = max(gaps, key=lambda g: g[1] - g[0])
    mid = 0.04 + 0.92 * (t[lo] + t[hi]) / 2 / t.max()
    c.text(mid, 0.26, 'blank', color=MUTED, fontsize=11.5, ha='center', va='center')
    peak = int(np.argmax(trace))
    c.text(min(max(0.04 + 0.92 * t[peak] / t.max(), 0.14), 0.84), 0.86, 'whiff', color=ORANGE, fontsize=11.5, ha='center', va='center')
    c.text(0.5, 0.05, 'time at one point', color=MUTED, fontsize=11, ha='center', va='center')
    # the searcher: a schematic path that widens its sweeps between hits
    path = np.array([(0.9, 0.2), (0.74, 0.62), (0.62, 0.22), (0.52, 0.7), (0.43, 0.38), (0.36, 0.66), (0.27, 0.46),
                     (0.2, 0.58), (0.14, 0.52)])
    d.plot(path[:, 0], path[:, 1], color=PURPLE, lw=1.8)
    hits = path[[1, 3, 5, 7]]
    d.plot(hits[:, 0], hits[:, 1], 'o', ms=7, color=FG)
    d.plot(0.1, 0.52, '*', ms=17, color=YELLOW)
    d.plot(0.9, 0.2, 's', ms=8, color=PURPLE)
    d.text(0.9, 0.09, 'start', color=PURPLE, fontsize=11.5, ha='center', va='center')
    d.text(0.12, 0.38, 'source', color=YELLOW, fontsize=11.5, ha='left', va='center')
    d.plot(0.45, 0.9, 'o', ms=7, color=FG)
    d.text(0.5, 0.9, 'a hit', color=FG, fontsize=11.5, ha='left', va='center')
    _save(fig, 'lib-plume-four-views', 'Four readings, four views of one plume',
          'Four small panels of synthetic and schematic drawings. The picture (Murlis and colleagues 1992): thin '
          'filaments wander downwind of a source. The measurement (Crimaldi and Koseff 2001): the same structure as an '
          'image of bright filaments on a dark field. The statistics (Celani and colleagues 2014): a record at one point '
          'made of short whiffs separated by blanks. The searcher (Vergassola and colleagues 2007): a path that sweeps '
          'from side to side, collects four hits and closes on the source.')


def drone(ax, x, y, s, color, antenna=False):
    """A small four-rotor craft seen from above."""
    for dx, dy in ((1, 1), (1, -1), (-1, 1), (-1, -1)):
        ax.plot([x, x + dx * s], [y, y + dy * s], color=color, lw=2.4, solid_capstyle='round', zorder=2)
        ax.add_patch(Circle((x + dx * s, y + dy * s), 0.6 * s, facecolor=BG, edgecolor=color, linewidth=1.8, zorder=3))
    ax.add_patch(Circle((x, y), 0.36 * s, facecolor=color, edgecolor=color, zorder=4))
    if antenna:
        ax.plot([x, x + 2.3 * s], [y, y], color=YELLOW, lw=2.0, zorder=5)
        for k in np.linspace(0.9, 2.2, 6):
            ax.plot([x + k * s, x + (k + 0.22) * s], [y, y + 0.34 * s], color=YELLOW, lw=1.5, zorder=5)
            ax.plot([x + k * s, x + (k + 0.22) * s], [y, y - 0.34 * s], color=YELLOW, lw=1.5, zorder=5)


def small_searchers():
    text = library_text()
    for key in ('A 27 g drone maps an ethanol source in three dimensions in under 3 min',
                'Three 37.5 g drones seek a gas source together', 'A moth antenna as the sensor on a nano-drone'):
        assert key in text, key
    fig, ax = diagram('The smallest searchers on this list', size=(10, 3.9), xlim=(0, 10), ylim=(0, 3.9))
    ax.set_aspect('equal')
    w = 3.1
    tiles = [('27 g', 'maps an ethanol source\nin 3D in under 3 min', 'Burgués et al. 2019', TEAL),
             ('3 × 37.5 g', 'seek a gas source\ntogether', 'Duisterhof et al. 2021', ORANGE),
             ('a moth antenna', 'is the sensor on\na nano-drone', 'Anderson et al. 2020', PURPLE)]
    for i, (big, what, who, color) in enumerate(tiles):
        x = 0.13 + i * (w + 0.22)
        rounded(ax, x, 0.12, w, 3.6, GRID, lw=1.4)
        cx = x + w / 2
        if i == 0:
            drone(ax, cx, 3.02, 0.26, color)
        elif i == 1:
            for dx in (-0.95, 0, 0.95):
                drone(ax, cx + dx, 3.02, 0.2, color)
        else:
            drone(ax, cx - 0.25, 3.02, 0.26, color, antenna=True)
        ax.text(cx, 2.0, big, color=color, fontsize=30 if i < 2 else 19, fontweight='bold', ha='center', va='center')
        ax.text(cx, 1.17, what, color=FG, fontsize=12, ha='center', va='center', linespacing=1.35)
        ax.text(cx, 0.42, who, color=MUTED, fontsize=11.5, ha='center', va='center')
    _save(fig, 'lib-small-searchers', 'The smallest searchers on this list',
          'Three tiles, each with a small four-rotor craft drawn from above. One craft of 27 grams maps an ethanol source '
          'in three dimensions in under 3 minutes (Burgués and colleagues 2019). Three craft of 37.5 grams each seek a gas '
          'source together (Duisterhof and colleagues 2021). A moth antenna is the sensor on a nano-drone (Anderson and '
          'colleagues 2020).')


def ratings_in_numbers():
    text = library_text()
    for key in ('55 people rate 480 molecules on intensity, pleasantness and 20 descriptors', 'in 332 people',
                'tested prospectively on 400 new molecules'):
        assert key in text, key
    fig, ax = diagram('Human ratings on this list, in numbers', size=(10, 3.5), xlim=(0, 10), ylim=(0, 3.5))
    rounded(ax, 0.12, 0.12, 5.5, 3.2, GRID, lw=1.4)
    for k, (n, label) in enumerate((('55', 'people'), ('480', 'molecules'), ('20', 'descriptors'))):
        cx = 1.05 + k * 1.83
        ax.text(cx, 2.45, n, color=PURPLE, fontsize=38, fontweight='bold', ha='center', va='center')
        ax.text(cx, 1.62, label, color=FG, fontsize=12.5, ha='center', va='center')
    ax.text(2.87, 1.08, 'each also rated for intensity and pleasantness', color=FG, fontsize=11.5, ha='center', va='center')
    ax.text(2.87, 0.45, 'Keller & Vosshall 2016', color=MUTED, fontsize=11.5, ha='center', va='center')
    for x, n, label, who, color in ((5.84, '332', 'people: receptor genes\ntied to what they smell', 'Trimmer et al. 2019', BLUE),
                                    (7.97, '400', 'new molecules: a test\nset up in advance', 'Lee et al. 2023', TEAL)):
        rounded(ax, x, 0.12, 1.92, 3.2, GRID, lw=1.4)
        ax.text(x + 0.96, 2.45, n, color=color, fontsize=38, fontweight='bold', ha='center', va='center')
        ax.text(x + 0.96, 1.42, label, color=FG, fontsize=11, ha='center', va='center', linespacing=1.35)
        ax.text(x + 0.96, 0.45, who, color=MUTED, fontsize=11.5, ha='center', va='center')
    _save(fig, 'lib-ratings-in-numbers', 'Human ratings on this list, in numbers',
          'Three tiles. Keller and Vosshall (2016): 55 people, 480 molecules and 20 descriptors, each molecule also rated '
          'for intensity and pleasantness. Trimmer and colleagues (2019): 332 people, whose receptor genes were tied to '
          'what they smell. Lee and colleagues (2023): 400 new molecules, a test set up in advance.')


ROWS = [  # (section heading on the page, short name, colour)
    ('Arrays, features and drift', 'Arrays, features, drift', TEAL),
    ('Fast and neuromorphic sensing', 'Fast, neuromorphic sensing', BLUE),
    ('Plume physics and search theory', 'Plume physics, search theory', BLUE),
    ('Navigation by scent', 'Navigation by scent', ORANGE),
    ('Human–machine alignment in scent', 'Human–machine alignment', PURPLE),
    ('Multimodal fusion', 'Multimodal fusion', RED),
    ('Kordel Kade France and collaborators: from sensing to embodied systems', 'France and collaborators', YELLOW),
    ('Valentina Parma, Joel Mainland and human measurement', 'Parma, Mainland: human measures', PINK),
]


def readings_by_year():
    found = entries('olfaction-and-data.md')
    assert [r[0] for r in ROWS] == list(dict.fromkeys(f[0] for f in found))
    years = [f[1] for f in found]
    recent = sum(y >= 2016 for y in years)
    print(f'   by year: {len(found)} entries, {min(years)} to {max(years)}, {recent} from 2016 on')
    assert (len(found), min(years), max(years), recent) == (75, 1982, 2026, 56)      # the caption quotes these
    fig, ax = figure(size=(10, 5.2))
    ax.set_title('Every reading on this page, by year', pad=10)
    for i, (section, name, color) in enumerate(ROWS):
        y = len(ROWS) - 1 - i
        mine = [f[1] for f in found if f[0] == section]
        ax.plot([1980, 2027.5], [y, y], color=GRID, lw=0.9, zorder=1)
        for year in sorted(set(mine)):
            c = mine.count(year)
            for j in range(c):
                ax.plot(year, y + (j - (c - 1) / 2) * 0.2, 'o', ms=7, color=color, zorder=3)
        ax.text(1979.2, y, f'{name}  ({len(mine)})', color=color, fontsize=11.5, ha='right', va='center')
    ax.annotate('Persaud & Dodd', xy=(1982, 7), xytext=(1985.2, 7.42), color=MUTED, fontsize=11, va='center',
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=1.0))
    ax.set(xlim=(1980, 2027.5), ylim=(-0.75, 7.8))
    ax.set_xticks([1985, 1995, 2005, 2015, 2025])
    ax.yaxis.set_visible(False)
    for side in ('left', 'right', 'top'):
        ax.spines[side].set_visible(False)
    ax.set_xlabel('year of publication')
    counts = '; '.join(f'{name}, {sum(1 for f in found if f[0] == section)} entries from '
                       f'{min(f[1] for f in found if f[0] == section)} to {max(f[1] for f in found if f[0] == section)}'
                       for section, name, _ in ROWS)
    _save(fig, 'lib-readings-by-year', 'Every reading on this page, by year of publication',
          f'A dot for each of the {len(found)} entries on the page, in eight rows, one for each section, against year of '
          f'publication from {min(years)} to {max(years)}. {counts}. {recent} of the {len(found)} date from 2016 or later.')


# ---------------------------------------------------------------- references/citing-the-course.md
PIECES = [  # (text exactly as the page prints it, what it is, note, colour)
    ('France, K. K.', 'Author', 'family name, then initials', TEAL),
    ('(2026).', 'Year', 'of the edition you used', BLUE),
    ('Foundations of Machine Olfaction', 'Title', 'set in italics', ORANGE),
    ('(Version 2.0.0)', 'Version', 'the one you read', PURPLE),
    ('[Unpublished course materials].', 'Status', 'no DOI or date assigned yet', RED),
    ('Scentience.', 'Affiliation', 'of the author', GREEN),
]


def citation_anatomy():
    text = (REFS / 'citing-the-course.md').read_text()
    printed = ' '.join(f'*{p}*' if what == 'Title' else p for p, what, _, _ in PIECES)
    assert f'> {printed}\n' in text, printed
    assert 'Add the specific module, lab or figure title and the package checksum' in text
    fig, ax = diagram('The parts of the course citation', size=(10, 4.9), xlim=(0, 10), ylim=(0, 4.9))
    for i, (piece, what, note, color) in enumerate(PIECES):
        y = 4.4 - i * 0.6
        ax.text(0.25, y, piece, color=color, fontsize=13.5, ha='left', va='center',
                fontstyle='italic' if what == 'Title' else 'normal')
        ax.plot([4.75, 5.45], [y, y], color=GRID, lw=1.3, ls=':')
        ax.text(5.65, y, what, color=color, fontsize=12.5, fontweight='bold', ha='left', va='center')
        ax.text(7.25, y, note, color=MUTED, fontsize=11.5, ha='left', va='center')
    rounded(ax, 0.12, 0.12, 9.76, 0.76, GRID, lw=1.3)
    ax.text(0.25, 0.5, '+ module, lab or figure title, and the checksum', color=FG, fontsize=12.5, ha='left', va='center')
    ax.text(5.65, 0.5, 'Add', color=FG, fontsize=12.5, fontweight='bold', ha='left', va='center')
    ax.text(7.25, 0.5, 'when you cite one part', color=MUTED, fontsize=11.5, ha='left', va='center')
    _save(fig, 'lib-citation-anatomy', 'The parts of the course citation',
          'The course citation taken apart, one piece to a line. '
          + ' '.join(f'"{piece}" is the {what.lower()}: {note}.' for piece, what, note, _ in PIECES)
          + ' When you cite one part of the course, add the module, lab or figure title and the package checksum.')


# ---------------------------------------------------------------- glossary.md
def glossary_terms(*terms):
    text = (DOCS / 'glossary.md').read_text()
    for term in terms:
        assert f'- **{term}.**' in text, term


def glossary_calibration():
    """Blank, calibration, sensitivity, critical value and detection limit on one synthetic calibration."""
    glossary_terms('Blank', 'Calibration', 'Sensitivity', 'Critical value', 'Detection limit')
    rng = np.random.default_rng(11)
    sigma0, slope = 0.20, 0.10                      # nA and nA per ppb: the values of the exercise in Module 11
    critical, limit = 1.645 * sigma0, 3.29 * sigma0 / slope
    blanks = rng.normal(0, sigma0, 20)
    levels = np.repeat([5.0, 10.0, 15.0, 20.0], 3)
    readings = slope * levels + rng.normal(0, sigma0, levels.size)
    fit = np.polyfit(np.r_[np.zeros(20), levels], np.r_[blanks, readings], 1)
    fig, ax = figure(size=(10, 5.3))
    ax.set_title('A calibration, labelled', pad=10)
    x = np.linspace(-1.5, 22, 50)
    ax.plot(x, np.polyval(fit, x), color=TEAL, lw=2.4, zorder=2)
    ax.plot(rng.uniform(-0.8, 0.8, 20), blanks, 'o', ms=6.5, color=MUTED, alpha=0.9, zorder=3)
    ax.plot(levels, readings, 'o', ms=8, color=FG, zorder=4)
    ax.axhline(critical, color=ORANGE, lw=1.6, ls=DASH, zorder=1)
    ax.plot([limit, limit], [-0.75, slope * limit], color=PURPLE, lw=1.6, ls=DASH, zorder=1)
    ax.plot(limit, slope * limit, 'D', ms=8, color=PURPLE, zorder=5)
    ax.text(21.8, critical + 0.1, 'critical value: report “detected” above it', color=ORANGE, fontsize=12, ha='right', va='bottom')
    ax.annotate('detection limit:\ndetected 95 % of the time', xy=(limit, -0.52), xytext=(9.3, -0.42), color=PURPLE,
                fontsize=12, va='center', arrowprops=dict(arrowstyle='-|>', color=PURPLE, lw=1.5))
    ax.annotate('blank readings:\nno analyte; their scatter\nsets the two limits', xy=(-0.9, 0.3), xytext=(-1.2, 1.55),
                color=MUTED, fontsize=12, va='center', arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.5))
    ax.annotate('calibration: reading\nagainst reference value', xy=(17.2, np.polyval(fit, 17.2)), xytext=(10.2, 2.2),
                color=TEAL, fontsize=12, va='center', arrowprops=dict(arrowstyle='-|>', color=TEAL, lw=1.5))
    x1, x2 = 13.0, 16.0
    y1, y2 = np.polyval(fit, x1), np.polyval(fit, x2)
    ax.plot([x1, x2, x2], [y1, y1, y2], color=BLUE, lw=1.8)
    ax.text(x2 + 0.3, (y1 + y2) / 2 - 0.02, 'sensitivity:\nthe slope', color=BLUE, fontsize=12, ha='left', va='center')
    ax.set(xlim=(-1.6, 22), ylim=(-0.75, 2.75), xlabel='reference value (ppb)', ylabel='net reading (nA)')
    ax.grid(alpha=0.35)
    print(f'   calibration: critical value {critical:.2f} nA, detection limit {limit:.1f} ppb')
    assert (round(critical, 2), round(limit, 1)) == (0.33, 6.6)                      # the caption quotes these
    _save(fig, 'glossary-calibration', 'A calibration with five glossary terms marked',
          'Synthetic data. Net reading in nanoamperes against reference value in parts per billion. Twenty blank '
          'readings scatter about zero with a standard deviation of 0.20 nanoamperes; twelve readings at 5, 10, 15 and 20 '
          'parts per billion lie along the fitted calibration line, whose slope, the sensitivity, is 0.10 nanoamperes '
          f'per part per billion. A dashed horizontal line marks the critical value at {critical:.2f} nanoamperes, 1.645 '
          f'blank standard deviations. A dashed vertical line marks the detection limit at {limit:.1f} parts per billion, '
          'where the mean reading is 3.29 blank standard deviations.')


def glossary_step_response():
    """Baseline, drift, response time and recovery on two synthetic step responses."""
    glossary_terms('Baseline', 'Drift', 'Response time', 'Recovery', 'Analyte')
    rng = np.random.default_rng(3)
    tau, rise, base, slope = 10.0, 20.0, 40.0, 0.04              # s, nA, nA, nA per s
    t = np.arange(-25, 110, 0.25)
    on = (t >= 0) & (t < 60)
    step = np.where(t < 0, 0, np.where(on, 1 - np.exp(-t / tau), (1 - np.exp(-60 / tau)) * np.exp(-(t - 60) / tau)))
    line = base + slope * (t + 25)
    signal = line + rise * step + rng.normal(0, 0.25, t.size)
    t90 = tau * np.log(10)
    fig, (a, b) = figure(1, 2, size=(10, 4.9), gridspec_kw={'width_ratios': [1.75, 1]})
    a.set_title('One step of analyte', pad=10)
    a.axvspan(0, 60, color=GRID, alpha=0.28, lw=0)
    a.text(30, 66.3, 'analyte present', color=MUTED, fontsize=12, ha='center', va='center')
    a.plot(t, signal, color=TEAL, lw=1.8)
    a.plot(t, line, color=ORANGE, lw=1.8, ls=DASH)
    level = base + slope * (t90 + 25) + 0.9 * rise
    a.plot([0, t90], [level, level], color=PURPLE, lw=1.4, ls=':')
    a.plot([t90, t90], [36.5, level], color=PURPLE, lw=1.4, ls=':')
    a.plot(t90, level, 'o', ms=7, color=PURPLE)
    a.text(t90 + 2.5, 50.5, 'response time $t_{90}$:\n90 % of the\nfinal value', color=PURPLE, fontsize=11.5, ha='left',
           va='center', linespacing=1.3)
    a.annotate('baseline:\nthe signal\nwith no\nanalyte', xy=(-14, base + slope * 11 + 0.3), xytext=(-23.6, 52.5),
               color=ORANGE, fontsize=12, va='center', linespacing=1.3, arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.5))
    a.annotate('drift: the baseline\nchanges slowly', xy=(92, base + slope * 117 - 0.3), xytext=(66, 39.3), color=ORANGE,
               fontsize=12, va='center', arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.5))
    a.set(xlim=(-25, 110), ylim=(36.5, 68), xlabel='time (s)', ylabel='signal (nA)')
    a.grid(alpha=0.35)
    recovery = 0.80
    tb = np.arange(-10, 61, 0.25)
    up = np.where(tb < 0, 0, 1 - np.exp(-tb / tau))
    b.set_title('The same step, two paths', pad=10)
    b.plot(tb, rise * up, color=TEAL, lw=2.2)
    b.plot(tb, recovery * rise * up, color=BLUE, lw=2.2)
    b.text(59, rise + 1.2, 'on bypass', color=TEAL, fontsize=12, ha='right', va='bottom')
    b.text(59, recovery * rise - 1.3, 'through a dryer', color=BLUE, fontsize=12, ha='right', va='top')
    b.text(25, 6.5, f'recovery = {recovery:.2f}:\nthe lower response\nover the upper', color=FG, fontsize=12, ha='center', va='center')
    b.set(xlim=(-10, 61), ylim=(-1.5, 26), xlabel='time (s)', ylabel='response above baseline (nA)')
    b.grid(alpha=0.35)
    print(f'   step response: t90 {t90:.0f} s')
    assert round(t90) == 23                                                          # the caption quotes this
    _save(fig, 'glossary-step-response', 'A step response with four glossary terms marked',
          'Synthetic data in two panels. Left: a signal sits on a baseline near 40 nanoamperes that drifts upward by 0.04 '
          'nanoamperes per second, shown as a dashed line. While the analyte is present, from 0 to 60 seconds, the signal '
          f'rises by 20 nanoamperes with a time constant of 10 seconds, reaching 90 percent of its final value at {t90:.0f} '
          'seconds, the response time; it then returns to the drifted baseline. Right: the same step measured on bypass '
          'and through a dryer, where it reaches 80 percent of the bypass response: a recovery of 0.80.')


def glossary_plume():
    """Plume, whiff and intermittency on a synthetic snapshot and a synthetic record."""
    glossary_terms('Plume', 'Whiff', 'Intermittency')
    rng = np.random.default_rng(29)
    px, py = strands(rng, n=3600, count=4)
    fig, (a, b) = figure(1, 2, size=(10, 4.6), gridspec_kw={'width_ratios': [1, 1.25]})
    a.set_title('A plume from above', pad=10)
    a.scatter(0.06 + 0.9 * px, py, s=5, color=TEAL, alpha=0.35, lw=0)
    xx = np.linspace(0, 1, 30)
    for sign in (1, -1):
        a.plot(0.06 + 0.9 * xx, 0.5 + sign * (0.02 + 0.33 * xx), color=MUTED, lw=1.5, ls=DASH)
    a.plot(0.06, 0.5, 'o', ms=9, color=FG)
    a.text(0.035, 0.38, 'source', color=FG, fontsize=12, ha='left', va='center')
    a.annotate('', xy=(0.45, 0.955), xytext=(0.12, 0.955), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.6))
    a.text(0.48, 0.955, 'wind', color=MUTED, fontsize=12, ha='left', va='center')
    a.text(0.03, 0.115, 'plume: filaments at one instant,', color=TEAL, fontsize=12, ha='left', va='center')
    a.text(0.03, 0.04, 'a cone (dashed) only on average', color=MUTED, fontsize=12, ha='left', va='center')
    a.plot(0.7, 0.5, 's', ms=9, mfc=BG, mec=ORANGE, mew=2.2)
    a.text(0.74, 0.5, 'sensor', color=ORANGE, fontsize=12, ha='left', va='center')
    a.set(xlim=(0, 1), ylim=(0, 1))
    a.set_xticks([])
    a.set_yticks([])
    t, trace = whiff_trace(rng, seconds=20, rate=0.7)
    threshold = 0.2
    above = trace > threshold
    gamma = above.mean()
    b.set_title('What the sensor records', pad=10)
    b.fill_between(t, threshold, trace, where=above, color=ORANGE, alpha=0.35, lw=0)
    b.plot(t, trace, color=ORANGE, lw=1.7)
    b.axhline(threshold, color=MUTED, lw=1.4, ls=DASH)
    peak = int(np.argmax(trace))
    b.annotate('whiff: one brief\nexcursion above\nthreshold', xy=(t[peak], trace[peak] * 0.8),
               xytext=(t[peak] + (2.2 if t[peak] < 12 else -6.8), trace.max() * 1.12), color=ORANGE, fontsize=12, va='center',
               arrowprops=dict(arrowstyle='-|>', color=ORANGE, lw=1.5))
    b.set(xlim=(0, 20), ylim=(-0.05, trace.max() * 1.62), xlabel='time (s)', ylabel='concentration (arbitrary units)')
    b.text(0.4, trace.max() * 1.48, f'intermittency = {gamma:.2f}: the fraction of time\nabove the threshold (dashed)',
           color=FG, fontsize=12, ha='left', va='center', linespacing=1.3)
    b.grid(alpha=0.35)
    whiffs = int((np.diff(above.astype(int)) == 1).sum())
    print(f'   plume: intermittency {gamma:.2f}, {whiffs} whiffs in 20 s')
    assert (round(gamma, 2), whiffs) == (0.35, 9)                                   # the caption quotes these
    _save(fig, 'glossary-plume', 'A plume and the record of a sensor inside it, with three glossary terms marked',
          'Synthetic data in two panels. Left: seen from above, vapour leaves a source and is carried downwind as thin '
          'wandering filaments; dashed lines mark the cone the filaments fill only on average, and a square marks a '
          f'sensor. Right: the concentration at the sensor over 20 seconds is a run of {whiffs} whiffs, brief excursions '
          f'above a dashed threshold, separated by stretches of no signal; the record is above threshold {gamma:.0%} of '
          f'the time, an intermittency of {gamma:.2f}.')
    return gamma, whiffs


# ---------------------------------------------------------------- "Did you know?" spots
def fact_receptor_genes():
    """Intact olfactory receptor genes. Niimura, Matsui & Touhara 2014, doi 10.1101/gr.169532.113."""
    fig, ax = spot(axes=True)
    rows = [('person', 396, 396, '396', PINK), ('dog', 800, 800, 'about 800', BLUE),
            ('mouse, rat', 1000, 1200, '1,000–1,200', ORANGE), ('elephant', 1948, 1948, '1,948', TEAL)]
    for y, (name, low, high, label, color) in enumerate(rows):
        ax.barh(y, low, height=0.62, color=color)
        if high > low:
            ax.barh(y, high - low, left=low, height=0.62, color=color, alpha=0.45)
        ax.text(high + 60, y, label, color=color, fontsize=12.5, va='center', ha='left', fontweight='bold')
    ax.set_yticks(range(4))
    ax.set_yticklabels([r[0] for r in rows], fontsize=12.5, color=FG)
    ax.set(xlim=(0, 3050), ylim=(-0.55, 3.55))
    ax.set_xticks([])
    ax.spines['bottom'].set_visible(False)
    ax.tick_params(axis='y', length=0)
    ax.set_xlabel('intact smell-receptor genes', fontsize=12)
    save_spot(fig, 'fact-receptor-gene-counts', 'Intact olfactory receptor genes in four kinds of mammal',
              'Horizontal bars: African elephant 1,948 intact olfactory receptor genes; mouse and rat 1,000 to 1,200; '
              'dog about 800; person 396.')


def fact_gas_odorant():
    """Odorised gas must be detectable at one-fifth of the lower explosive limit. 49 CFR 192.625(a)."""
    fig, ax = spot()
    for k in range(5):
        ax.add_patch(plt.Rectangle((0.35 + k * 1.06, 1.55), 0.98, 0.8, facecolor=TEAL if k == 0 else BG,
                                   edgecolor=TEAL if k == 0 else GRID, linewidth=1.5))
    ax.plot([1.37, 1.37], [1.3, 2.95], color=TEAL, lw=2.4)
    ax.text(1.5, 3.3, 'smell needed\nby here', color=TEAL, fontsize=12.5, ha='center', va='center', linespacing=1.2)
    ax.plot([5.61, 5.61], [0.95, 2.6], color=RED, lw=2.4)
    ax.text(4.6, 0.55, 'can ignite from here', color=RED, fontsize=12.5, ha='center', va='center')
    ax.text(0.35, 1.12, 'gas in air', color=MUTED, fontsize=12, ha='left', va='center')
    ax.text(0.86, 1.95, '1/5', color=BG, fontsize=13, fontweight='bold', ha='center', va='center')
    save_spot(fig, 'fact-gas-odorant-fifth', 'Odorised gas must be smelt at one-fifth of the lower explosive limit',
              'A bar of gas concentration in air divided into five equal parts up to the lower explosive limit, where the '
              'gas can ignite. A line at the end of the first part marks one-fifth of that limit, by which a person must '
              'be able to smell the gas.')


def fact_how_many_smells():
    """A trillion smells, and the reanalysis. Bushdid et al. 2014; Gerkin & Castro 2015."""
    fig, ax = spot()
    ax.text(3.0, 3.45, '2014: “at least a trillion”', color=TEAL, fontsize=13, ha='center', va='center')
    ax.annotate('', xy=(0.25, 2.0), xytext=(5.75, 2.0), arrowprops=dict(arrowstyle='<|-|>', color=ORANGE, lw=2.4,
                                                                         mutation_scale=18))
    ax.plot([3.0, 3.0], [2.0, 3.05], color=TEAL, lw=2.0)
    ax.plot(3.0, 2.0, 'o', ms=11, color=TEAL)
    ax.text(0.8, 2.48, 'fewer?', color=ORANGE, fontsize=12.5, ha='center', va='center')
    ax.text(5.2, 2.48, 'more?', color=ORANGE, fontsize=12.5, ha='center', va='center')
    ax.text(3.0, 1.2, '2015: same data,', color=ORANGE, fontsize=13, ha='center', va='center')
    ax.text(3.0, 0.6, 'almost any number', color=ORANGE, fontsize=13, ha='center', va='center')
    save_spot(fig, 'fact-how-many-smells', 'How many smells can people tell apart? The estimate is not settled',
              'A point on an unmarked number line stands for the 2014 estimate of at least a trillion smells. A '
              'two-headed arrow through it, labelled fewer and more, stands for the 2015 reanalysis: the same data could '
              'give almost any number.')


def fact_androstenone():
    """One molecule, three reports. Keller et al. 2007, doi 10.1038/nature06162."""
    fig, ax = spot()
    ax.add_patch(Circle((0.95, 2.0), 0.42, facecolor=PINK, edgecolor=PINK))
    ax.set_aspect('equal')
    ax.text(0.95, 1.15, 'one', color=PINK, fontsize=12.5, ha='center', va='center')
    ax.text(0.95, 0.72, 'molecule', color=PINK, fontsize=12.5, ha='center', va='center')
    for y, label, color in ((3.3, '“sweaty, urinous”', RED), (2.0, '“sweet, floral”', GREEN), (0.7, 'no smell at all', MUTED)):
        ax.annotate('', xy=(2.75, y), xytext=(1.55, 2.0 + (y - 2.0) * 0.25),
                    arrowprops=dict(arrowstyle='-|>', color=color, lw=2.0, mutation_scale=15))
        ax.text(2.95, y, label, color=color, fontsize=13, ha='left', va='center')
    save_spot(fig, 'fact-androstenone', 'One molecule, three reports',
              'A single dot, one molecule, with three arrows to three reports of its smell: sweaty and urinous; sweet '
              'and floral; no smell at all.')


def fact_smell_loss():
    """Self-reported fall in the sense of smell. Parma et al. 2020, doi 10.1093/chemse/bjaa041."""
    fig, ax = spot()
    ax.text(3.0, 3.25, '−79.7', color=PINK, fontsize=38, fontweight='bold', ha='center', va='center')
    ax.text(3.0, 2.3, 'points: mean reported fall', color=FG, fontsize=12.5, ha='center', va='center')
    ax.add_patch(plt.Rectangle((0.5, 1.15), 5.0, 0.55, facecolor=BG, edgecolor=GRID, linewidth=1.5))
    ax.add_patch(plt.Rectangle((0.5, 1.15), 5.0 * 0.797, 0.55, facecolor=PINK, edgecolor=PINK, linewidth=1.5))
    ax.text(0.5, 0.62, '0', color=MUTED, fontsize=12, ha='center', va='center')
    ax.text(5.5, 0.62, '100', color=MUTED, fontsize=12, ha='center', va='center')
    ax.text(3.0, 0.62, '100-point scale', color=MUTED, fontsize=12, ha='center', va='center')
    save_spot(fig, 'fact-smell-loss-survey', 'A mean reported fall of 79.7 points in the sense of smell',
              'The number minus 79.7 above a bar that fills 79.7 percent of a 100-point scale: the mean fall in the sense '
              'of smell reported by 4,039 people with COVID-19 in a 2020 survey.')


GROUPS = {
    'index': [timeline],
    'fundamentals': [fundamentals_map],
    'systems': [evidence_chain],
    'data': [drift_batches, reproducible_record],
    'olfaction': [combinatorial_code, claim_and_check, plume_four_views, small_searchers, ratings_in_numbers,
                  readings_by_year],
    'citing': [citation_anatomy],
    'glossary': [glossary_calibration, glossary_step_response, glossary_plume],
    'facts': [fact_receptor_genes, fact_gas_odorant, fact_how_many_smells, fact_androstenone, fact_smell_loss],
}

if __name__ == '__main__':
    wanted = sys.argv[1:] or list(GROUPS)
    for name in wanted:
        for draw in GROUPS[name]:
            draw()
