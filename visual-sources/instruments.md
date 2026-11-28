# Instruments and evidence: figure source

These six original figures use the existing lessons' equations and explicitly hypothetical values. No third-party image, copied diagram, clinical dataset, or device-specific layout is included.

To regenerate, save the shared helper from `style.md` as `style.py`, save the Python block below as `instruments.py` in the same temporary directory, and run it with the curriculum repository as the working directory. Python with NumPy and Matplotlib is required. Alternatively, set `CURRICULUM_ROOT` to the repository path. SVGs are written to `docs/assets/figures/`; PNG previews go to `/private/tmp/course-figure-previews/`.

The embedded assertions check pulse attenuation, the dry-gas water balance, the storage-time threshold, the uncertainty quadrature, and the synthetic cohort counts. The figures are teaching models, not validation of a physical system.

```python
from style import *

# 07: identical chamber, different inputs. Analytical first-order responses.
tau=3.0
t=np.linspace(0,15,601)
step=1-np.exp(-t/tau)
pulse=np.where(t<=1,1-np.exp(-t/tau),(1-np.exp(-1/tau))*np.exp(-(t-1)/tau))
assert abs((1-np.exp(-1/tau))-0.2834686894)<1e-8
fig,axs=figure(1,2,size=(11,5.8))
fig.suptitle('A mixing chamber reshapes time',fontsize=19,fontweight='bold')
for ax in axs:
    ax.set(xlim=(0,15),ylim=(0,1.08),xlabel='Time (s)',ylabel='Concentration / input amplitude')
    ax.grid(alpha=.5)
axs[0].plot(t,np.ones_like(t),color=ORANGE,ls='--',label='Inlet: sustained step')
axs[0].plot(t,step,color=TEAL,label='Chamber concentration')
axs[0].scatter([tau*np.log(10)],[.9],color=FG,zorder=4)
axs[0].annotate('90% at 6.91 s',xy=(tau*np.log(10),.9),xytext=(3,.63),arrowprops={'arrowstyle':'->','color':FG},color=FG)
axs[0].set_title('Sustained step')
axs[1].step([0,1,1,15],[1,1,0,0],color=ORANGE,ls='--',where='post',label='Inlet: 1 s pulse')
axs[1].plot(t,pulse,color=TEAL,label='Chamber concentration')
axs[1].scatter([1],[pulse[np.argmin(abs(t-1))]],color=FG,zorder=4)
axs[1].annotate('Peak = 28.3%\nof inlet amplitude',xy=(1,1-np.exp(-1/tau)),xytext=(4,.52),arrowprops={'arrowstyle':'->','color':FG},color=FG)
axs[1].set_title('One-second pulse')
for ax in axs:ax.legend(loc='lower right')
save(fig,'f07-chamber-response','A mixing chamber reshapes time','Original analytical plot. A well-mixed 4 mL chamber at 80 mL/min has time constant 3 s. Its step reaches 90 percent at 6.91 s; a one-second pulse peaks at 28.3 percent of the inlet amplitude. No wall loss or sensor kinetics included.')

# 08: dry-gas basis preserves the water balance through condensation.
win=.04965; wout=.02680; condensate=win-wout
assert abs(condensate-.02285)<1e-10
fig,ax=diagram('Cooling can change the phase of the sample',size=(11,6.2))
box(ax,.15,2.4,2.8,2.25,'INLET\n34 °C · 90% RH\n\n1 mol dry gas\n+ 0.04965 mol water',ORANGE,12)
box(ax,3.55,2.85,2.0,1.35,'COOL TO 22 °C\nEquilibrate',BLUE,12)
box(ax,6.25,3.65,3.6,1.65,'OUTLET GAS\n1 mol dry gas\n+ 0.02680 mol water',TEAL,12)
box(ax,6.25,1.0,3.6,1.65,'CONDENSED LIQUID\n0.02285 mol water\nper mol dry gas',PURPLE,12)
arrow(ax,(2.95,3.525),(3.55,3.525))
arrow(ax,(5.55,3.525),(6.25,4.2),TEAL)
arrow(ax,(5.55,3.525),(6.25,2.1),PURPLE)
ax.text(5,.35,'Gas + liquid water = inlet water.\nTotal gas moles change; dry-gas moles provide the conserved basis.',ha='center',va='center',color=MUTED,fontsize=12)
save(fig,'f08-condensation-balance','Cooling and a dry-gas water balance','Original balance diagram using rounded classroom values. At approximately 101.3 kPa, cooling a 34 C, 90 percent RH sample to saturated gas at 22 C leaves 0.02680 mol gaseous water and condenses 0.02285 mol per mol dry gas. Equilibrium assumed; droplet kinetics and analyte partitioning are not modeled.')

# 09: sample survival is different from measured amount with background.
k=.015; hours=np.linspace(0,8,301)
survival=np.exp(-k*hours); hold=-np.log(.95)/k
original=20*survival; background=.5/k*(1-survival); total=original+background
assert abs(hold-3.4195529592)<1e-8
fig,axs=figure(1,2,size=(11,5.8))
fig.suptitle('A stable reading is not proof of sample integrity',fontsize=18,fontweight='bold')
axs[0].plot(hours,100*survival,color=TEAL,label='Original analyte retained')
axs[0].axhline(95,color=ORANGE,ls='--',label='95% recovery requirement')
axs[0].axvline(hold,color=MUTED,ls=':')
axs[0].annotate('3.42 h limit',xy=(hold,95),xytext=(.6,90.8),arrowprops={'arrowstyle':'->','color':FG})
axs[0].set(xlim=(0,8),ylim=(87,101),xlabel='Holding time (h)',ylabel='Original analyte remaining (%)',title='Loss alone: exp(−kt)')
axs[0].legend(loc='upper right')
axs[1].plot(hours,total,color=ORANGE,label='Measured total')
axs[1].plot(hours,original,color=TEAL,ls='--',label='Original sample contribution')
axs[1].plot(hours,background,color=PURPLE,ls=':',label='Accumulated background')
axs[1].set(xlim=(0,8),ylim=(0,25),xlabel='Holding time (h)',ylabel='Concentration (teaching units)',title='Loss + constant background')
axs[1].legend(loc='center right',fontsize=10)
for ax in axs:ax.grid(alpha=.5)
save(fig,'f09-storage-background','Sample loss and background contamination','Original analytical plots: k equals 0.015 per hour, initial concentration 20 teaching units, constant background source 0.5 units per hour. A loss-only model crosses 95 percent recovery at 3.42 h. With background the total rises while original sample concentration declines. No leakage included.')

# 10: standard three-electrode role diagram, deliberately not a wiring schematic.
fig,ax=diagram('Three electrodes separate control, sensing, and current',size=(11,6.2))
box(ax,.35,3.05,3.7,2.15,'CONTROL AMPLIFIER\nCompares command with\nmeasured WE − RE potential',BLUE,12)
box(ax,.35,.9,3.7,1.45,'CURRENT READOUT\nMeasures working-electrode\ncurrent',TEAL,12)
ax.add_patch(Rectangle((6.35,.7),3.45,4.8,facecolor='#13242c',edgecolor=GRID,lw=1.5))
ax.text(8.08,5.2,'Electrolyte / cell',ha='center',fontsize=13,color=MUTED)
for y,name,role,c in [(4.45,'CE','Counter: current drive',ORANGE),(3.2,'RE','Reference: potential sense',BLUE),(1.65,'WE','Working: measured process',TEAL)]:
    ax.add_patch(Circle((6.65,y),.12,facecolor=c,edgecolor=c))
    ax.text(6.9,y+.16,name,color=c,fontweight='bold',fontsize=14)
    ax.text(6.9,y-.18,role,fontsize=10,color=FG)
arrow(ax,(4.05,4.45),(6.5,4.45),ORANGE)
arrow(ax,(6.5,3.2),(4.05,3.2),BLUE)
arrow(ax,(6.5,1.65),(4.05,1.65),TEAL)
ax.text(5.15,4.7,'Drive',ha='center',color=ORANGE,fontsize=11)
ax.text(5.15,3.47,'Sense: little current',ha='center',color=BLUE,fontsize=10)
ax.text(5.15,1.91,'Current readout',ha='center',color=TEAL,fontsize=10)
ax.text(5,.1,'Functional roles only: current continuity is through CE and WE.\nThis is not a wiring diagram or a complete control-loop schematic.',ha='center',color=MUTED,fontsize=12)
save(fig,'f10-electrode-roles','Functional roles in a conventional three-electrode measurement','Original generic role diagram: control drives the counter electrode, reference potential is sensed with little current, and working-electrode current is measured. The controller regulates the working-versus-reference potential. Connections show functions, not wiring or physical arrangement.')

# 11: inverse prediction and independent first-order uncertainty contributions.
c=np.linspace(0,150,301); response=2+.25*c
contrib=np.array([2,1.2,4]); u=np.sqrt(np.sum(contrib**2))
assert abs(u-np.sqrt(21.44))<1e-12
fig,axs=figure(1,2,size=(11,6.0))
fig.suptitle('Read a concentration — then explain its uncertainty',fontsize=18,fontweight='bold')
axs[0].plot(c,response,color=TEAL,label='y = 2 + 0.25 c')
axs[0].plot([0,100,100],[27,27,0],ls='--',color=ORANGE)
axs[0].scatter([100],[27],color=ORANGE,zorder=4)
axs[0].annotate('27 nA → 100 ppb',xy=(100,27),xytext=(8,34),arrowprops={'arrowstyle':'->','color':FG})
axs[0].set(xlim=(0,150),ylim=(0,42),xlabel='Concentration (ppb)',ylabel='Electrical response (nA)',title='Invert the calibration relation')
axs[0].grid(alpha=.5);axs[0].legend(loc='lower right')
labels=['Response y','Offset b','Slope s']
axs[1].barh(labels,contrib,color=[BLUE,PURPLE,ORANGE],height=.52)
for i,v in enumerate(contrib):axs[1].text(v+.08,i,f'{v:.1f}',va='center',fontsize=13)
axs[1].invert_yaxis();axs[1].set_xlim(0,4.8)
axs[1].set_title('Slope uncertainty dominates')
axs[1].set_xlabel('Standard uncertainty contribution (ppb)\nQuadrature total: u(c) = 4.63 ppb')
axs[1].grid(axis='x',alpha=.4);axs[1].set_axisbelow(True)
save(fig,'f11-calibration-uncertainty','Inverse calibration and an uncertainty budget','Original analytical teaching figure using the module example: y=2+0.25c, response 27 nA maps to 100 ppb. Independent input standard uncertainties give contributions 2.0, 1.2, and 4.0 ppb, combined in quadrature to 4.63 ppb. This is not a measured calibration or a confidence interval.')

# 12: exact natural frequencies from the existing synthetic cohort example.
N=10000; positive_ref=100; negative_ref=9900
TP=90;FN=10;FP=495;TN=9405
assert TP+FN+FP+TN==N
assert abs(TP/(TP+FP)-.153846153846)<1e-10
fig,ax=diagram('Condition on the test result when interpreting a positive',size=(11,6.5))
box(ax,.1,2.4,2.0,1.4,'10,000 people\nSynthetic cohort',MUTED,12)
box(ax,3.0,4.15,2.75,1.25,'Condition present\n100 people (1%)',BLUE,12)
box(ax,3.0,1.0,2.75,1.25,'Condition absent\n9,900 people (99%)',PURPLE,12)
arrow(ax,(2.1,3.6),(3,4.78),BLUE);arrow(ax,(2.1,2.65),(3,1.63),PURPLE)
box(ax,7.0,4.9,2.8,.8,'90 test positive',TEAL,12)
box(ax,7.0,3.6,2.8,.8,'10 test negative',MUTED,12)
box(ax,7.0,1.75,2.8,.8,'495 test positive',ORANGE,12)
box(ax,7.0,.45,2.8,.8,'9,405 test negative',MUTED,12)
arrow(ax,(5.75,4.9),(7,5.3),TEAL);arrow(ax,(5.75,4.6),(7,4.0))
arrow(ax,(5.75,1.8),(7,2.15),ORANGE);arrow(ax,(5.75,1.4),(7,.85))
ax.text(4.4,3.65,'90% sensitivity',ha='center',color=BLUE,fontsize=12)
ax.text(4.4,.55,'95% specificity',ha='center',color=PURPLE,fontsize=12)
ax.text(5,-.15,'Among 585 positive results, 90 have the condition: PPV = 15.4%.',ha='center',color=FG,fontsize=13,fontweight='bold')
save(fig,'f12-natural-frequencies','Positive predictive value as natural frequencies','Original synthetic cohort diagram: 10000 people, 1 percent prevalence, 90 percent sensitivity, 95 percent specificity. There are 90 true positives and 495 false positives; positive predictive value is 90/585 or 15.4 percent. Assumed educational numbers, not a device performance claim.')
print('Six figures generated; numerical checks passed.')

```
