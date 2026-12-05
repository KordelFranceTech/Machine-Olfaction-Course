"""Figures for Module 12 (breath sensing and clinical evidence), Module 13 (arrays and selectivity) and
build stage B8 (four-element array).

The Module 12 study and the Module 13 examples are invented for teaching. The exhaled nitric oxide figure
plots published values, named in its description. The B8 figures are drawn from the synthetic datasets
written by tools/datasets/b8.py and double as a reference solution for that stage. None of it is a
measurement of any device.
"""
import csv
import sys
from math import erf, sqrt
from pathlib import Path
import numpy as np
from style import figure, save, DATA, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED, Rectangle

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'datasets'))
import b8 as array_model  # noqa: E402  (design values of the four-element array)

BUILD = DATA / 'build'
phi = np.vectorize(lambda x: 0.5 * (1 + erf(x / sqrt(2))))       # standard normal distribution function


# ====================================================================== Module 12: one synthetic study
REPORTED = dict(tp=90, fn=10, fp=5, tn=95)        # the 200 runs the invented study analysed
EXCLUDED = dict(fn=20, fp=20)                     # runs called defective after the reference result was known
SENS = REPORTED['tp'] / (REPORTED['tp'] + REPORTED['fn'])
SPEC = REPORTED['tn'] / (REPORTED['tn'] + REPORTED['fp'])


def predictive_values(sens, spec, prevalence):
    tp, fn = sens * prevalence, (1 - sens) * prevalence
    fp, tn = (1 - spec) * (1 - prevalence), spec * (1 - prevalence)
    return tp / (tp + fp), tn / (tn + fn)


def wilson(k, n, z=1.96):
    p = k / n
    centre = (p + z * z / (2 * n)) / (1 + z * z / n)
    half = z * sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / (1 + z * z / n)
    return centre - half, centre + half


def study_numbers():
    """Every number quoted in Module 12 about the invented study, recomputed."""
    assert (SENS, SPEC) == (0.90, 0.95)
    ppv_clinic, _ = predictive_values(SENS, SPEC, 0.5)
    ppv_screen, npv_screen = predictive_values(SENS, SPEC, 0.01)
    assert abs(ppv_clinic - 0.947) < 5e-4 and abs(ppv_screen - 0.154) < 5e-4 and abs(npv_screen - 0.9989) < 5e-5
    screen = dict(tp=90, fn=10, fp=495, tn=9405)                      # per 10,000 people at 1 % prevalence
    assert screen['tp'] / (screen['tp'] + screen['fp']) == 90 / 585
    enrolled = dict(tp=90, fn=10 + EXCLUDED['fn'], fp=5 + EXCLUDED['fp'], tn=95)
    n_all = sum(enrolled.values())
    sens_all = enrolled['tp'] / (enrolled['tp'] + enrolled['fn'])
    spec_all = enrolled['tn'] / (enrolled['tn'] + enrolled['fp'])
    acc_reported = (REPORTED['tp'] + REPORTED['tn']) / sum(REPORTED.values())
    acc_all = (enrolled['tp'] + enrolled['tn']) / n_all
    ppv_all, _ = predictive_values(sens_all, spec_all, 0.01)
    assert n_all == 240 and abs(sens_all - 0.75) < 1e-9 and abs(spec_all - 0.792) < 5e-4
    assert abs(acc_reported - 0.925) < 1e-9 and abs(acc_all - 0.771) < 5e-4 and abs(ppv_all - 0.035) < 5e-4
    lo, hi = wilson(90, 100)
    assert abs(lo - 0.826) < 5e-4 and abs(hi - 0.945) < 5e-4
    print(f'study: PPV clinic {ppv_clinic:.3f}, PPV screening {ppv_screen:.3f}, NPV screening {npv_screen:.4f}')
    print(f'study with exclusions restored: sens {sens_all:.3f}, spec {spec_all:.3f}, accuracy {acc_all:.3f} '
          f'(reported {acc_reported:.3f}), PPV at 1 % {ppv_all:.3f}; Wilson 90/100: {lo:.3f} to {hi:.3f}')
    return screen, enrolled


def breath_numbers():
    """Numbers quoted in Module 12 about exhaled breath and about the size of a nitric oxide signal."""
    from math import exp, log

    def p_sat(t_c):                                                   # kPa, Magnus formula for water
        return 0.61094 * exp(17.625 * t_c / (t_c + 243.04))

    def dew_point(p_kpa):
        a = log(p_kpa / 0.61094)
        return 243.04 * a / (17.625 - a)

    low, high = 0.42 * p_sat(31.0), 0.91 * p_sat(35.0)               # the range of Mansour et al. 2020
    assert abs(100 * low / 101.325 - 1.9) < 0.1 and abs(100 * high / 101.325 - 5.0) < 0.1     # 2 to 5 % by volume
    assert abs(dew_point(high) - 33.3) < 0.2
    assert abs(0.05 / 25e-9 - 2e6) < 1                                # water against a 25 ppb target
    assert abs(5 * 1.3 - 6.5) < 1e-9                                  # a 5-point fall in oxygen, stage B3 slope
    i_o2 = 27.0                                                       # microamp in air, stage B3
    i_25, i_3 = i_o2 * 25e-9 / 0.21 * 1e6, i_o2 * 3e-9 / 0.21 * 1e6   # picoamp, if NO behaved as O2 does
    assert abs(25e-9 / 0.21 - 1.2e-7) < 1e-8 and abs(i_25 - 3.2) < 0.05 and abs(i_3 - 0.39) < 0.01
    assert abs(i_o2 * 1e6 / i_25 - 8.4e6) < 1e5
    # check-yourself answers
    assert abs(predictive_values(0.90, 0.95, 0.20)[0] - 0.818) < 5e-4
    assert abs(25 + 1.645 * 4 - 31.6) < 0.05 and abs(50 - 1.645 * 4 - 43.4) < 0.05
    assert 0.90 * 120 == 108 and abs(108 / 150 - 0.72) < 1e-9
    print(f'breath: water {100 * low / 101.325:.1f} to {100 * high / 101.325:.1f} % by volume, dew point at the top '
          f'{dew_point(high):.1f} C; nitric oxide at 25 ppb would give {i_25:.1f} pA, 3 ppb {i_3:.2f} pA')


