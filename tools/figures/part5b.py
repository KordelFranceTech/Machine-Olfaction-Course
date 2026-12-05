"""Figures for Modules 18 and 19: human-machine alignment in scent, and multimodal fusion.

Everything plotted here is SYNTHETIC teaching data: an invented rating panel, array responses built
from the course's placeholder response matrix, and a toy detection model for a source in a steady
wind. Nothing is a measurement. Numbers quoted on the two module pages are asserted in this file.
"""
import itertools
import numpy as np
from style import (figure, diagram, box, arrow, save, plt, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE,
                   PURPLE, RED)

# --------------------------------------------------------------------------------------------
# Module 18: six stimuli, an invented panel and the four-element array
# --------------------------------------------------------------------------------------------
STIM = ['EtOH', 'Ace', 'IPA', 'EtOH+Ace', 'EtOH+IPA', 'Ace+IPA']
SHORT = ['E', 'A', 'I', 'E+A', 'E+I', 'A+I']
# Composition in units of 1000 ppm (ethanol, acetone, isopropanol). Every stimulus totals 2000 ppm.
COMP = 2.0 * np.array([[1, 0, 0], [0, 1, 0], [0, 0, 1], [.5, .5, 0], [.5, 0, .5], [0, .5, .5]])
DESCRIPTORS = ['alcoholic', 'sweet', 'fruity', 'sharp', 'medicinal']
# Invented panel-mean ratings (0-100) for the three pure vapours. Not taken from any panel study.
PURE_RATING = np.array([[70., 35., 20., 25., 30.],     # ethanol
                        [15., 45., 50., 70., 20.],     # acetone
                        [60., 20., 10., 45., 65.]])    # isopropanol
# Array response in % conductance change per 1000 ppm, rows E1..E4. Ethanol and acetone columns are
# the course's placeholder design values (Module 13); the isopropanol column is invented here.
S = np.array([[1.00, 1.30, 1.20],
              [1.00, 1.30, 1.20],
              [1.50, 1.10, 1.30],
              [0.255, 0.495, 0.22]])
SIGMA_Y = 0.055          # % per element per run, the stage B8 synthetic noise
N_RATERS, N_REPEATS = 20, 6
PAIRS = list(itertools.combinations(range(6), 2))


def rank(v):
    order = np.argsort(v, kind='stable')
    r = np.empty(len(v))
    r[order] = np.arange(len(v))
    # average the ranks of ties
    for value in np.unique(v):
        tie = v == value
        r[tie] = r[tie].mean()
    return r


def spearman(a, b):
    return float(np.corrcoef(rank(np.asarray(a, float)), rank(np.asarray(b, float)))[0, 1])


def rdm(points):
    """Euclidean dissimilarity matrix between the rows of points."""
    d = points[:, None, :] - points[None, :, :]
    return np.sqrt((d ** 2).sum(-1))


def upper(matrix):
    return np.array([matrix[i, j] for i, j in PAIRS])


def permutation_p(a, b):
    """Exact test: relabel the six stimuli of one matrix in all 720 ways."""
    observed = spearman(upper(a), upper(b))
    count = 0
    perms = list(itertools.permutations(range(6)))
    for p in perms:
        p = np.array(p)
        if spearman(upper(a[np.ix_(p, p)]), upper(b)) >= observed - 1e-12:
            count += 1
    return observed, count / len(perms), len(perms)


def panel_ratings(rng):
    """Invented raters: each scales and shifts the panel profile and adds noise."""
    frac = COMP / COMP.sum(1, keepdims=True)
    truth = frac @ PURE_RATING
    # the sharper component dominates a mixture, so perception is not linear in composition
    sharp = DESCRIPTORS.index('sharp')
    truth[:, sharp] = np.where(frac > 0, PURE_RATING[:, sharp], 0).max(1) * 0.75 + truth[:, sharp] * 0.25
    gain = rng.normal(1.0, 0.25, (N_RATERS, 1, 1))
    offset = rng.normal(0.0, 8.0, (N_RATERS, 1, 1))
    ratings = np.clip(gain * truth + offset + rng.normal(0, 26.0, (N_RATERS,) + truth.shape), 0, 100)
    return truth, ratings


def array_runs(rng):
    """Six repeats of each stimulus on four elements, each run scaled to unit length (stage B8)."""
    clean = COMP @ S.T
    runs = clean + rng.normal(0, SIGMA_Y, (N_REPEATS,) + clean.shape)
    return runs / np.linalg.norm(runs, axis=-1, keepdims=True)


