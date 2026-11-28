# Foundation figure sources

These original figures visualize textbook models and synthetic examples already defined in Modules 01–06. No external illustration or dataset is reproduced. The captions state the assumptions and evidence limits. Citations supporting the science remain in the adjacent lesson text.

Extract the shared helper from `style.md` to `style.py`, and the code below to `foundations.py` in the same directory. With Python, NumPy, and Matplotlib installed, run the script from the curriculum repository root, or set `CURRICULUM_ROOT` to that root. SVGs are written to `docs/assets/figures/`; temporary PNG previews are written outside the repository. The numerical assertions check the ideal-gas, Nernst, and impedance examples.

```python
from style import *
from math import erf

# 01: unit-consistent ideal-gas conversions, using the lesson's constants.
R=8.314462618; T=298.15; P=101325.; NA=6.02214076e23
c=1e-6*P/(R*T)
assert abs(c-4.08740445e-5)<1e-12
fig,ax=diagram('One amount fraction, several useful quantities')
box(ax,.35,3.7,2.55,1.25,'Amount fraction\nx = 1 µmol/mol',TEAL)
box(ax,3.75,3.7,2.55,1.25,'Partial pressure\np = 0.1013 Pa',BLUE)
box(ax,7.05,3.7,2.55,1.25,'Amount concentration\nc = 40.87 µmol/m³',ORANGE,12)
arrow(ax,(2.92,4.32),(3.72,4.32),label='× P')
arrow(ax,(6.32,4.32),(7.02,4.32),label='÷ RT')
ax.text(5,5.5,'Ideal gas at 298.15 K and 101 325 Pa',ha='center',color=MUTED)
box(ax,2.65,1.25,4.7,1.1,'In 1 litre: 40.87 nmol\n≈ 2.46 × 10¹⁶ molecules',PURPLE)
arrow(ax,(8.32,3.65),(6.8,2.42),label='× volume')
ax.text(5,.35,'A small fraction is not necessarily a small molecular count.',ha='center',fontsize=13)
save(fig,'f01-amount-to-molecules','From amount fraction to molecular count','Ideal-gas calculation for 1 micromole per mole at 298.15 K and 101325 Pa. One litre contains approximately 2.46e16 analyte molecules.')

# 02: Nernst equilibrium, not a device response curve.
F=96485.33212
ratio=np.logspace(-3,3,301)
slope=1000*R*T/F*np.log(10)
assert abs(slope-59.15935)<1e-4
fig,ax=figure()
for n,col in [(1,TEAL),(2,ORANGE)]:
    ax.semilogx(ratio,1000*R*T/(n*F)*np.log(ratio),color=col,label=f'n = {n} electrons')
ax.axhline(0,color=GRID,lw=1);ax.axvline(1,color=GRID,lw=1)
ax.scatter([10,100],[slope,2*slope],color=TEAL,zorder=4)
ax.annotate('One decade: +59.16 mV\nfor n = 1 at 298.15 K',xy=(31.62,1.5*slope),xytext=(.002,125),arrowprops={'arrowstyle':'->','color':FG},fontsize=12)
ax.set(title='Equilibrium potential changes logarithmically',xlabel='Activity ratio a(Ox) / a(Red)',ylabel='E(eq) − E°  (mV)',ylim=(-200,200))
ax.grid(alpha=.5);ax.legend(loc='lower right')
save(fig,'f02-nernst-ratio','Nernst potential versus activity ratio','Analytical equilibrium curves for a defined Ox plus n electrons to Red reaction at 298.15 K, for n equal to one or two. The standard potential and reference are not specified.')

# 03a: exact semi-infinite diffusion solution for a perfect sink.
D=1e-10;x=np.linspace(0,100e-6,400)
fig,ax=figure()
for t,col in [(.1,TEAL),(1,BLUE),(10,ORANGE)]:
    profile=np.array([erf(xx/(2*np.sqrt(D*t))) for xx in x])
    ax.plot(x*1e6,profile,color=col,label=f't = {t:g} s')
ax.axvline(0,color=FG,lw=2)
ax.annotate('Perfect sink:\nc(0,t) = 0',xy=(0,.05),xytext=(12,.12),arrowprops={'arrowstyle':'->','color':FG},fontsize=12)
ax.text(52,.35,'The depleted region spreads\nfarther into the solution.',fontsize=12)
ax.set(title='Diffusion depletes a widening region',xlabel='Distance from electrode x (µm)',ylabel='Concentration c / c₀',xlim=(-2,100),ylim=(-.03,1.05))
ax.legend(loc='lower right');ax.grid(alpha=.5)
save(fig,'f03-diffusion-profiles','Semi-infinite diffusion toward a perfect sink','Analytical error-function concentration profiles with D equal to 1e-10 square metres per second, initially uniform concentration, zero surface concentration, and no convection.')

# 03b: scale relation only; no claim of a universal 90 percent time.
L=np.logspace(0,2.4,200)
fig,ax=figure(size=(10,5.4))
ax.loglog(L,(L*1e-6)**2/D,color=TEAL)
ax.scatter([10,100],[1,100],color=ORANGE,zorder=5)
ax.annotate('10 µm → 1 s',xy=(10,1),xytext=(2,.17),arrowprops={'arrowstyle':'->','color':FG})
ax.annotate('100 µm → 100 s',xy=(100,100),xytext=(15,250),arrowprops={'arrowstyle':'->','color':FG})
ax.set(title='Ten times thicker means a hundred times slower',xlabel='Diffusion length L (µm)',ylabel='Scale L²/D (s)')
ax.grid(which='both',alpha=.35)
ax.text(.97,.05,'D = 10⁻¹⁰ m²/s\nA scaling estimate, not a universal t₉₀',transform=ax.transAxes,ha='right',fontsize=12,color=MUTED)
save(fig,'f03-thickness-timescale','Quadratic diffusion timescale','The scale L squared over D grows from one second at ten micrometres to one hundred seconds at one hundred micrometres for a fixed diffusion coefficient of 1e-10 square metres per second.')

# 04a: qualitative dilute-electrolyte cartoon, not a molecular simulation.
fig,ax=diagram('Interfacial charging redistributes ions')
ax.add_patch(Rectangle((.4,1.3),2.3,3.8,facecolor='#263840',edgecolor=MUTED,lw=1.4))
ax.text(1.55,5.45,'Electrode',ha='center',fontsize=15)
ax.text(6.3,5.45,'Electrolyte',ha='center',fontsize=15)
for y in [1.8,2.7,3.6,4.5]:ax.text(2.35,y,'−',color=TEAL,ha='center',va='center',fontsize=26)
for x0,y0 in [(3.45,1.8),(3.7,2.8),(3.4,3.7),(3.7,4.6),(5,3.8),(5.5,2),(6.6,4.6),(8,3.2)]:
    ax.add_patch(Circle((x0,y0),.22,facecolor=BG,edgecolor=ORANGE,lw=1.5));ax.text(x0,y0,'+',ha='center',va='center',color=ORANGE,fontsize=18)
for x0,y0 in [(6,3.1),(7.5,1.9),(8.2,4.6),(9,2.8)]:
    ax.add_patch(Circle((x0,y0),.22,facecolor=BG,edgecolor=BLUE,lw=1.5));ax.text(x0,y0,'−',ha='center',va='center',color=BLUE,fontsize=18)
ax.text(6.25,.75,'Countercharge is enriched near the surface.\nIons continue to move and exchange.',ha='center',fontsize=13)
ax.text(5,.1,'Qualitative sketch • not to scale • symbols are not an ion-count model',ha='center',fontsize=11,color=MUTED)
save(fig,'f04-double-layer','Qualitative electrical double layer','A negatively charged electrode and an adjacent electrolyte with enriched positive countercharge. Ion positions are schematic and dynamic, not a molecular structure or counting model.')

# 04b: exact topology of the ideal series + parallel RC circuit.
fig,ax=diagram('One small-signal model, two parallel pathways')
ax.plot([.5,1.4],[3,3],color=FG);box(ax,1.4,2.65,1.3,.7,'Rₛ',BLUE,17)
ax.plot([2.7,3.7],[3,3],color=FG);ax.plot([3.7,3.7],[1.6,4.5],color=FG)
ax.plot([3.7,5.3],[4.5,4.5],color=FG);box(ax,5.3,4.15,1.8,.7,'Rct',ORANGE,17)
ax.plot([7.1,8.7],[4.5,4.5],color=FG)
ax.plot([3.7,6.0],[1.6,1.6],color=FG);ax.plot([6,6],[1.0,2.2],color=TEAL,lw=3);ax.plot([6.35,6.35],[1.0,2.2],color=TEAL,lw=3);ax.plot([6.35,8.7],[1.6,1.6],color=FG)
ax.plot([8.7,8.7],[1.6,4.5],color=FG);ax.plot([8.7,9.6],[3,3],color=FG)
ax.scatter([3.7,8.7],[3,3],color=FG,s=25,zorder=5)
ax.text(2.05,3.7,'Ohmic term',ha='center',fontsize=12,color=BLUE)
ax.text(6.2,5.15,'Linearized reaction response',ha='center',fontsize=12,color=ORANGE)
ax.text(6.17,.55,'Cdl: interfacial charging',ha='center',fontsize=13,color=TEAL)
ax.text(5,-.03,'A fitted circuit is a behavioral model, not a unique microscopic explanation.',ha='center',fontsize=11,color=MUTED)
save(fig,'f04-parallel-pathways','Ideal solution resistance and parallel interfacial pathways','Solution resistance in series with a parallel charge-transfer resistance and double-layer capacitance. The topology is a local linear small-signal model, not proof of a mechanism.')

# 05: existing synthetic candidate table, expressed in decision-relevant units.
fig,axs=figure(ncols=2,size=(10,5.2))
axs[0].bar(['A','B'],[2/8,.5/5],color=[ORANGE,TEAL],width=.55)
axs[0].set(title='Noise relative to sensitivity',ylabel='σ(blank) / slope (µmol/mol)',ylim=(0,.32))
axs[1].bar(['A','B'],[180,25],color=[ORANGE,TEAL],width=.55)
axs[1].set(title='Recovery burden',ylabel='Time to within 5% of baseline (s)',ylim=(0,215))
for ax,vals in zip(axs,[[.25,.1],[180,25]]):
    ax.set_xlabel('Synthetic candidate');ax.grid(axis='y',alpha=.4);ax.set_axisbelow(True)
    for i,v in enumerate(vals):ax.text(i,v+ax.get_ylim()[1]*.03,f'{v:g}',ha='center')
fig.suptitle('A larger response slope does not settle material selection',fontsize=16)
save(fig,'f05-material-tradeoffs','Synthetic material tradeoffs','Candidate A has greater response slope but also poorer noise-equivalent concentration and slower recovery than candidate B in the lesson constructed dataset. Neither ratio is a validated detection limit.')

# 06: analytical Nyquist curve and a finite-band subset.
Rs=100.;Rct=10000.;C=10e-6;tau=Rct*C;f0=1/(2*np.pi*tau)
f=np.logspace(-4,5,900);z=Rs+Rct/(1+1j*2*np.pi*f*tau)
assert abs(f0-1.59154943)<1e-8
assert np.allclose(Rs+Rct/(1+1j),5100-5000j)
fig,ax=figure(size=(10,6))
ax.plot(z.real/1000,-z.imag/1000,color=TEAL,label='Full ideal response')
sel=(f>=1)&(f<=10);ax.plot(z.real[sel]/1000,-z.imag[sel]/1000,color=ORANGE,lw=5,label='Only 1–10 Hz observed')
ax.scatter([Rs/1000,(Rs+Rct)/1000,5.1],[0,0,5],color=[BLUE,BLUE,PURPLE],zorder=5)
ax.annotate('f* = 1.59 Hz\n(5.1, 5.0) kΩ',xy=(5.1,5),xytext=(7.2,5.1),arrowprops={'arrowstyle':'->','color':FG},fontsize=12)
ax.text(.15,.35,'High f\nRₛ',fontsize=12,color=BLUE);ax.text(9.25,.35,'Low f\nRₛ + Rct',fontsize=12,color=BLUE)
ax.set(title='A semicircle encodes an ideal time constant',xlabel="Real impedance Z′ (kΩ)",ylabel="Negative imaginary impedance −Z″ (kΩ)",xlim=(-.4,11),ylim=(-.25,6.2),aspect='equal')
ax.legend(loc='upper left',fontsize=11);ax.grid(alpha=.4)
save(fig,'f06-nyquist-bandwidth','Ideal Nyquist arc and restricted frequency coverage','Analytical series parallel RC spectrum with Rs 100 ohms, Rct 10 kiloohms, Cdl 10 microfarads. The apex occurs at 1.59 Hz. A 1 to 10 Hz subset misses both intercepts.')
print('Created 8 foundation figures; ideal-gas, Nernst, and impedance numerical checks passed.')

```