def evidence_panel(ax, title, counts, footer):
    ax.set(xlim=(0, 10), ylim=(0, 7.4)); ax.axis('off'); ax.set_title(title, pad=8)
    ax.text(4.25, 6.75, 'test positive', ha='center', fontsize=11.5, color=MUTED)
    ax.text(7.75, 6.75, 'test negative', ha='center', fontsize=11.5, color=MUTED)
    ax.text(2.35, 5.65, 'condition\npresent', ha='right', va='center', fontsize=11.5, color=MUTED)
    ax.text(2.35, 4.05, 'condition\nabsent', ha='right', va='center', fontsize=11.5, color=MUTED)
    cells = [('tp', 2.6, 4.95, TEAL, 'true positive'), ('fn', 6.1, 4.95, ORANGE, 'missed'),
             ('fp', 2.6, 3.35, RED, 'false positive'), ('tn', 6.1, 3.35, MUTED, 'true negative')]
    for key, x, y, color, label in cells:
        ax.add_patch(Rectangle((x, y), 3.3, 1.4, facecolor=BG, edgecolor=color, lw=1.8))
        ax.text(x + 1.65, y + 0.88, f'{counts[key]:,}', ha='center', va='center', fontsize=17, color=color,
                fontweight='bold')
        ax.text(x + 1.65, y + 0.33, label, ha='center', va='center', fontsize=10.5, color=color)
    positives = counts['tp'] + counts['fp']
    share = counts['tp'] / positives
    ax.text(0.6, 2.55, f'The {positives:,} people who tested positive', fontsize=11.5, color=FG, ha='left')
    ax.add_patch(Rectangle((0.6, 1.55), 8.8 * share, 0.7, facecolor=TEAL, edgecolor='none'))
    ax.add_patch(Rectangle((0.6 + 8.8 * share, 1.55), 8.8 * (1 - share), 0.7, facecolor=RED, edgecolor='none'))
    ax.text(5.0, 0.75, footer, ha='center', va='center', fontsize=12.5, color=FG)


def m12_evidence_tables():
    screen, _ = study_numbers()
    fig, (ax, bx) = figure(1, 2, size=(10.8, 5.4))
    evidence_panel(ax, 'In the study: 1 person in 2 has it', REPORTED,
                   f'{REPORTED["tp"]} true, {REPORTED["fp"]} false: a positive is right 94.7 % of the time')
    evidence_panel(bx, 'Screening: 1 person in 100 has it', screen,
                   f'{screen["tp"]} true, {screen["fp"]} false: a positive is right 15.4 % of the time')
    save(fig, 'm12-evidence-tables', 'The same test at two prevalences',
         'Two two-by-two tables for an invented test with 90 percent sensitivity and 95 percent specificity. '
         'Left, a study of 200 people of whom 100 have the condition: 90 true positives, 10 missed, 5 false '
         'positives, 95 true negatives; of the 95 positives, 94.7 percent are true. Right, 10,000 people of '
         'whom 100 have the condition: 90 true positives, 10 missed, 495 false positives, 9,405 true negatives; '
         'of the 585 positives, only 15.4 percent are true. A bar under each table shows the positives split '
         'into true and false.')


# ---------------------------------------------------------------- exhaled nitric oxide: cut points and resolution
FENO_CUTS = (25.0, 50.0)                 # ppb, adults: Dweik et al. 2011
FENO_HEALTHY = (7.8, 17.9, 41.1)         # ppb: reference range and geometric mean, Travers et al. 2007
FENO_UPPER = (24.0, 54.0)                # ppb: upper limits by age and height, Olin et al. 2007


def wrong_band(x, u):
    """Probability that a reading with standard uncertainty u falls in a different band from the true value x."""
    below, above = phi((FENO_CUTS[0] - x) / u), 1 - phi((FENO_CUTS[1] - x) / u)
    middle = 1 - below - above
    return np.where(x < FENO_CUTS[0], 1 - below, np.where(x < FENO_CUTS[1], 1 - middle, 1 - above))


def m12_feno_resolution():
    z = 1.645                                                    # one-sided 95 %
    safe = {u: (FENO_CUTS[0] + z * u, FENO_CUTS[1] - z * u) for u in (2.0, 5.0, 10.0)}
    assert abs(safe[5.0][0] - 33.2) < 0.05 and abs(safe[5.0][1] - 41.8) < 0.05
    assert abs(safe[2.0][0] - 28.3) < 0.05 and abs(safe[2.0][1] - 46.7) < 0.05
    assert safe[10.0][0] > safe[10.0][1]                         # no intermediate value is safe at 10 ppb
    assert abs(5.0 / z - 3.04) < 0.01                            # 5 ppb from a cut point needs u of 3 ppb
    assert abs((FENO_CUTS[0] - FENO_HEALTHY[1]) / z - 4.3) < 0.05   # the healthy mean needs u below 4.3 ppb
    fig, (ax, bx) = figure(2, 1, size=(10.5, 6.3), sharex=True, gridspec_kw={'height_ratios': [1, 1.35]})
    for lo, hi, color, label in [(0, 25, TEAL, 'low'), (25, 50, ORANGE, 'intermediate'), (50, 75, RED, 'high')]:
        for axis in (ax, bx):
            axis.axvspan(lo, hi, color=color, alpha=0.10, lw=0)
        ax.text((lo + hi) / 2, 3.45, label, color=color, ha='center', va='center', fontsize=12.5, fontweight='bold')
    for cut in FENO_CUTS:
        for axis in (ax, bx):
            axis.axvline(cut, color=MUTED, lw=1.3, ls=(0, (5, 3)))
    ax.plot(FENO_HEALTHY[::2], [2.3, 2.3], color=FG, lw=5, solid_capstyle='butt')
    ax.plot(FENO_HEALTHY[1], 2.3, 'o', color=TEAL, ms=11, mec=BG, mew=1.5, zorder=5)
    ax.text(FENO_HEALTHY[2] + 1.2, 2.3, 'healthy adults: 7.8 to 41.1 ppb,\ngeometric mean 17.9 (Travers 2007)',
            color=FG, fontsize=10.5, va='center', ha='left')
    ax.plot(FENO_UPPER, [0.9, 0.9], color=PURPLE, lw=5, solid_capstyle='butt')
    ax.text(FENO_UPPER[1] + 1.2, 0.9, 'upper limit of normal,\nby age and height (Olin 2007)', color=PURPLE,
            fontsize=10.5, va='center', ha='left')
    ax.set(ylim=(0.1, 4.1), yticks=[], title='Exhaled nitric oxide: the clinical cut points (Dweik 2011) and who sits near them')
    x = np.linspace(0, 75, 601)
    for u, color in [(2.0, TEAL), (5.0, BLUE), (10.0, ORANGE)]:
        bx.plot(x, 100 * wrong_band(x, u), color=color, label=f'u = {u:.0f} ppb')
    bx.axhline(5, color=MUTED, lw=1.2, ls=(0, (2, 3)))
    bx.text(74.3, 6.6, '5 %', color=MUTED, fontsize=10.5, ha='right')
    bx.annotate('at u = 10 ppb no\nintermediate value\nis safe', xy=(37.5, 100 * float(wrong_band(np.array([37.5]), 10.0)[0])),
                xytext=(37.5, 41), ha='center', color=ORANGE, fontsize=10.5,
                arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.2))
    bx.set(xlim=(0, 75), ylim=(0, 62), xlabel='true exhaled nitric oxide (ppb)',
           ylabel='readings placed in\nthe wrong band (%)',
           title='A sensor with standard uncertainty u blurs each cut point')
    bx.grid(True, axis='y', alpha=0.35); bx.legend(loc='upper right', fontsize=10.5)
    save(fig, 'm12-feno-resolution', 'Exhaled nitric oxide cut points against sensor uncertainty',
         'Two panels on one axis from 0 to 75 parts per billion. Top: published values. The adult cut points of '
         '25 and 50 parts per billion (Dweik and colleagues 2011) divide the axis into low, intermediate and '
         'high. Healthy adults span 7.8 to 41.1 with a geometric mean of 17.9 (Travers and colleagues 2007); '
         'the upper limit of normal runs from 24 to 54 depending on age and height (Olin and colleagues 2007). '
         'Bottom: a calculation. For sensors with standard uncertainty 2, 5 and 10 parts per billion, the '
         'percentage of readings that fall in a different band from the true value peaks at 50 percent on each '
         'cut point and widens with the uncertainty; at 10 parts per billion it never falls below 5 percent '
         'anywhere in the intermediate band.')


