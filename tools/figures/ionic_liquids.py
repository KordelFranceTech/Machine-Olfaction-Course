"""Figures for Module 05: property map of the candidate liquids, and film thickness trade-offs."""
import numpy as np
from style import figure, save, BG, FG, MUTED, GRID, TEAL, ORANGE, BLUE, PURPLE, RED

# Medians and spreads at 298.15 K compiled for this course from NIST ILThermo datasets
# (viscosity: median and full range; conductivity: median and interquartile range).
LIQUIDS = [
    # label, viscosity mPa s (median, low, high), conductivity mS/cm (median, low, high), colour, label offset
    ('[BMIM][BF$_4$]', (104, 94, 119), (3.5, 3.46, 3.60), ORANGE, (6, 0.9)),
    ('[EMIM][BF$_4$]', (37, 32, 45), (15.5, 15.2, 15.7), ORANGE, (7, 0.2)),
    ('[EMIM][OTf]', (44, 34, 46), (9.1, 8.9, 9.3), BLUE, (6, 0.9)),
    ('[EMIM][NTf$_2$]', (32.5, 28, 34), (9.1, 9.0, 9.2), TEAL, (-3, -1.6)),
]


def property_map():
    fig, ax = figure(size=(10, 5.6))
    for label, (v, vlo, vhi), (k, klo, khi), color, (dx, dy) in LIQUIDS:
        ax.errorbar(v, k, xerr=[[v - vlo], [vhi - v]], yerr=[[k - klo], [khi - k]], fmt='o', ms=10,
                    color=color, ecolor=color, elinewidth=1.6, capsize=4)
        ax.annotate(label, (v, k), xytext=(v + dx, k + dy), color=color, fontsize=13,
                    ha='left' if dx >= 0 else 'right', va='center')
    ax.set(xlim=(0, 135), ylim=(0, 18), xlabel='viscosity at 25 °C (mPa·s)', ylabel='conductivity at 25 °C (mS/cm)',
           title='Four candidate liquids, and one that is not a liquid')
    ax.grid(True, alpha=0.5)
    ax.annotate('', xy=(8, 16.6), xytext=(40, 16.6), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.5))
    ax.text(9, 17.2, 'faster transport', color=MUTED, fontsize=11, ha='left')
    ax.annotate('', xy=(127, 16.5), xytext=(127, 9.5), arrowprops=dict(arrowstyle='-|>', color=MUTED, lw=1.5))
    ax.text(124.5, 13.0, 'smaller\nohmic drop', color=MUTED, fontsize=11, ha='right', va='center')
    ax.text(70, 6.3, '[BMIM]Cl: melts near 67–69 °C.\nSolid at 25 °C unless supercooled or wet,\nso it has no place on this map.',
            color=RED, fontsize=11.5, ha='left', va='center',
            bbox=dict(boxstyle='round,pad=0.5', facecolor=BG, edgecolor=RED, lw=1.2))
    ax.plot([], [], 'o', color=ORANGE, label='tetrafluoroborate: mixes with water, hydrolyses slowly')
    ax.plot([], [], 'o', color=BLUE, label='triflate: mixes with water')
    ax.plot([], [], 'o', color=TEAL, label='bis(triflyl)imide: does not mix with water')
    ax.legend(loc='lower left', fontsize=10.5)
    save(fig, 'il-property-map', 'Viscosity and conductivity of four candidate ionic liquids at 25 °C',
         'Scatter plot of conductivity against viscosity at 25 degrees Celsius, with spread bars, from data '
         'compiled from NIST ILThermo. [EMIM][BF4]: 37 millipascal seconds, 15.5 millisiemens per centimetre. '
         '[EMIM][NTf2]: 32.5 and 9.1. [EMIM][OTf]: 44 and 9.1. [BMIM][BF4]: 104 and 3.5. A note records that '
         '[BMIM]Cl melts near 67 to 69 degrees Celsius and is therefore not a liquid at 25 degrees unless '
         'supercooled or wet.')


def film_tradeoffs():
    area_mm2 = 37.0
    volumes = np.array([1, 2, 3, 5])
    thick_um = volumes / area_mm2 * 1e3
    assert np.allclose(thick_um, [27.0, 54.1, 81.1, 135.1], atol=0.1)
    fig, (ax, bx) = figure(1, 2, size=(10.5, 5.2), gridspec_kw={'width_ratios': [1.25, 1]})
    L = np.logspace(1, np.log10(250), 200)
    for D, color, label in [(1e-9, TEAL, r'$D = 10^{-9}$ m$^2$/s'),
                            (3e-10, BLUE, r'$D = 3\times10^{-10}$'),
                            (1e-10, ORANGE, r'$D = 10^{-10}$')]:
        ax.loglog(L, (L * 1e-6) ** 2 / D, color=color, label=label)
        ax.loglog(thick_um, (thick_um * 1e-6) ** 2 / D, 'o', color=color, ms=7)
    for v, t in zip(volumes, thick_um):
        ax.axvline(t, color=GRID, lw=1.0, ls=(0, (4, 4)))
        ax.text(t, 0.062, f'{v} µL', color=MUTED, fontsize=10.5, ha='center', va='bottom')
    t27 = (27e-6) ** 2 / 1e-9
    t135 = (135e-6) ** 2 / 1e-10
    assert abs(t27 - 0.73) < 0.01 and abs(t135 - 182) < 1
    ax.set(xlabel='film thickness $L$ (µm)', ylabel=r'diffusion time $L^2/D$ (s)', xlim=(10, 250), ylim=(0.05, 1000),
           title='Thickness sets the clock')
    ax.grid(True, which='both', alpha=0.35)
    ax.legend(loc='upper left', fontsize=10.5)

    rel = volumes / volumes[0]
    bx.plot(volumes, 1 / rel, 'o-', color=TEAL, label='steady current ∝ 1/L')
    bx.plot(volumes, rel, 's-', color=ORANGE, label='vapour held at equilibrium ∝ L')
    bx.plot(volumes, rel ** 2, '^-', color=PURPLE, label='response time ∝ L²')
    bx.set(xlabel='deposited volume (µL) on 37 mm²', ylabel='relative to the 1 µL film', yscale='log',
           xticks=volumes, ylim=(0.15, 40), title='What a thicker film buys')
    bx.grid(True, which='both', alpha=0.35)
    bx.legend(loc='upper left', fontsize=10)
    save(fig, 'il-film-tradeoffs', 'Film thickness against response time, current and capacity',
         'Two panels. Left: log-log plot of diffusion time, L squared over D, against film thickness from 10 '
         'to 250 micrometres for diffusion coefficients of 1e-9, 3e-10 and 1e-10 square metres per second. '
         'Deposits of 1, 2, 3 and 5 microlitres on 37 square millimetres give 27, 54, 81 and 135 micrometres; '
         'the corresponding times run from 0.7 seconds to about 180 seconds. Right: relative to the 1 '
         'microlitre film, steady diffusion-limited current falls as one over thickness, the amount of vapour '
         'held at equilibrium rises in proportion to thickness, and response time rises as thickness squared.')


if __name__ == '__main__':
    property_map()
    film_tradeoffs()