def alignment_data():
    rng = np.random.default_rng(18)
    truth, ratings = panel_ratings(rng)
    runs = array_runs(rng)
    human = rdm(ratings.mean(0))
    sensor = rdm(runs.mean(0))
    composition = rdm(COMP)
    # reliability of each matrix from split halves, stepped up to full length (Spearman-Brown) and averaged
    # over many random splits: any single split, odd-even included, can flatter or punish
    split_rng = np.random.default_rng(1818)
    rel_h_all, rel_s_all = [], []
    for _ in range(1000):
        a, b = split_rng.permutation(N_RATERS), split_rng.permutation(N_REPEATS)
        half_h = spearman(upper(rdm(ratings[a[:N_RATERS // 2]].mean(0))), upper(rdm(ratings[a[N_RATERS // 2:]].mean(0))))
        half_s = spearman(upper(rdm(runs[b[:N_REPEATS // 2]].mean(0))), upper(rdm(runs[b[N_REPEATS // 2:]].mean(0))))
        rel_h_all.append(2 * half_h / (1 + half_h)); rel_s_all.append(2 * half_s / (1 + half_s))
    rel_h, rel_s = float(np.mean(rel_h_all)), float(np.mean(rel_s_all))
    flat = ratings.reshape(N_RATERS, -1)
    c = np.corrcoef(flat)
    rho_rater = float(c[np.triu_indices(N_RATERS, 1)].mean())
    return dict(truth=truth, ratings=ratings, runs=runs, human=human, sensor=sensor, composition=composition,
                rel_h=rel_h, rel_s=rel_s, rho_rater=rho_rater)


def rdm_comparison(d):
    human, sensor = d['human'], d['sensor']
    rho, p, n_perm = permutation_p(sensor, human)
    rho_comp, p_comp, _ = permutation_p(d['composition'], human)
    ceiling = float(np.sqrt(d['rel_h'] * d['rel_s']))
    print(f'M18 alignment rho={rho:.2f} p={p:.4f} ({n_perm} relabellings); composition baseline rho={rho_comp:.2f} '
          f'p={p_comp:.4f}; panel reliability {d["rel_h"]:.2f}, array reliability {d["rel_s"]:.2f}, '
          f'ceiling {ceiling:.2f}; single-rater correlation {d["rho_rater"]:.2f}')
    assert len(PAIRS) == 15 and n_perm == 720
    assert abs(p - 1 / 720) < 1e-12 and round(rho, 2) == 0.67 and round(rho_comp, 2) == 0.70
    assert round(d['rel_h'], 2) == 0.85 and round(d['rel_s'], 2) == 0.95 and round(ceiling, 2) == 0.90
    assert 0.35 < rho < 0.8, rho
    assert ceiling > rho + 0.1, (ceiling, rho)

    fig, axes = figure(1, 3, size=(11.5, 4.5), gridspec_kw={'width_ratios': [1, 1, 1.12]})
    for ax, m, title in [(axes[0], human, 'Panel: distance between\nmean descriptor profiles'),
                         (axes[1], sensor, 'Array: distance between\nunit-length responses')]:
        shown = m / m.max()
        ax.imshow(shown, cmap='magma', vmin=0, vmax=1)
        ax.set_xticks(range(6), SHORT, fontsize=10.5)
        ax.set_yticks(range(6), SHORT, fontsize=10.5)
        ax.set_title(title, fontsize=12.5)
        for i in range(6):
            for j in range(6):
                if i != j:
                    ax.text(j, i, f'{shown[i, j]:.2f}', ha='center', va='center', fontsize=9.5,
                            color=BG if shown[i, j] > 0.6 else FG)
    ax = axes[2]
    x, y = upper(sensor) / sensor.max(), upper(human) / human.max()
    kinds = []
    for i, j in PAIRS:
        if i < 3 and j < 3:
            kinds.append(0)                                   # two pure vapours
        elif i < 3 and COMP[j, i] > 0:
            kinds.append(1)                                   # a vapour and a mixture that holds it
        else:
            kinds.append(2)
    kinds = np.array(kinds)
    for k, color, marker, label in [(0, ORANGE, 'o', 'two pure vapours'),
                                    (1, TEAL, 's', 'vapour and its own mixture'),
                                    (2, BLUE, '^', 'other pairs')]:
        ax.scatter(x[kinds == k], y[kinds == k], s=70, color=color, marker=marker, label=label, zorder=3)
    for (i, j), xi, yi, k in zip(PAIRS, x, y, kinds):
        if k == 0:
            ax.annotate(f'{SHORT[i]}–{SHORT[j]}', (xi, yi), xytext=(-8, 0), textcoords='offset points',
                        color=ORANGE, fontsize=10.5, ha='right', va='center')
    ax.set(xlabel='array dissimilarity (scaled)', ylabel='panel dissimilarity (scaled)', xlim=(0, 1.08), ylim=(0, 1.08))
    ax.set_title(f'15 pairs: Spearman ρ = {rho:.2f}', fontsize=12.5)
    ax.grid(True, alpha=0.4)
    ax.legend(loc='lower right', fontsize=9.5)
    save(fig, 'm18-rdm-comparison', 'Two dissimilarity matrices and their rank correlation',
         'Three panels of synthetic data for six stimuli: ethanol, acetone, isopropanol and their three '
         'equal mixtures. Left: dissimilarity matrix from an invented panel of 20 raters. Centre: '
         'dissimilarity matrix from the responses of a four-element array. Right: the 15 pairwise '
         f'dissimilarities of one plotted against the other, Spearman rank correlation {rho:.2f}. Pairs of a '
         'vapour with its own mixture are close in both spaces. The three pairs of pure vapours are ordered '
         'differently by the panel and by the array.')
    return dict(rho=rho, p=p, rho_comp=rho_comp, p_comp=p_comp, ceiling=ceiling)


def classical_mds(dist, dims=2):
    n = dist.shape[0]
    j = np.eye(n) - np.ones((n, n)) / n
    b = -0.5 * j @ (dist ** 2) @ j
    vals, vecs = np.linalg.eigh(b)
    idx = np.argsort(vals)[::-1][:dims]
    explained = vals[idx].sum() / vals[vals > 0].sum()
    return vecs[:, idx] * np.sqrt(np.maximum(vals[idx], 0)), float(explained)


def procrustes(source, target):
    """Rotate, reflect and scale source (centred) to fit target (centred)."""
    a = source - source.mean(0)
    b = target - target.mean(0)
    u, s, vt = np.linalg.svd(a.T @ b)
    r = u @ vt
    scale = s.sum() / (a ** 2).sum()
    fitted = scale * a @ r
    residual = ((fitted - b) ** 2).sum() / (b ** 2).sum()
    return fitted, float(residual)


def embeddings(d):
    h, eh = classical_mds(d['human'])
    s, es = classical_mds(d['sensor'])
    h = h - h.mean(0)
    h = h / np.sqrt((h ** 2).sum())
    s, residual = procrustes(s, h)
    print(f'M18 embeddings: 2-D share panel {eh:.2f}, array {es:.2f}; Procrustes residual {residual:.2f}')
    assert eh > 0.8 and es > 0.9
    fig, axes = figure(1, 2, size=(10.5, 4.6), sharex=True, sharey=True)
    edges = [(0, 3), (3, 1), (1, 5), (5, 2), (2, 4), (4, 0)]
    for ax, pts, title, color in [(axes[0], h, 'Panel space (invented ratings)', ORANGE),
                                  (axes[1], s, 'Array space, rotated and scaled to fit', TEAL)]:
        for i, j in edges:
            ax.plot(pts[[i, j], 0], pts[[i, j], 1], color=GRID, lw=1.4, zorder=1)
        ax.scatter(pts[:3, 0], pts[:3, 1], s=150, color=color, zorder=3, label='pure vapour')
        ax.scatter(pts[3:, 0], pts[3:, 1], s=90, facecolor=BG, edgecolor=color, linewidths=2, zorder=3,
                   label='equal mixture')
        centre = pts.mean(0)
        for k, name in enumerate(STIM):
            out = pts[k] - centre
            out = out / (np.linalg.norm(out) + 1e-9)
            ha = 'left' if out[0] > 0.35 else 'right' if out[0] < -0.35 else 'center'
            va = 'bottom' if out[1] > 0.35 else 'top' if out[1] < -0.35 else 'center'
            ax.annotate(name, pts[k], xytext=(13 * out[0], 13 * out[1]), textcoords='offset points',
                        ha=ha, va=va, fontsize=11, color=FG)
        ax.set_title(title, fontsize=13)
        ax.set_aspect('equal')
        ax.grid(True, alpha=0.3)
        ax.set_xlabel('dimension 1 (arbitrary units)')
        ax.legend(loc='upper right', fontsize=10)
    axes[0].set_ylabel('dimension 2 (arbitrary units)')
    both = np.vstack([h, s])
    axes[0].set(xlim=(both[:, 0].min() - 0.42, both[:, 0].max() + 0.3),
                ylim=(both[:, 1].min() - 0.2, both[:, 1].max() + 0.42))
    save(fig, 'm18-embeddings', 'A perceptual embedding beside an array embedding',
         'Two panels of synthetic data. Each places six stimuli in a plane by multidimensional scaling of a '
         'dissimilarity matrix: on the left from an invented rating panel, on the right from a four-element '
         'array, rotated and scaled for the best fit to the left panel. In both, each mixture lies between '
         'its two components. The triangle of pure vapours has a different shape in the two spaces: the '
         'panel puts acetone far from both alcohols, the array puts isopropanol halfway between ethanol '
         'and acetone.')
    return residual


def ceiling_formula(n, rho):
    return np.sqrt(n * rho / (1 + (n - 1) * rho))


def panel_ceiling():
    assert abs(ceiling_formula(10, 0.3) - 0.90) < 0.005
    assert abs(ceiling_formula(55, 0.3) - 0.98) < 0.005
    assert abs(10 * 0.3 / (1 + 9 * 0.3) - 0.81) < 0.005
    rng = np.random.default_rng(7)
    n_values = np.arange(1, 61)
    sim_n = np.array([1, 2, 3, 5, 8, 12, 20, 30, 45, 60])
    fig, ax = figure(size=(10, 5.2))
    for rho, color in [(0.5, TEAL), (0.3, ORANGE), (0.1, BLUE)]:
        ax.plot(n_values, ceiling_formula(n_values, rho), color=color, label=f'two raters correlate at ρ = {rho}')
        sims = []
        for n in sim_n:
            signal = rng.standard_normal(4000) * np.sqrt(rho)
            noise = rng.standard_normal((n, 4000)) * np.sqrt(1 - rho)
            sims.append(np.corrcoef(signal, (signal + noise).mean(0))[0, 1])
        sims = np.array(sims)
        assert np.all(np.abs(sims - ceiling_formula(sim_n, rho)) < 0.03)
        ax.plot(sim_n, sims, 'o', color=color, ms=6, mec=BG)
    for n in (10, 55):
        r = ceiling_formula(n, 0.3)
        ax.plot([n, n], [0, r], color=GRID, lw=1.2, ls=(0, (4, 3)))
        ax.annotate(f'{n} raters: {r:.2f}', (n, r), xytext=(14, 0.58) if n == 10 else (43, 0.74), color=ORANGE,
                    fontsize=11.5, ha='left', va='center', arrowprops=dict(arrowstyle='-', color=ORANGE, lw=1.1))
    ax.set(xlabel='number of raters in the panel', ylabel='highest correlation a perfect model can reach',
           xlim=(0, 61), ylim=(0, 1.02), title='The panel sets the ceiling')
    ax.grid(True, alpha=0.4)
    ax.legend(loc='lower right', fontsize=11)
    save(fig, 'm18-panel-ceiling', 'Panel-noise ceiling against number of raters',
         'Line plot. The highest correlation that a perfect model can reach with the mean of a panel, as a '
         'function of panel size, for three levels of agreement between single raters. With a correlation '
         'of 0.3 between two raters the ceiling is 0.90 for 10 raters and 0.98 for 55. With 0.1 it is still '
         'below 0.75 at 10 raters. Points from a simulated panel lie on the curves.')


def page_numbers():
    """Numbers quoted in the text of Modules 18 and 19 that no figure computes."""
    # Module 18, check yourself 1: raters needed for a ceiling of 0.90 when rho = 0.2
    n = 0.81 * (1 - 0.2) / (0.19 * 0.2)
    assert abs(n - 17.1) < 0.06 and ceiling_formula(17, 0.2) < 0.90 <= ceiling_formula(18, 0.2)
    assert len(list(itertools.permutations(range(4)))) == 24 and round(1 / 24, 2) == 0.04
    assert abs(np.sqrt(0.85 * 0.95) - 0.90) < 0.005
    # Module 19, check yourself 1: priors 0.8 and 0.2, hit likelihoods 0.05 and 0.40
    joint = np.array([0.8 * 0.05, 0.2 * 0.40])
    assert np.allclose(joint, [0.04, 0.08]) and np.allclose(joint / joint.sum(), [1 / 3, 2 / 3])
    # Module 19: displacement of a reading by lag, in metres and in 0.25 m cells
    assert abs(0.05 * 2.5 - 0.125) < 1e-12 and abs(0.3 * 2.5 - 0.75) < 1e-12 and 0.75 / CELL == 3
    assert abs(0.2 * 3 - 0.6) < 1e-12 and abs(0.6 / CELL - 2.4) < 1e-12 and abs(0.125 / 3 - 0.042) < 0.001
    # Module 19, check yourself 3: 95 % Wilson intervals for 19/20 and 18/20
    def wilson(k, n, z=1.96):
        centre = (k + z * z / 2) / (n + z * z)
        half = z * np.sqrt(k * (n - k) / n + z * z / 4) / (n + z * z)
        return centre - half, centre + half
    lo19, hi19 = wilson(19, 20)
    lo18, hi18 = wilson(18, 20)
    assert [round(100 * v) for v in (lo19, hi19, lo18, hi18)] == [76, 99, 70, 97], (lo19, hi19, lo18, hi18)
    # Module 19 worked example: kernel value for B, 2.25 m straight upwind of the robot
    assert round(P_FALSE + (P_PEAK - P_FALSE) * np.exp(-2.25 / DECAY), 2) == 0.35


def three_spaces():
    fig, ax = diagram('Three descriptions of one vapour', size=(10.5, 5.0), ylim=(0, 5.0))
    box(ax, 0.3, 3.0, 2.9, 1.3, 'Molecules\nstructure, mixture,\nconcentration', BLUE, fontsize=11.5)
    box(ax, 6.8, 3.0, 2.9, 1.3, 'Human percept\ndescriptor ratings,\nsimilarity judgements', ORANGE, fontsize=11.5)
    box(ax, 3.55, 0.5, 2.9, 1.3, 'Array response\nfour numbers\nper exposure', TEAL, fontsize=11.5)
    arrow(ax, (3.25, 3.65), (6.75, 3.65), color=MUTED)
    ax.text(5.0, 4.0, 'structure-to-percept models', ha='center', color=FG, fontsize=11)
    ax.text(5.0, 3.28, 'about 400 receptor types;\npanels differ', ha='center', va='top', color=MUTED, fontsize=10.5)
    arrow(ax, (1.75, 2.95), (3.9, 1.85), color=MUTED)
    ax.text(1.35, 2.25, 'partition, diffusion,\nreaction (Modules 03–06)', ha='center', va='center', color=MUTED, fontsize=10.5)
    arrow(ax, (6.1, 1.85), (8.25, 2.95), color=PURPLE, style='<|-|>')
    ax.text(8.75, 2.25, 'this module: compare\ngeometry, not values', ha='center', va='center', color=PURPLE, fontsize=11)
    save(fig, 'm18-three-spaces', 'Three descriptions of one vapour and the maps between them',
         'Diagram with three boxes. Molecules, described by structure, mixture and concentration, map to a '
         'human percept, measured by descriptor ratings and similarity judgements, through about 400 '
         'receptor types that differ between people; structure-to-percept models learn this map. Molecules '
         'map to an array response of four numbers through partition, diffusion and reaction. A two-headed '
         'arrow between array response and human percept marks the comparison made in this module: the '
         'geometry of the two spaces, not their values.')


# --------------------------------------------------------------------------------------------
# Module 19: a belief over source position on a grid
# --------------------------------------------------------------------------------------------
LX, LY, CELL = 5.0, 3.0, 0.25
GX = np.arange(CELL / 2, LX, CELL)
GY = np.arange(CELL / 2, LY, CELL)
CX, CY = np.meshgrid(GX, GY)
P_FALSE, P_PEAK, DECAY, WIDTH0, SPREAD = 0.02, 0.60, 4.0, 0.15, 0.15
OBJECTS = {'A': (3.625, 2.375), 'B': (0.875, 1.375), 'C': (1.125, 0.625)}
VISION = {'A': 0.5, 'B': 0.3, 'C': 0.2}
FLOOR = 0.10            # share of the prior spread evenly over every cell


def hit_probability(sx, sy, rx, ry, wind_angle=0.0):
    """Chance of a hit at the robot (rx, ry) if the source were at (sx, sy); wind blows along wind_angle."""
    ux, uy = np.cos(wind_angle), np.sin(wind_angle)
    dx, dy = rx - sx, ry - sy
    down = dx * ux + dy * uy
    cross = -dx * uy + dy * ux
    width = WIDTH0 + SPREAD * np.maximum(down, 0)
    plume = np.exp(-np.maximum(down, 0) / DECAY) * np.exp(-cross ** 2 / (2 * width ** 2))
    return np.where(down > 0, P_FALSE + (P_PEAK - P_FALSE) * plume, P_FALSE)


def hit_probability_no_wind(sx, sy, rx, ry, n=72):
    """Without a wind reading every direction is equally likely: average the kernel over direction."""
    angles = np.linspace(0, 2 * np.pi, n, endpoint=False)
    return np.mean([hit_probability(sx, sy, rx, ry, a) for a in angles], axis=0)


def vision_prior(weights, floor=FLOOR):
    prior = np.full(CX.shape, floor / CX.size)
    for name, w in weights.items():
        ox, oy = OBJECTS[name]
        iy, ix = np.abs(GY - oy).argmin(), np.abs(GX - ox).argmin()
        prior[iy, ix] += (1 - floor) * w
    return prior / prior.sum()


def update(belief, like):
    post = belief * like
    return post / post.sum()


def worked_example():
    """The three-candidate example in Module 19, with the kernel values rounded as printed there."""
    robot = (3.125, 1.375)
    exact = {k: float(hit_probability(*OBJECTS[k], *robot)) for k in 'ABC'}
    like = {k: round(v, 2) for k, v in exact.items()}
    print('M19 worked example: kernel', {k: round(v, 3) for k, v in exact.items()}, 'rounded', like)
    assert like == {'A': 0.02, 'B': 0.35, 'C': 0.11}, like
    joint = {k: VISION[k] * like[k] for k in 'ABC'}
    total = sum(joint.values())
    post = {k: joint[k] / total for k in 'ABC'}
    assert abs(total - 0.137) < 1e-9
    assert [round(post[k], 2) for k in 'ABC'] == [0.07, 0.77, 0.16], post
    # a miss at the same place moves the belief much less
    miss = {k: VISION[k] * (1 - like[k]) for k in 'ABC'}
    tm = sum(miss.values())
    post_miss = {k: miss[k] / tm for k in 'ABC'}
    assert round(post_miss['B'], 2) == 0.23, post_miss
    # the same whiff counted twice as if it were two independent hits
    twice = {k: VISION[k] * like[k] ** 2 for k in 'ABC'}
    t2 = sum(twice.values())
    assert round(twice['B'] / t2, 2) == 0.93, twice['B'] / t2
    # a prior that gives B nothing cannot recover
    print('M19 worked example: posterior', {k: round(v, 3) for k, v in post.items()},
          'after a miss instead', {k: round(v, 3) for k, v in post_miss.items()},
          'double-counted B', round(twice['B'] / t2, 3))
    return robot, like, post


def bayes_step():
    robot, like3, post3 = worked_example()
    prior = vision_prior(VISION)
    like = hit_probability(CX, CY, *robot)
    post = update(prior, like)
    cell = {k: (np.abs(GY - OBJECTS[k][1]).argmin(), np.abs(GX - OBJECTS[k][0]).argmin()) for k in 'ABC'}
    mass = {k: float(post[cell[k]]) for k in 'ABC'}
    elsewhere = 1 - sum(mass.values())
    print('M19 grid posterior', {k: round(v, 3) for k, v in mass.items()}, 'elsewhere', round(elsewhere, 3))
    assert mass['B'] > 0.6 and mass['B'] > 5 * mass['A']
    assert [round(mass[k], 2) for k in 'ABC'] == [0.07, 0.72, 0.15] and round(elsewhere, 2) == 0.07

    fig, axes = figure(1, 3, size=(11.5, 3.3))
    ext = (0, LX, 0, LY)
    panels = [(prior, 'Prior from the camera', 'magma'),
              (like, 'Chance of this hit,\nfor each source cell', 'viridis'),
              (post, 'Posterior after one hit', 'magma')]
    for ax, (field, title, cmap) in zip(axes, panels):
        shown = field ** 0.3 if cmap == 'magma' else field
        ax.imshow(shown, origin='lower', extent=ext, cmap=cmap, vmin=0, vmax=shown.max(), aspect='equal')
        ax.set_title(title, fontsize=12.5)
        ax.set_xlabel('along the wind (m)')
        ax.plot(*robot, marker='s', color=FG, ms=9, mec=BG, ls='none')
        for name, (ox, oy) in OBJECTS.items():
            ax.plot(ox, oy, marker='o', ms=15, mfc='none', mec=FG, mew=1.3, ls='none')
            ax.text(ox, oy + 0.3, name, color=FG, fontsize=11.5, ha='center', va='center', fontweight='bold')
    axes[0].set_ylabel('across the wind (m)')
    for name, (ox, oy) in OBJECTS.items():
        axes[0].text(ox + 0.25, oy, f'{prior[cell[name]]:.2f}', color=ORANGE, fontsize=10.5, va='center')
        axes[2].text(ox + 0.25, oy, f'{mass[name]:.2f}', color=ORANGE, fontsize=10.5, va='center')
    axes[0].text(robot[0], robot[1] - 0.32, 'robot', color=FG, fontsize=10.5, ha='center', va='center')
    axes[1].annotate('', xy=(4.75, 0.35), xytext=(3.85, 0.35), arrowprops=dict(arrowstyle='-|>', color=FG, lw=1.4))
    axes[1].text(3.78, 0.35, 'wind', color=FG, fontsize=10.5, ha='right', va='center')
    save(fig, 'm19-bayes-step', 'Prior, likelihood and posterior for one hit',
         'Three maps of a 5 metre by 3 metre lane on a 0.25 metre grid, synthetic. Wind blows from left to '
         'right and the robot is at the white square. Left: the prior from the camera puts 0.45, 0.27 and '
         '0.18 on three objects A, B and C and spreads the remaining tenth over all cells. Centre: the '
         'chance of a hit at the robot for each possible source cell is high only in a wedge upwind of the '
         f'robot. Right: after one hit the posterior puts {mass["B"]:.2f} on object B, which lies in that '
         f'wedge, {mass["A"]:.2f} on A and {mass["C"]:.2f} on C, and the rest on unoccupied cells upwind.')
    return mass, elsewhere


def sweep_path(step=0.125):
    """Three crosswind passes, each closer to the upwind end. One reading per 0.125 m."""
    way = [(4.5, 0.25), (4.5, 2.75), (3.0, 2.75), (3.0, 0.25), (1.5, 0.25), (1.5, 2.75)]
    pts = [np.array(way[0], float)]
    for a, b in zip(way[:-1], way[1:]):
        a, b = np.array(a, float), np.array(b, float)
        n = int(round(np.linalg.norm(b - a) / step))
        pts += [a + (b - a) * k / n for k in range(1, n + 1)]
    return np.array(pts)


def ablation(trials=400):
    path = sweep_path()
    names = list(OBJECTS)
    weights = np.array([VISION[k] for k in names])
    flat = np.ones(CX.shape) / CX.size
    seen = vision_prior(VISION)
    no_floor = vision_prior(VISION, floor=0.0)
    # likelihood tables: for every reading position, the hit chance for every candidate source cell
    like_wind = np.array([hit_probability(CX, CY, x, y) for x, y in path])
    like_none = np.array([hit_probability_no_wind(CX, CY, x, y) for x, y in path])
    unseen = (2.125, 2.125)                       # a source the camera did not see
    seen_jobs = [('vision only', None, None), ('gas only', flat, like_none), ('gas + wind', flat, like_wind),
                 ('gas + vision', seen, like_none), ('gas + wind + vision', seen, like_wind)]
    unseen_jobs = [('gas + wind, camera left out', flat, like_wind),
                   ('all three, prior with a floor', seen, like_wind),
                   ('all three, prior without a floor', no_floor, like_wind)]
    errors = {name: [] for name, *_ in seen_jobs + unseen_jobs}
    rng = np.random.default_rng(19)

    def run(prior, table, hits):
        b = prior.copy()
        for t, z in enumerate(hits):
            b = update(b, table[t] if z else 1 - table[t])
        iy, ix = np.unravel_index(b.argmax(), b.shape)
        return GX[ix], GY[iy]

    best_seen = OBJECTS[max(VISION, key=VISION.get)]
    # the camera's prior is calibrated: the source is A in half the trials, B in 30 %, C in 20 %
    counts = np.round(weights * trials).astype(int)
    assert counts.sum() == trials
    truth = [OBJECTS[n] for n, c in zip(names, counts) for _ in range(c)]
    for trial in range(trials):
        for src, jobs in ((truth[trial], seen_jobs), (unseen, unseen_jobs)):
            # the true wind is a few degrees off its mean in each trial; the filter is told only the mean
            angle = np.radians(8.0) * rng.standard_normal()
            hits = rng.random(len(path)) < hit_probability(src[0], src[1], path[:, 0], path[:, 1], angle)
            for name, prior, table in jobs:
                ex, ey = best_seen if prior is None else run(prior, table, hits)
                errors[name].append(np.hypot(ex - src[0], ey - src[1]))
    stats = {c: (float(np.mean(np.array(v) <= 0.3)), float(np.mean(v))) for c, v in errors.items()}
    for c, (ok, med) in stats.items():
        print(f'M19 ablation {c}: within 0.3 m {100 * ok:.0f} %, mean error {med:.2f} m')
    full = stats['gas + wind + vision'][0]
    assert full > stats['gas + vision'][0] > stats['gas + wind'][0] > stats['gas only'][0]
    assert full > 0.9 and stats['gas only'][0] < 0.1
    assert stats['all three, prior without a floor'][0] == 0.0
    assert stats['all three, prior with a floor'][0] < stats['gas + wind, camera left out'][0]
    assert len(path) == 85
    quoted = {'vision only': 50, 'gas only': 0, 'gas + wind': 28, 'gas + vision': 70, 'gas + wind + vision': 96,
              'gas + wind, camera left out': 23, 'all three, prior with a floor': 16,
              'all three, prior without a floor': 0}          # percentages printed in Module 19
    assert {k: round(100 * v[0]) for k, v in stats.items()} == quoted, stats

    fig, (ax, bx) = figure(1, 2, size=(11.5, 5.2), gridspec_kw={'width_ratios': [1, 1.55]})
    ax.set(xlim=(0, LX), ylim=(0, LY), aspect='equal', xlabel='along the wind (m)', ylabel='across the wind (m)')
    ax.set_title(f'One sweep, {len(path)} readings', fontsize=12.5)
    ax.plot(path[:, 0], path[:, 1], color=MUTED, lw=1.4)
    ax.plot(*path[0], marker='s', color=FG, ms=8, mec=BG)
    ax.text(path[0, 0] - 0.15, path[0, 1] + 0.1, 'start', color=FG, fontsize=10.5, ha='right', va='bottom')
    for name, (ox, oy) in OBJECTS.items():
        ax.plot(ox, oy, marker='o', ms=13, mfc='none', mec=ORANGE, mew=1.6)
        ax.text(ox - 0.27, oy, name, color=ORANGE, fontsize=11.5, ha='center', va='center')
    ax.plot(*unseen, marker='x', ms=10, color=RED, mew=2.2)
    ax.text(unseen[0], unseen[1] + 0.28, 'not seen', color=RED, fontsize=10.5, ha='center', va='center')
    ax.annotate('', xy=(1.3, 2.86), xytext=(0.3, 2.86), arrowprops=dict(arrowstyle='-|>', color=FG, lw=1.4))
    ax.text(1.38, 2.86, 'wind', color=FG, fontsize=10.5, ha='left', va='center')

    rows = [(n, TEAL if n == 'gas + wind + vision' else BLUE) for n, *_ in seen_jobs]
    rows += [(n, RED if 'without' in n else PURPLE) for n, *_ in unseen_jobs]
    ys = [7.6, 6.6, 5.6, 4.6, 3.6, 1.8, 0.8, -0.2]
    for y, (name, color) in zip(ys, rows):
        ok, med = stats[name]
        bx.barh(y, 100 * ok, height=0.66, color=color)
        bx.text(100 * ok + 1.5, y, f'{100 * ok:.0f} %   (mean error {med:.2f} m)', va='center', color=FG, fontsize=10.5)
    bx.set_yticks(ys, [n for n, _ in rows], fontsize=10.5)
    bx.text(0, 8.25, 'Source is one of the objects the camera saw', color=MUTED, fontsize=10.5, va='center')
    bx.text(0, 2.45, 'Source is something the camera did not see', color=MUTED, fontsize=10.5, va='center')
    bx.set(xlim=(0, 160), ylim=(-0.75, 8.7), xlabel='trials with the estimate within 0.3 m of the source (%)')
    bx.set_xticks([0, 25, 50, 75, 100])
    bx.set_title(f'Remove one sense at a time ({trials} trials each)', fontsize=12.5)
    bx.grid(True, axis='x', alpha=0.4)
    save(fig, 'm19-ablation', 'Localisation with each modality removed',
         'Two panels of synthetic data. Left: the lane with three objects seen by the camera, one source '
         'position the camera did not see, and the sweep path of the robot. Right: the percentage of '
         f'{trials} trials in which the most probable cell lies within 0.3 metres of the true source. '
         'When the source is one of the seen objects: '
         + ' '.join(f'{n}, {100 * stats[n][0]:.0f} percent;' for n, *_ in seen_jobs)
         + ' when the camera did not see the source: '
         + ' '.join(f'{n}, {100 * stats[n][0]:.0f} percent;' for n, *_ in unseen_jobs)
         + ' a confident prior that leaves out the true source does worse than no camera at all.')
    return stats


def architecture():
    fig, ax = diagram('From four senses to one belief', size=(11, 5.6), xlim=(-0.25, 11), ylim=(-0.3, 5.3))
    rows = [(4.55, 'Camera', 'objects that could emit', 'prior over cells', ORANGE),
            (3.35, 'Two gas units', 'lag-corrected bouts', 'hit or miss', TEAL),
            (2.15, 'Wind sensor', 'direction and speed', 'where a hit could\nhave come from', BLUE),
            (0.95, 'Odometry', 'pose and its error', 'where the reading\nwas taken', PURPLE)]
    for y, name, feature, role, color in rows:
        box(ax, 0.2, y - 0.4, 1.9, 0.8, name, color, fontsize=11.5)
        box(ax, 2.6, y - 0.4, 2.3, 0.8, feature, color, fontsize=10.5)
        arrow(ax, (2.13, y), (2.57, y), color=MUTED)
        ax.text(5.15, y, role, color=MUTED, fontsize=10, ha='left', va='center')
    box(ax, 7.3, 2.0, 1.75, 1.5, 'Belief\nupdate\non the grid', FG, fontsize=11.5)
    for y, *_ in rows:
        arrow(ax, (6.75, y), (7.27, 2.75 + (y - 2.75) * 0.3), color=MUTED)
    box(ax, 9.45, 2.25, 1.35, 1.0, 'Planner', FG, fontsize=11.5)
    arrow(ax, (9.08, 2.75), (9.42, 2.75), color=MUTED)
    ax.plot([10.12, 10.12, 0.02, 0.02], [2.22, 0.2, 0.2, 4.55], color=MUTED, lw=1.6, solid_joinstyle='round')
    for y, *_ in rows:
        arrow(ax, (0.02, y), (0.19, y), color=MUTED, lw=1.6)
    ax.text(5.6, -0.08, 'the robot moves, and every sense reads again', color=MUTED, fontsize=10.5, ha='center', va='center')
    save(fig, 'm19-fusion-architecture', 'Fusion architecture: four senses, one belief',
         'Block diagram. Four rows feed one belief update on a grid. The camera yields objects that could '
         'emit, which become the prior over cells. Two gas units yield lag-corrected bouts, a hit or a miss. '
         'The wind sensor yields direction and speed, which say where a hit could have come from. Odometry '
         'yields the pose and its error, which say where the reading was taken. The belief feeds a planner; '
         'the robot moves and every sense reads again.')


if __name__ == '__main__':
    page_numbers()
    three_spaces()
    data = alignment_data()
    rdm_comparison(data)
    embeddings(data)
    panel_ceiling()
    architecture()
    bayes_step()
    ablation()