# ---------------------------------------------------------------- exclusions and a self-chosen threshold
def threshold_optimism(mu, sizes, repeats=4000, seed=12):
    """Mean apparent accuracy when the cut-off is chosen on the study's own runs, and the mean accuracy that
    cut-off has on new runs. Scores: N(0,1) without the condition, N(mu,1) with it, n runs in each group."""
    rng = np.random.default_rng(seed)
    apparent, fresh = [], []
    for n in sizes:
        scores = np.concatenate([rng.standard_normal((repeats, n)), mu + rng.standard_normal((repeats, n))], axis=1)
        labels = np.concatenate([np.zeros((repeats, n)), np.ones((repeats, n))], axis=1)
        order = np.argsort(scores, axis=1)
        s = np.take_along_axis(scores, order, axis=1)
        lab = np.take_along_axis(labels, order, axis=1)
        cases_below = np.concatenate([np.zeros((repeats, 1)), np.cumsum(lab, axis=1)], axis=1)
        controls_below = np.concatenate([np.zeros((repeats, 1)), np.cumsum(1 - lab, axis=1)], axis=1)
        correct = (n - cases_below) + controls_below                 # call positive everything above position k
        k = correct.argmax(axis=1)
        padded = np.concatenate([s[:, :1] - 1, s, s[:, -1:] + 1], axis=1)
        cut = 0.5 * (padded[np.arange(repeats), k] + padded[np.arange(repeats), k + 1])
        apparent.append(correct.max(axis=1).mean() / (2 * n))
        fresh.append((0.5 * (phi(mu - cut) + phi(cut))).mean())
    return np.array(apparent), np.array(fresh)


def m12_exclusion_and_threshold():
    _, enrolled = study_numbers()
    n_all = sum(enrolled.values()); errors = enrolled['fn'] + enrolled['fp']; correct = n_all - errors
    assert (n_all, errors, correct) == (240, 55, 185)
    fig, (ax, bx) = figure(1, 2, size=(10.8, 5.0))
    k = np.arange(0, errors + 1)
    selective = 100 * correct / (n_all - k)
    blind = 100 * correct / n_all * np.ones_like(k, float)
    sd = np.sqrt(k * (errors / n_all) * (correct / n_all) * (n_all - k) / (n_all - 1)) / np.maximum(n_all - k, 1)
    ax.fill_between(k, blind - 196 * sd, blind + 196 * sd, color=MUTED, alpha=0.22, lw=0)
    ax.plot(k, blind, color=MUTED, label='rule fixed in advance, applied blind')
    ax.plot(k, selective, color=RED, label='runs dropped after seeing the result')
    ax.plot(40, 100 * correct / (n_all - 40), 'o', color=FG, ms=9, zorder=5)
    ax.annotate('the study: 40 dropped,\n77.1 % becomes 92.5 %', xy=(40, 92.5), xytext=(13, 96.5), color=FG, fontsize=10.5,
                va='center', arrowprops=dict(arrowstyle='-', color=FG, lw=1.1))
    assert abs(selective[40] - 92.5) < 1e-9 and abs(blind[0] - 77.1) < 0.05 and selective[-1] == 100
    ax.set(xlabel='runs excluded as "defective", of 240', ylabel='reported accuracy (%)', xlim=(0, 55), ylim=(68, 101),
           title='Excluding runs after unblinding')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower right', fontsize=10.5)

    sizes = np.array([10, 15, 20, 30, 40, 60, 80, 120, 180, 240])
    mu = 1.484
    assert abs(float(phi(mu / 2)) - 0.771) < 5e-4
    app, new = threshold_optimism(mu, sizes)
    app0, new0 = threshold_optimism(0.0, sizes, seed=13)
    at = {int(n): (a, f, a0) for n, a, f, a0 in zip(sizes, app, new, app0)}
    print('cut-off chosen on own data, mean apparent / on new runs / useless sensor apparent:',
          {n: tuple(round(100 * v, 1) for v in vals) for n, vals in at.items()})
    assert abs(at[120][0] - 0.786) < 0.004 and abs(at[120][1] - 0.765) < 0.004   # 79 % reported, 76.5 % real
    assert abs(at[20][0] - 0.815) < 0.004 and abs(at[20][1] - 0.755) < 0.004     # a pilot of 20 per group
    assert abs(at[20][2] - 0.587) < 0.004 and np.allclose(new0, 0.5)             # a sensor with no information
    bx.semilogx(sizes, 100 * app, 'o-', color=RED, ms=6, label='reported, cut-off chosen on these runs')
    bx.semilogx(sizes, 100 * new, 's-', color=TEAL, ms=6, label='the same cut-off on new runs')
    bx.semilogx(sizes, 100 * app0, 'o--', color=ORANGE, ms=5, lw=1.8, label='reported, sensor with no information')
    bx.axhline(50, color=MUTED, lw=1.2, ls=(0, (2, 3)))
    bx.text(9.6, 51.2, 'chance', color=MUTED, fontsize=10.5, ha='left')
    bx.axvline(120, color=GRID, lw=1.2)
    bx.text(113, 97.5, 'the study', color=MUTED, fontsize=10.5, ha='right', va='top')
    bx.set(xlabel='runs in each group', ylabel='accuracy (%)', ylim=(45, 100), xlim=(9, 260),
           title='Choosing the cut-off on the test runs')
    bx.set_xticks([10, 20, 40, 80, 120, 240], labels=['10', '20', '40', '80', '120', '240'])
    bx.set_xticks([], minor=True)
    bx.grid(True, alpha=0.35); bx.legend(loc='upper right', fontsize=10, bbox_to_anchor=(1.0, 0.93))
    save(fig, 'm12-exclusion-and-threshold', 'Two ways a study flatters its own test',
         'Two panels of calculations on an invented study. Left: 240 runs were enrolled and the test was right on '
         '185, or 77.1 percent. If runs are excluded by a rule fixed in advance and applied blind, accuracy stays '
         'near 77 percent however many are dropped. If the excluded runs are chosen after the reference result is '
         'known and are all errors, reported accuracy climbs: 92.5 percent after 40 exclusions, 100 percent after 55. '
         f'Right: simulated studies in which the cut-off is the value that best splits the study\'s own runs. With 20 '
         f'runs per group a test whose best real accuracy is 77 percent reports {100 * at[20][0]:.0f} percent on average '
         f'and delivers {100 * at[20][1]:.0f} percent on new runs; with 120 per group it reports {100 * at[120][0]:.0f} '
         f'percent. A sensor carrying no information reports {100 * at[20][2]:.0f} percent with 20 runs per group.')
    return at


# ====================================================================== Module 13: arrays
def array_numbers():
    """Numbers quoted in Module 13 about the build's design response matrix."""
    s = array_model.response_matrix()                                # percent per unit, rows E1..E4
    assert np.allclose(s[:3], [[1.0, 1.3, 4.4], [1.0, 1.3, 4.4], [1.5, 1.1, 13.0]], atol=1e-3)
    assert np.allclose(s[3], [0.255, 0.495, 2.603], atol=2e-3), s[3]
    # one element, three explanations of a +2.0 % reading on E1
    one = 2.0 / s[0]
    assert abs(one[0] * 1000 - 2000) < 1 and abs(one[1] * 1000 - 1538) < 1 and abs(one[2] * 10 - 4.55) < 0.01
    # thin films only: acetone as a mixture of ethanol and a humidity change
    a, b = np.linalg.solve(s[[0, 2]][:, [0, 2]], s[[0, 2], 1])
    e4_mimic = a * s[3, 0] + b * s[3, 2]
    assert abs(a - 1.884) < 2e-3 and abs(b + 0.1328) < 2e-4 and abs(e4_mimic - 0.135) < 3e-3
    sv_thin = np.linalg.svd(s[:3], compute_uv=False)
    sv_all = np.linalg.svd(s, compute_uv=False)
    assert sv_thin[-1] < 1e-9
    cond = sv_all[0] / sv_all[-1]
    sigma = 0.06                                                      # percent, noise of one feature
    cov = sigma ** 2 * np.linalg.inv(s.T @ s)
    sd = np.sqrt(np.diag(cov))
    print('design S\n', s.round(3), '\nsingular values', sv_all.round(3), 'condition number', round(cond, 1))
    print('thin films only, singular values', sv_thin.round(3))
    print(f'acetone 1000 ppm = {1000 * a:.0f} ppm ethanol and {10 * b:+.2f} % RH on E1-E3; E4 then reads '
          f'{e4_mimic:.3f} against {s[3, 1]:.3f} for acetone')
    print(f'sd of recovered ethanol {1000 * sd[0]:.0f} ppm, acetone {1000 * sd[1]:.0f} ppm, humidity {10 * sd[2]:.2f} % RH '
          f'for {sigma} % noise; worst direction {sigma / sv_all[-1]:.2f} units')
    assert abs(cond - 90) < 1 and abs(sv_all[-1] - 0.166) < 0.002
    assert np.allclose(sv_all, [14.9, 1.32, 0.17], atol=0.01)
    assert np.allclose(np.array([1, -1, 0, 0]) @ s, 0)               # the one spare dimension is E1 - E2
    # check-yourself 2: E1 = 2.6 %, E3 = 2.2 %
    ce, ca = np.linalg.solve(s[[0, 2]][:, :2], [2.6, 2.2])
    assert abs(ce) < 1e-4 and abs(ca - 2.0) < 1e-4
    assert abs(2 * a * 1000 - 3770) < 5 and abs(2 * b * 10 + 2.7) < 0.05
    assert abs(2 * s[3, 1] - 0.99) < 0.005 and abs(2 * e4_mimic - 0.27) < 0.005
    assert abs(np.sqrt(1.3 / 4) - 0.57) < 0.005 and abs(np.sqrt(3.1 / 4) - 0.88) < 0.005
    assert abs(1000 * sd[0] - 320) < 5 and abs(1000 * sd[1] - 170) < 5 and abs(10 * sd[2] - 0.24) < 0.01
    return s, (a, b, e4_mimic), sv_all, sd


def m13_response_directions():
    s, (a, b, e4_mimic), _, _ = array_numbers()
    scale = np.array([1.0, 1.0, 0.25])                                # arrows: 1000 ppm, 1000 ppm, 2.5 % RH
    names = ['ethanol, 1000 ppm', 'acetone, 1000 ppm', 'water, +2.5 % RH']
    colors = [TEAL, ORANGE, BLUE]
    fig, (ax, bx) = figure(1, 2, size=(10.8, 5.2))
    for axis, row, ylab in [(ax, 2, 'E3: thin [EMIM][BF$_4$] film (%)'), (bx, 3, 'E4: thick [EMIM][NTf$_2$] film at 30 s (%)')]:
        for j in range(3):
            tip = (s[0, j] * scale[j], s[row, j] * scale[j])
            axis.annotate('', xy=tip, xytext=(0, 0), arrowprops=dict(arrowstyle='-|>', color=colors[j], lw=2.6,
                                                                    mutation_scale=17, shrinkA=0, shrinkB=0))
        axis.set(xlabel='E1 and E2: thin [EMIM][NTf$_2$] films (%)', ylabel=ylab)
        axis.grid(True, alpha=0.35)
    # left: the mixture that lands on acetone
    p1 = (a * s[0, 0], a * s[2, 0])
    ax.plot([s[0, 0], p1[0]], [s[2, 0], p1[1]], color=TEAL, lw=1.8, ls=(0, (4, 3)))
    ax.annotate('', xy=(s[0, 1], s[2, 1]), xytext=p1, arrowprops=dict(arrowstyle='-|>', color=BLUE, lw=1.8,
                                                                        ls=(0, (4, 3)), mutation_scale=14, shrinkA=0, shrinkB=3))
    ax.text(1.98, 2.05, f'{round(1000 * a, -1):.0f} ppm ethanol\nin air {abs(10 * b):.1f} % RH drier\nlands on acetone', color=FG,
            fontsize=10.5, va='center', ha='left')
    for name, color in zip(names, colors):
        ax.plot([], [], color=color, lw=2.6, label=name)
    ax.legend(loc='lower right', fontsize=10.5)
    ax.set(xlim=(0, 3.1), ylim=(0, 3.7), title='Two film chemistries: a plane')
    # right: the thick film separates them
    bx.plot(s[0, 1], e4_mimic, 'D', color=FG, ms=9, zorder=5)
    bx.annotate('', xy=(s[0, 1], s[3, 1] - 0.012), xytext=(s[0, 1], e4_mimic + 0.02),
                arrowprops=dict(arrowstyle='<->', color=MUTED, lw=1.4, shrinkA=4, shrinkB=0))
    bx.text(s[0, 1] + 0.06, e4_mimic, 'the ethanol mixture:\nsame E1 to E3, different E4', color=FG, fontsize=10.5,
            va='center', ha='left')
    bx.text(s[0, 1] + 0.06, 0.5 * (s[3, 1] + e4_mimic) + 0.035, f'{s[3, 1] - e4_mimic:.2f} points', color=MUTED,
            fontsize=10.5, va='center', ha='left')
    bx.text(0.93, 0.27, 'ethanol', color=TEAL, fontsize=11, ha='right', va='bottom')
    bx.text(1.36, 0.50, 'acetone', color=ORANGE, fontsize=11, ha='left', va='bottom')
    bx.text(1.05, 0.67, 'water', color=BLUE, fontsize=11, ha='right', va='bottom')
    bx.set(xlim=(0, 2.4), ylim=(0, 0.8), title='A slower film: a third direction')
    save(fig, 'm13-response-directions', 'Response directions of the four elements to three vapours',
         'Two panels of design values, not measurements. Each arrow is the response of the array to one vapour: '
         '1000 parts per million of ethanol, 1000 parts per million of acetone, or a 2.5 percent rise in relative '
         'humidity. Left: response of the thin tetrafluoroborate film E3 against the thin bis(triflyl)imide films '
         'E1 and E2. The three arrows lie in one plane, so one can be built from the other two: a dashed path '
         f'shows that {round(1000 * a, -1):.0f} parts per million of ethanol arriving in air {abs(10 * b):.1f} percent drier '
         'ends on the tip of the acetone arrow. Right: response of the thick film E4, read 30 seconds after the '
         f'step, against E1. Acetone gives {s[3, 1]:.2f} percent and the ethanol mixture {e4_mimic:.2f} percent, '
         'so the thick film tells them apart.')


def strips(ax, s, c_true, sigma, colors, title, note):
    y = s @ c_true
    ca = np.linspace(-1, 7, 200)
    for row, yy, color in zip(s, y, colors):
        lo, hi = (yy - sigma - row[0] * ca) / row[1], (yy + sigma - row[0] * ca) / row[1]
        ax.fill_between(ca, lo, hi, color=color, alpha=0.38, lw=0)
        ax.plot(ca, (yy - row[0] * ca) / row[1], color=color, lw=1.6)
    ax.plot(*c_true, 'o', color=FG, ms=7, zorder=5)
    ax.set(xlim=(0, 6), ylim=(-2, 4), xlabel='vapour A (ppm)', title=title)
    ax.text(0.25, -1.62, note, color=MUTED, fontsize=10.5, ha='left', va='center')
    ax.grid(True, alpha=0.3)


def m13_conditioning_diversity():
    good = np.array([[2.0, 0.5], [0.5, 2.0]])
    near = np.array([[1.0, 1.0], [1.0, 1.15]])
    worst = np.array([[1.0, 1.0], [1.0, 1.01]])
    c_true = np.array([3.0, 1.0])
    assert np.allclose(np.linalg.solve(good, [6.5, 3.5]), c_true)
    info = {}
    for name, m in [('good', good), ('near', near), ('worst', worst)]:
        sv = np.linalg.svd(m, compute_uv=False)
        cos = m[0] @ m[1] / np.linalg.norm(m[0]) / np.linalg.norm(m[1])
        info[name] = (np.degrees(np.arccos(cos)), sv[0] / sv[-1])
    print('angle between rows (deg), condition number:', {k: (round(a, 2), round(c, 1)) for k, (a, c) in info.items()})
    assert abs(info['good'][0] - 61.9) < 0.1 and abs(info['good'][1] - 1.67) < 0.01
    assert abs(info['near'][0] - 4.0) < 0.05 and abs(info['near'][1] - 28.8) < 0.2
    assert abs(info['worst'][0] - 0.285) < 0.003 and abs(info['worst'][1] - 402) < 1
    assert abs(1 / np.tan(np.radians(61.93) / 2) - 1.667) < 0.002           # equal-length rows: cot(theta / 2)
    fig, (ax, bx, cx) = figure(1, 3, size=(11.2, 4.7), gridspec_kw={'width_ratios': [1, 1, 1.25]})
    strips(ax, good, c_true, 0.25, [TEAL, ORANGE], 'Diverse pair', 'condition number 1.7')
    ax.set_ylabel('vapour B (ppm)')
    strips(bx, near, c_true, 0.25, [TEAL, ORANGE], 'Nearly redundant pair', 'condition number 29')
    theta = np.logspace(np.log10(0.15), np.log10(90), 300)
    cx.loglog(theta, 1 / np.tan(np.radians(theta) / 2), color=PURPLE)
    for name, label, dx, dy, ha in [('good', 'diverse pair', 0.78, 0.62, 'right'), ('near', 'nearly\nredundant pair', 1.3, 1.9, 'left'),
                                    ('worst', 'rows (1, 1)\nand (1, 1.01)', 1.5, 1.0, 'left')]:
        ang, cond = info[name]
        cx.plot(ang, cond, 'o', color=FG, ms=8, zorder=5)
        cx.text(ang * dx, cond * dy, label, color=FG, fontsize=10.5, ha=ha, va='center')
    cx.set(xlabel='angle between the patterns (°)', ylabel='condition number',
           xlim=(0.15, 90), ylim=(0.7, 1500), title='Diversity sets the conditioning')
    cx.set_xticks([0.3, 1, 3, 10, 30, 90], labels=['0.3', '1', '3', '10', '30', '90'])
    cx.set_xticks([], minor=True)
    cx.grid(True, which='both', alpha=0.3)
    save(fig, 'm13-conditioning-diversity', 'How the diversity of two elements sets the conditioning of the array',
         'Three panels of invented examples. In the first two, each element\'s reading with its noise allows a band '
         'of mixtures of vapours A and B, and the answer must lie where the two bands cross. For a diverse pair '
         'with rows (2, 0.5) and (0.5, 2) the bands cross steeply and the overlap is a small diamond around the '
         'true mixture of 3 and 1 parts per million; the condition number is 1.7. For a nearly redundant pair with '
         'rows (1, 1) and (1, 1.15) the bands are almost parallel and the overlap is a long sliver; the condition '
         'number is 29. The third panel plots condition number against the angle between the two response '
         'patterns on logarithmic axes: it rises as the patterns align, reaching about 400 for rows (1, 1) and '
         '(1, 1.01), which are 0.29 degrees apart.')


def m13_redundancy_errors():
    def sd_mean(n, rho):
        return np.sqrt((1 + (n - 1) * rho) / n)
    assert abs(sd_mean(4, 0.0) - 0.5) < 1e-12 and abs(sd_mean(4, 0.6) - 0.837) < 5e-4 and abs(sd_mean(2, 0.0) - 0.707) < 5e-4
    p = 0.10
    vote = 3 * p ** 2 * (1 - p) + p ** 3
    assert abs(vote - 0.028) < 1e-12 and abs(0.05 + 0.95 * vote - 0.0766) < 1e-12
    fig, (ax, bx) = figure(1, 2, size=(10.8, 4.9))
    n = np.arange(1, 9)
    for rho, color in [(0.0, TEAL), (0.3, BLUE), (0.6, ORANGE), (1.0, RED)]:
        ax.plot(n, sd_mean(n, rho), 'o-', color=color, ms=6, label=f'ρ = {rho:.1f}')
    ax.plot(4, sd_mean(4, 0.6), 'o', color=FG, ms=11, mfc='none', mew=1.8, zorder=5)
    ax.annotate('four elements, ρ = 0.6:\n0.84, not 0.50', xy=(4.1, sd_mean(4, 0.6) + 0.012), xytext=(4.7, 0.925), color=FG,
                fontsize=10.5, va='center', arrowprops=dict(arrowstyle='-', color=FG, lw=1.1))
    ax.set(xlabel='number of identical elements averaged', ylabel='noise of the mean (one element = 1)',
           ylim=(0.3, 1.06), xlim=(0.7, 8.3), title='Averaging removes only independent noise')
    ax.grid(True, alpha=0.35); ax.legend(loc='lower left', fontsize=10.5, ncols=2)
    q = np.linspace(0, 0.12, 200)
    single = q + (1 - q) * p
    majority = q + (1 - q) * vote
    bx.plot(100 * q, 100 * single, color=MUTED, label='one detector')
    bx.plot(100 * q, 100 * majority, color=PURPLE, label='majority of three')
    for qq in (0.0, 0.05):
        bx.plot(100 * qq, 100 * (qq + (1 - qq) * vote), 'o', color=FG, ms=8, zorder=5)
    bx.text(0.35, 1.2, '2.8 %', color=FG, fontsize=10.5, ha='left', va='center')
    bx.text(5.35, 6.6, '7.7 %', color=FG, fontsize=10.5, ha='left', va='center')
    bx.set(xlabel='chance of a shared event that fools all three (%)', ylabel='wrong decisions (%)',
           xlim=(-0.35, 12), ylim=(0, 22), title='Voting cannot outvote a shared cause')
    bx.grid(True, alpha=0.35); bx.legend(loc='upper left', fontsize=10.5)
    save(fig, 'm13-redundancy-errors', 'Redundant elements with independent and with shared errors',
         'Two panels of calculations. Left: the noise of the mean of one to eight identical elements, relative '
         'to one element, for correlation between their errors of 0, 0.3, 0.6 and 1. With independent errors '
         'four elements halve the noise; with a correlation of 0.6 the mean of four is still at 0.84; with full '
         'correlation nothing is gained. Right: the error rate of a majority vote among three detectors that '
         'are each wrong 10 percent of the time, against the chance of a shared event that fools all three. '
         'With no shared events the vote is wrong 2.8 percent of the time; with a 5 percent chance of a shared '
         'event it is wrong 7.7 percent of the time, and the advantage over a single detector shrinks as shared '
         'events become more likely.')


# ====================================================================== Stage B8: reference solution and figures
CLASSES = ['ethanol', 'acetone', 'humidity']
CLASS_COLORS = [TEAL, ORANGE, BLUE]


def read(name):
    with (BUILD / name).open() as fh:
        return list(csv.DictReader(line for line in fh if not line.startswith('#')))


def load_features():
    rows = read('b8-array-features.csv')
    y = np.array([[float(r[f'y_e{i}_pct']) for i in range(1, 5)] for r in rows])
    g0 = np.array([[float(r[f'g0_e{i}_ms']) for i in range(1, 5)] for r in rows])
    day = np.array([int(r['day']) for r in rows])
    step = np.array([r['role'] == 'step' for r in rows])
    label = np.array([CLASSES.index(r['vapour']) for r in rows])
    level = np.array([float(r['level']) for r in rows])
    return y, g0, day, step, label, level


def pair_flags(y):
    """The fault rule, fixed before any label is read: E1 and E2 must agree."""
    rel, floor = array_model.PAIR_RULE
    return np.abs(y[:, 0] - y[:, 1]) > np.maximum(rel * np.abs(y[:, 0] + y[:, 1]) / 2, floor)


def unit_length(v):
    return v / np.linalg.norm(v, axis=1, keepdims=True)


def knn(train_x, train_y, test_x, k=3):
    dist = ((test_x[:, None, :] - train_x[None, :, :]) ** 2).sum(-1)
    nearest = np.argsort(dist, axis=1)[:, :k]
    return np.array([np.bincount(v, minlength=len(CLASSES)).argmax() for v in train_y[nearest]])


def cross_validate(x, y, folds):
    pred = np.zeros_like(y)
    for test in folds:
        pred[test] = knn(x[~test], y[~test], x[test])
    return pred == y


def b8_solution():
    """Reference solution for stage B8. Returns everything the page quotes."""
    y, g0, day, step, label, level = load_features()
    flags = pair_flags(y)
    days = np.unique(day)
    assert not flags[~step].any()                                    # every reference step is valid
    flagged_by_day = {int(d): int(flags[day == d].sum()) for d in days}
    ref = np.array([y[(day == d) & ~step].mean(axis=0) for d in days])      # each element's reference response
    use = step & ~flags
    yy, dd, ll = y[use], day[use], label[use]
    pattern = unit_length(yy)
    corrected = unit_length(yy / ref[dd - 1])
    n = use.sum()
    perm = np.random.default_rng(0).permutation(n)
    random_folds = [np.isin(np.arange(n), perm[i::5]) for i in range(5)]
    day_folds = [dd == d for d in days]
    ok = {'random': cross_validate(pattern, ll, random_folds),
          'by_day': cross_validate(pattern, ll, day_folds),
          'random_ref': cross_validate(corrected, ll, random_folds),
          'by_day_ref': cross_validate(corrected, ll, day_folds)}
    acc = {k: float(v.mean()) for k, v in ok.items()}
    per_day = {k: np.array([v[dd == d].mean() for d in days]) for k, v in ok.items()}
    # day 1 response matrix by least squares through the origin, and its conditioning
    unit = np.array([array_model.UNIT[c] for c in CLASSES])
    s = np.zeros((4, 3))
    for j in range(3):
        m = step & (day == 1) & (label == j)
        x = level[m] / unit[j]
        s[:, j] = (x[:, None] * y[m]).sum(axis=0) / (x ** 2).sum()
    sv, sv_thin = np.linalg.svd(s, compute_uv=False), np.linalg.svd(s[:3], compute_uv=False)
    worst = np.linalg.svd(s)[2][-1]                                   # the worst-determined mixture direction
    day1 = (day == 1) & ~flags
    sigma_y = (y[day1, 0] - y[day1, 1]).std(ddof=1) / np.sqrt(2)      # noise of one element, from the twins
    print(f'B8 noise from the pair on day 1: {sigma_y:.3f} %; sigma_y / s3 = {sigma_y / sv[-1]:.2f} unit; '
          f'worst direction (ethanol, acetone, humidity) {worst.round(2)}')
    assert abs(sigma_y - 0.055) < 0.003 and abs(sigma_y / sv[-1] - 0.33) < 0.02 and abs(worst[2]) < 0.1
    assert int(flags.sum()) == 5 and len(y) == 174
    assert np.allclose(sv, [14.8, 1.34, 0.17], atol=0.05) and np.allclose(sv_thin, [14.6, 1.34, 0.01], atol=0.03)
    assert abs(sv[0] / sv[-1] - 89) < 1
    mix = read('b8-mixtures.csv')
    ym = np.array([[float(r[f'y_e{i}_pct']) for i in range(1, 5)] for r in mix])
    truth = np.array([[float(r['ethanol_ppm']) / 1000, float(r['acetone_ppm']) / 1000,
                       float(r['humidity_step_percent_rh']) / 10] for r in mix])
    est = np.linalg.lstsq(s, ym.T, rcond=None)[0].T
    err = est - truth
    est_thin = np.linalg.lstsq(s[:3], ym[:, :3].T, rcond=0.01)[0].T   # minimum-norm answer of a rank-2 system
    print('B8 flagged runs by day:', flagged_by_day, '| valid step runs:', int(n))
    print('B8 accuracy:', {k: round(v, 3) for k, v in acc.items()})
    print('B8 accuracy by held-out day, pattern:', per_day['by_day'].round(2), 'with reference:', per_day['by_day_ref'].round(2))
    print('B8 day 1 response matrix\n', s.round(3), '\nsingular values', sv.round(3), 'condition', round(sv[0] / sv[-1], 1),
          '| thin films only', sv_thin.round(3))
    print('B8 mixtures: worst errors', (np.abs(err).max(axis=0) * [1000, 1000, 10]).round(2), '(ppm, ppm, % RH);',
          'thin-only acetone estimate for run 7:', (est_thin[7] * [1000, 1000, 10]).round(0))
    assert flagged_by_day == {1: 0, 2: 0, 3: 0, 4: 5, 5: 0, 6: 0}
    assert round(100 * acc['random']) == 99 and round(100 * acc['by_day']) == 71 and round(100 * acc['by_day_ref']) == 96
    assert round(100 * per_day['by_day'].min()) == 33 and round(100 * per_day['by_day_ref'].min()) == 85
    assert sv_thin[-1] < 0.05 * sv[-1] * 2 and 60 < sv[0] / sv[-1] < 120
    assert np.abs(err[:, :2]).max() < 0.45 and np.abs(err[:, 2]).max() < 0.1
    return dict(y=y, day=day, step=step, label=label, flags=flags, ref=ref, use=use, acc=acc, per_day=per_day,
                s=s, sv=sv, days=days, n=int(n), flagged=flagged_by_day)


def b8_array_traces():
    rows = read('b8-array-traces.csv')
    t = np.array([float(r['time_s']) for r in rows]); run = np.array([int(r['run']) for r in rows])
    g = np.array([[float(r[f'g_e{i}_ms']) for i in range(1, 5)] for r in rows]).T
    info = {int(r['run']): (r['vapour'], float(r['level'])) for r in rows}
    # the features file must be reproducible from the traces
    y_file = load_features()[0]
    y_calc, _ = array_model.features(t, g, 10)
    assert np.allclose(y_calc, y_file[:10], atol=2e-3), np.abs(y_calc - y_file[:10]).max()
    picks = [1, 3, 2]
    assert [info[k] for k in picks] == [('ethanol', 2000.0), ('acetone', 2000.0), ('humidity', 20.0)]
    titles = ['Ethanol, 2000 ppm', 'Acetone, 2000 ppm', 'Humidity, +20 % RH']
    styles = [('E1  thin [EMIM][NTf$_2$]', TEAL, '-', 1.7), ('E2  its twin', FG, (0, (1, 2)), 1.5),
              ('E3  thin [EMIM][BF$_4$]', ORANGE, '-', 1.7), ('E4  thick [EMIM][NTf$_2$]', PURPLE, '-', 1.7)]
    fig, axes = figure(1, 3, size=(11.2, 4.6))
    for ax, k, title in zip(axes, picks, titles):
        sel = run == k
        rel = t[sel] - (array_model.CYCLE * k + array_model.LEAD)
        base = g[:, sel][:, (rel >= array_model.BASE_WINDOW[0]) & (rel < array_model.BASE_WINDOW[1])].mean(axis=1)
        change = 100 * (g[:, sel] / base[:, None] - 1)
        top = change.max() * 1.18
        ax.axvspan(0, array_model.EXPOSURE, color=GRID, alpha=0.35, lw=0)
        ax.axvspan(*array_model.READ_WINDOW, color=FG, alpha=0.16, lw=0)
        for (name, color, ls, lw), trace in zip(styles, change):
            ax.plot(rel, trace, color=color, ls=ls, lw=lw, label=name)
        ax.set(xlim=(-30, 200), ylim=(-0.07 * top, top), xlabel='time after the valve opens (s)', title=title)
        ax.set_xticks([0, 60, 120, 180])
        ax.grid(True, alpha=0.3)
    axes[0].set_ylabel('change in film conductance (%)')
    axes[0].text(30, axes[0].get_ylim()[1] * 0.985, 'read', color=FG, fontsize=10.5, ha='center', va='top')
    axes[2].legend(loc='center right', fontsize=10, handlelength=1.6)
    save(fig, 'b8-array-traces', 'Stage B8: the four elements during three steps on day 1',
         'Three panels of synthetic traces, one for each of three 60-second steps on day 1: 2000 parts per million '
         'of ethanol, 2000 parts per million of acetone, and a 20 percent rise in relative humidity. Each panel '
         'shows the percentage change in film conductance of the four elements against time, with the step and '
         'the 25 to 35 second read window shaded. The two thin bis(triflyl)imide films E1 and E2 overlap. The '
         'thin tetrafluoroborate film E3 responds more than they do to ethanol, less to acetone, and about three '
         'times as much to humidity. The thick film E4 rises slowly and has not reached its plateau when it is read.')


def b8_split_comparison():
    r = b8_solution()
    y, day, label, use, ref = r['y'], r['day'], r['label'], r['use'], r['ref']
    acc, per_day, days = r['acc'], r['per_day'], r['days']
    markers = ['o', 's', '^', 'v', 'D', 'P']
    fig, (ax, bx, cx) = figure(1, 3, size=(11.4, 4.8), gridspec_kw={'width_ratios': [1, 1, 1.05]})
    for axis, values, title in [(ax, y, 'Patterns move\nfrom day to day'),
                                (bx, y / ref[day - 1], 'A daily reference step\npulls them back')]:
        for d, marker in zip(days, markers):
            for j, color in enumerate(CLASS_COLORS):
                m = use & (day == d) & (label == j)
                axis.plot(values[m, 2] / values[m, 0], values[m, 3] / values[m, 0], marker, color=color, ms=5.5,
                          mec=BG, mew=0.4, alpha=0.9, ls='none')
        axis.set_title(title)
        axis.grid(True, alpha=0.3)
    ax.set(xlabel='E3 response ÷ E1 response', ylabel='E4 response ÷ E1 response')
    bx.set(xlabel='the same, each element first divided\nby its reference response')
    for j, (name, color) in enumerate(zip(CLASSES, CLASS_COLORS)):
        ax.plot([], [], 'o', color=color, ms=7, label=name)
    ax.legend(loc='lower right', fontsize=10, title='marker shape = day', title_fontsize=10)
    bars = [('random\nsplit', acc['random'], RED, None), ('leave one\nday out', acc['by_day'], ORANGE, per_day['by_day']),
            ('leave one day\nout, with the\nreference step', acc['by_day_ref'], TEAL, per_day['by_day_ref'])]
    for k, (name, value, color, days_acc) in enumerate(bars):
        cx.bar(k, 100 * value, width=0.62, color=color, alpha=0.85)
        cx.text(k, 7, f'{100 * value:.0f} %', ha='center', va='center', fontsize=13.5, color=BG, fontweight='bold')
        if days_acc is not None:
            jitter = np.linspace(-0.2, 0.2, len(days_acc))
            cx.plot(k + jitter, 100 * days_acc, 'o', color=FG, ms=5.5, mec=BG, mew=0.6, zorder=5)
    cx.axhline(90, color=MUTED, lw=1.3, ls=(0, (5, 3)))
    cx.text(1.0, 92.0, 'pass: 90 %', color=MUTED, fontsize=10, ha='left')
    cx.text(1.0, 105.5, 'dots: one held-out day each', color=FG, fontsize=10, ha='center', va='center')
    cx.set_xticks(range(3), labels=[b[0] for b in bars], fontsize=10.5)
    cx.set(ylim=(0, 112), ylabel='runs classified correctly (%)', title='Same model,\nthree ways to score it', xlim=(-0.5, 2.5))
    cx.set_yticks([0, 20, 40, 60, 80, 100])
    cx.grid(True, axis='y', alpha=0.3)
    save(fig, 'b8-split-comparison', 'Stage B8: what a random split hides and a split by day shows',
         'Three panels from the synthetic six-day dataset. Left: for every valid run, the response of element E4 '
         'divided by that of E1 against the response of E3 divided by that of E1, coloured by vapour with a '
         'different marker for each day. Each vapour forms a separate cluster on each day, and clusters of '
         'different vapours overlap across days. Middle: the same plot after dividing each element by its response '
         'to that day\'s reference humidity step; each vapour now forms one cluster. Right: accuracy of one '
         f'three-nearest-neighbour classifier. A random split reports {100 * acc["random"]:.0f} percent. Leaving one day '
         f'out reports {100 * acc["by_day"]:.0f} percent, with single days between {100 * per_day["by_day"].min():.0f} and '
         f'{100 * per_day["by_day"].max():.0f} percent. Leaving one day out after the reference correction reports '
         f'{100 * acc["by_day_ref"]:.0f} percent, with no day below {100 * per_day["by_day_ref"].min():.0f} percent, above the '
         '90 percent pass line.')
    return r


if __name__ == '__main__':
    breath_numbers()
    m12_evidence_tables()
    m12_feno_resolution()
    m12_exclusion_and_threshold()
    m13_response_directions()
    m13_conditioning_diversity()
    m13_redundancy_errors()
    b8_array_traces()
    b8_split_comparison()
