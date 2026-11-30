# Distinct figures for labs, design work, and the course preview

These nine original figures replace repeated technical illustrations with views calculated specifically for their surrounding pages. They use public mathematical relationships, the existing synthetic lab code, or conceptual evidence-planning questions. No external image or measured dataset is used.

The original module figures remain unchanged. The new SVG files are in `docs/assets/figures/unique/`; each has an accessible title and description, and each is embedded only once in the course.

## Regenerate

Extract the Python block below as `unique_figures.py` alongside `style.py` from [the existing style source](style.md). Run it from the repository root with Python, NumPy, and Matplotlib, or set `CURRICULUM_ROOT` to the repository path. It writes only the nine unique figure assets and temporary previews/results under `/private/tmp/course-unique-images-20261130/`. Create that temporary directory before running on a new machine, or adjust the temporary paths for your operating system.

Numerical assertions check the lab current scale, impedance peak, storage decay, calibration offset, matrix inversion, and synthetic classification outcomes. Captions identify the illustrative assumptions and distinguish predictions from measurements.

```python
from style import *
import style, json, re, io, contextlib
style.OUT = ROOT / 'docs/assets/figures/unique'
style.OUT.mkdir(parents=True, exist_ok=True)
style.PREVIEW = Path('/private/tmp/course-unique-images-20261130/previews')
style.PREVIEW.mkdir(parents=True, exist_ok=True)
RESULTS=[]
def export(fig, ident, slug, title, desc, caption):
    save(fig,slug,title,desc)
    RESULTS.append(dict(id=ident,new_path='docs/assets/figures/unique/'+slug+'.svg',alt=desc,caption=caption))
def grid(ax): ax.grid(alpha=.35); ax.set_axisbelow(True)
def lab_code(path):
    s=(ROOT/path).read_text(); code=re.search(r'```python\n(.*?)```',s,re.S).group(1)
    ns={}
    with contextlib.redirect_stdout(io.StringIO()): exec(code,ns)
    return ns

# Lab 01: actual delivered amount and hypothetical capture fractions.
v=lab_code('docs/labs/01-units-and-measurement.md')
fig,(a,b)=figure(1,2,size=(11.5,6),gridspec_kw={'width_ratios':[1.2,1]})
a.set(xlim=(0,10),ylim=(0,6));a.axis('off')
box(a,.4,4.5,9.2,.9,'100 mL/min × 30 s = 50 mL delivered gas',TEAL,13)
box(a,.4,2.8,9.2,1.0,f'2 ppm • 100 kPa • 298.15 K\nTarget delivered: {v["n"]*1e9:.3f} nmol',ORANGE,13)
box(a,.4,.85,9.2,1.0,f'{v["n"]*v["NA"]/1e15:.3f} × 10¹⁵ molecules delivered\nCaptured amount remains a separate question',BLUE,12)
arrow(a,(5,4.5),(5,3.8)); a.text(5,4.12,'ideal-gas conversion',ha='center',fontsize=11,color=MUTED,bbox=dict(facecolor=BG,edgecolor='none',pad=2))
arrow(a,(5,2.8),(5,1.85)); a.text(5,2.4,'multiply by Avogadro constant',ha='center',fontsize=11,color=MUTED,bbox=dict(facecolor=BG,edgecolor='none',pad=2))
fractions=np.array([1,.1,.01]); curr=v['charge']/v['duration_s']*fractions*1e6
b.barh([2,1,0],curr,color=[TEAL,ORANGE,BLUE],height=.55)
b.set(yticks=[2,1,0],yticklabels=['100%','10%','1%'],xlabel='Hypothetical mean current (µA)',ylabel='Capture and one-electron conversion',xlim=(0,17),title='Supply is not sensitivity')
for y,x in zip([2,1,0],curr): b.text(x+.25,y,f'{x:.3f}',va='center',fontsize=12)
grid(b);fig.suptitle('Delivered molecules do not guarantee collected charge',fontsize=18)
fig.supxlabel('Invented ideal-gas exercise; all currents require the stated conversion assumptions.',fontsize=11,color=MUTED)
assert np.isclose(curr[0],12.973914832,rtol=1e-5)
export(fig,'u022','u022-labs-01-units-and-measurement','Delivered amount and capture assumptions','A 50 mL gas delivery contains 4.034 nanomoles of target in the lab model; hypothetical mean currents decrease from about 12.974 to 0.130 microamperes as conversion falls from 100 to 1 percent.','*Original Lab 01 calculation using 2 ppm, 100 kPa, 298.15 K, and 100 mL/min for 30 s. The current bars assume the stated capture fraction and one electron per captured target; they are supply-based teaching bounds, not measured sensitivity. Open the image for a larger view.*')

# Lab 03: Bode components plus resistance sensitivity, distinct from the module's Nyquist arc.
f=np.logspace(-1,4,700); R=10000.; C=1e-6
z=lambda r:100+r/(1+1j*2*np.pi*f*r*C)
fig,axs=figure(2,1,size=(10,7.4),sharex=True)
axs[0].semilogx(f,z(R).real/1000,color=TEAL,label='Real component')
axs[0].semilogx(f,-z(R).imag/1000,color=ORANGE,label='Negative imaginary component')
peak=1/(2*np.pi*R*C)
axs[0].axvline(peak,color=BLUE,ls=':',lw=1.5)
axs[0].text(peak*1.2,5.7,f'Imaginary peak\n{peak:.3f} Hz',color=BLUE,fontsize=12)
axs[0].set(ylabel='Impedance (kΩ)',title='Frequency reveals different parts of the same circuit')
axs[0].legend(loc='upper right',fontsize=11)
dz=np.abs(z(2*R)-z(R));axs[1].loglog(f,dz,color=TEAL,label='Change when Rct doubles')
axs[1].axhline(1,color=ORANGE,ls='--',label='Illustrative 1 Ω uncertainty')
axs[1].set(xlabel='Frequency (Hz)',ylabel='Absolute complex change (Ω)')
for ax in axs:ax.axvspan(1000,10000,color=PURPLE,alpha=.15);grid(ax)
axs[1].legend(loc='upper right',fontsize=11)
fig.supxlabel('Shaded band: 1–10 kHz only. Rs = 100 Ω; Rct = 10 kΩ; C = 1 µF.',fontsize=11,color=MUTED)
assert np.isclose(peak,15.915494309)
export(fig,'u023','u023-labs-03-impedance-and-identifiability','Frequency coverage and parameter sensitivity','Real and negative imaginary impedance components are plotted against frequency for the lab circuit; a second panel shows that doubling charge-transfer resistance causes little change in the shaded high-frequency band.','*Original analytical Lab 03 figure using Rs = 100 ohms, Rct = 10000 ohms, and C = 1 microfarad. The lower panel compares two ideal circuits and an illustrative 1 ohm uncertainty; the shaded interval is 1–10 kHz. These are model outputs, not experimental spectra. Open the image for a larger view.*')

# Lab 02: flow loss versus time to own plateau, and a separate counterexample for storage.
fig,axs=figure(1,2,size=(11.5,6))
t=np.linspace(0,20,300); rate=5/20
for k,color in [(0,TEAL),(.05,ORANGE),(.25,BLUE)]:
    recovery=rate/(rate+k);tau=1/(rate+k)
    axs[0].plot(t,recovery*(1-np.exp(-t/tau)),color=color,label=f'Loss {k:g}/s; plateau {recovery:.3f}')
axs[0].set(xlabel='Loading time (s)',ylabel='Concentration / inlet concentration',title='Faster can mean less recovered',ylim=(0,1.13))
axs[0].legend(loc='lower right',fontsize=10)
ts=np.linspace(0,600,400);ret=np.exp(-.002*ts)
axs[1].plot(ts/60,ret,color=TEAL,label='Original target retained')
axs[1].plot(ts/60,1-ret,color=ORANGE,ls=':',label='Invented compensating background')
axs[1].plot(ts/60,np.ones_like(ts),color=BLUE,ls='--',label='Apparent sum stays constant')
axs[1].set(xlabel='Sealed storage time (min)',ylabel='Normalized amount / apparent response',title='A constant sum can hide a loss',ylim=(0,1.4),yticks=[0,.25,.5,.75,1.0])
axs[1].legend(loc='upper right',fontsize=9.5)
for ax in axs:grid(ax)
fig.supxlabel('Left: the lab flow model. Right: an intentionally constructed contamination counterexample.',fontsize=11,color=MUTED)
assert abs(np.exp(-.002*300)-.5488116361)<1e-9
export(fig,'u024','u024-labs-02-transport-and-storage','Recovery and hidden sample change','Three loading curves reach different plateaus despite faster approach under greater loss; a separate sealed-storage example shows original target declining while a deliberately compensating background keeps the apparent total unchanged.','*Original Lab 02 model figure. Loading uses V = 20 mL, Q = 5 mL/s, and the three stated loss rates. Storage uses k = 0.002/s; the compensating background is an invented counterexample, not a prediction that contamination exactly cancels loss. Open the image for a larger view.*')

# Lab 04: exact synthetic residuals and common new-day offset.
v=lab_code('docs/labs/04-calibration-and-uncertainty.md'); x=np.array(v['x']);y=np.array(v['y']);m=v['m'];b=v['b']
fig,axs=figure(1,2,size=(11.5,6))
axs[0].plot(x,b+m*x,color=TEAL,label='Least-squares line')
axs[0].scatter(x,y,color=ORANGE,s=45,zorder=3,label='Invented observations')
axs[0].set(xlabel='Concentration (cu)',ylabel='Response (nA)',title=f'Fitted slope: {m:.4f} nA/cu');axs[0].legend(fontsize=10)
res=np.array(v['res']);axs[1].plot(x,res,'o-',color=TEAL,label='Original residuals')
axs[1].plot(x,res+.5,'s--',color=ORANGE,label='Same scatter + 0.5 nA day offset')
axs[1].axhline(0,color=MUTED,lw=1);axs[1].axhline(.5,color=ORANGE,ls=':',lw=1)
axs[1].set(xlabel='Concentration (cu)',ylabel='Response minus original fit (nA)',title='Scatter and a shared offset',ylim=(-.3,.95))
axs[1].legend(loc='upper left',fontsize=9.5)
for ax in axs:grid(ax)
fig.supxlabel(f'The common offset creates {0.5/m:.3f} cu error under the old calibration. cu is a teaching unit.',fontsize=11,color=MUTED)
assert 0.249<.5/m<.252
export(fig,'u025','u025-labs-04-calibration-and-uncertainty','Calibration residuals and a new-day shift','The actual synthetic lab observations sit near a fitted line; a second panel separates residual scatter from the same residuals shifted by a common 0.5 nanoampere offset on a new day.','*Original Lab 04 figure calculated from the eight invented observations in the exercise. The right panel adds the task’s 0.5 nA offset without changing residual scatter; it illustrates shared bias rather than a confidence interval. Open the image for a larger view.*')

# Lab 05: actual inverse estimates instead of reusing response-vector geometry.
v=lab_code('docs/labs/05-array-design.md');fig,axs=figure(1,2,size=(11,6))
for ax,key,label in zip(axs,['diverse','nearly_parallel'],['Diverse responses','Nearly parallel responses']):
    A=v['matrices'][key]; yy=v['measure'](A,[1,2]); est=v['solve2'](A,[yy[0]+.02,yy[1]-.02]); pos=np.array([0,1])
    ax.bar(pos-.18,[1,2],width=.34,color=TEAL,label='True mixture')
    ax.bar(pos+.18,est,width=.34,color=ORANGE,label='Disturbed inverse estimate')
    ax.axhline(0,color=MUTED,lw=1);ax.set(xticks=pos,xticklabels=['Component 1','Component 2'],ylabel='Concentration (teaching units)',title=label,ylim=(-2.7,6.8))
    for p,e in zip(pos,est):ax.text(p+.18,e+(.18 if e>=0 else -.45),f'{e:.3f}',ha='center',fontsize=11)
    ax.legend(loc='upper left',fontsize=9.5);grid(ax)
fig.supxlabel('Identical response disturbances: (+0.02, −0.02). The duplicate matrix has no unique inverse.',fontsize=11,color=MUTED)
assert np.allclose(v['solve2'](v['matrices']['nearly_parallel'],[2.82,2.80]),[4.62,-2])
export(fig,'u026','u026-labs-05-array-design','The same response error creates different mixture estimates','Paired bars show the true two-component mixture and disturbed inverse estimate: the diverse matrix stays near one and two, while the nearly parallel matrix produces estimates 4.62 and minus 2.','*Original Lab 05 calculation using the exercise’s two invertible matrices, true mixture [1, 2], and response disturbance [+0.02, −0.02]. Bars are deterministic estimates, not uncertainty intervals or measured array performance. Open the image for a larger view.*')

# Lab 06: exact test outcomes, distinct from the module's tile-based split diagram.
v=lab_code('docs/labs/06-drift-and-validation.md');fig,axs=figure(1,2,size=(11.5,6))
for ax,train,test,title in [(axs[0],v['within_train'],v['within_test'],'Shared-exposure test: 100%'),(axs[1],v['future_train'],v['future_test'],'New-exposure test: 50%')]:
    pred=v['predict_nearest'](train,test); ex=np.array([r[2] for r in test]);truth=np.array([r[1] for r in test])
    ax.plot(ex,truth,'o',mfc='none',mec=TEAL,ms=13,mew=2.3,label='True class')
    ax.plot(ex,pred,'x',color=ORANGE,ms=9,mew=2,label='Nearest-neighbor prediction')
    ax.set(xlabel='Test exposure number',ylabel='Binary class',yticks=[0,1],ylim=(-.35,1.35),title=title)
    ax.legend(loc='center',fontsize=10);grid(ax)
axs[0].set(xticks=[0,2,4,6,8,10],xlim=(-.5,11.5));axs[1].set(xticks=[8,9,10,11],xlim=(7.7,11.3))
fig.supxlabel('Synthetic Part A only: an exposure fingerprint contains no transferable chemical feature.',fontsize=11,color=MUTED)
assert v['within_score']==1. and v['future_score']==.5
export(fig,'u027','u027-labs-06-drift-and-validation','Shared exposure and unseen exposure ask different questions','True class circles and nearest-neighbor crosses agree for test windows from familiar exposures, but disagree on half of the held-out future exposures in the lab’s synthetic nuisance-only dataset.','*Original Lab 06 Part A results from the exact synthetic code. Circles show true labels and crosses show predictions; repeated windows from an exposure overlap. The scores describe this constructed nuisance-only dataset, not chemical-sensor performance. Open the image for a larger view.*')

# Design studio: three assumption-to-test chains, not a prescribed hardware arrangement.
fig,ax=diagram('A correct budget still needs its assumptions tested',size=(11.5,6.6))
rows=[('Timing','Transport + response\n+ computation','Same event and\ntime reference','Timestamped input\nand output challenge',TEAL),('Uncertainty','Delivery + calibration\n+ shared effects','Valid error and\ncovariance model','Independent standards\nand crossed conditions',ORANGE),('Energy','Power × time\nin each operating state','Representative duty\nand usable energy','Logged workload\nand measured energy',BLUE)]
for y,(name,calc,ass,test,col) in zip([4.8,3.0,1.2],rows):
    ax.text(.15,y+.5,name,color=col,fontsize=14,fontweight='bold',va='center')
    box(ax,1.55,y,2.55,1.05,calc,col,11.5);box(ax,4.55,y,2.15,1.05,ass,col,11.5);box(ax,7.15,y,2.65,1.05,test,col,11.5)
    arrow(ax,(4.1,y+.53),(4.55,y+.53));arrow(ax,(6.7,y+.53),(7.15,y+.53))
for x,t in [(2.8,'BUDGET'),(5.6,'ASSUMPTION'),(8.5,'CHALLENGE')]:ax.text(x,6.0,t,ha='center',fontsize=11,color=MUTED)
export(fig,'u028','u028-docs-design-studio','Budgets, assumptions, and challenges','Three separate reasoning chains connect timing, uncertainty, and energy calculations to their assumptions and independent challenges; they describe evidence planning rather than device components.','*Original design-studio reasoning map. Each budget has assumptions that require a separate challenge; the rows are optional planning questions, not a combined hardware design or prescribed specification.*')

# Capstone: dossier gates and unfilled evidence fields.
fig,ax=diagram('Carry the evidence through the capstone',size=(11.5,7))
stages=[('1  Define','Need and\noperating range'),('2  Model','Interfaces and\nassumptions'),('3  Predict','Budgets and\nuncertainty'),('4  Compare','Independent test\nand controls'),('5  Revise','Failures and\nchanged assumptions'),('6  Defend','Reproducible record\nand bounded conclusion')]
coords=[(.15,4.4),(3.55,4.4),(6.95,4.4),(.15,2.35),(3.55,2.35),(6.95,2.35)]
for (name,sub),(x,y),col in zip(stages,coords,[TEAL,TEAL,ORANGE,ORANGE,BLUE,BLUE]):
    box(ax,x,y,2.9,1.25,name+'\n'+sub,col,12)
for start,end in [((3.05,5.0),(3.55,5.0)),((6.45,5.0),(6.95,5.0)),((3.05,2.95),(3.55,2.95)),((6.45,2.95),(6.95,2.95))]:arrow(ax,start,end)
arrow(ax,(8.4,4.4),(1.6,3.6))
ax.text(5,1.65,'Test the prediction; redesign is an allowed outcome.',ha='center',fontsize=11,color=MUTED,bbox=dict(facecolor=BG,edgecolor='none',pad=4))
for x,label in zip([.15,2.65,5.15,7.65],['Predicted: ?','Measured: ?','Uncertainty: ?','Decision: ?']):box(ax,x,.3,2.2,.75,label,PURPLE,11.5)
export(fig,'u029','u029-labs-08-capstone-studio','Capstone stages and evidence fields','Six dossier stages move from defining a need to modeling, prediction, comparison, revision, and defense, while separate blank fields distinguish predicted values, measured values, uncertainty, and decisions.','*Original capstone planning map. The question marks are fields students must fill with appropriate evidence; a prediction does not automatically become a measured value. This is a dossier workflow, not a device architecture. Open the image for a larger view.*')

# Home: three instants from the exact integrated model, rather than its full trace.
v=lab_code('docs/integrated-example.md');chamber=sensor=0.;snap={}
for step in range(1,121):
    t=step*.5;inlet=2. if 10<=t-.5<40 else 0.;rh=60. if 20<=t<40 else 50.
    chamber,sensor=v['advance'](chamber,sensor,inlet)
    code,quality=v['acquire'](sensor,rh,connected=t!=28.,overrange=t==45.)
    if t in [20,28,55]:snap[t]=(inlet,sensor,v['infer'](code,quality,rh),quality)
fig,axs=figure(1,3,size=(11.5,5.6),sharey=True)
for ax,(t,(inlet,state,estimate,q)) in zip(axs,snap.items()):
    ax.bar([0,1],[inlet,state],color=[MUTED,TEAL],width=.65)
    ax.set(xticks=[0,1],xticklabels=['Inlet now','Delayed state'],ylim=(0,2.8),title=f'{t:g} seconds')
    for x,z in enumerate([inlet,state]):ax.text(x,z+.08,f'{z:.3f}',ha='center',fontsize=12)
    status='No reported value\n(disconnected)' if estimate is None else f'Reported: {estimate:.3f} ppm\n(valid state estimate)'
    ax.text(.5,2.46,status,ha='center',fontsize=11,color=ORANGE if estimate is not None else PURPLE)
    grid(ax)
axs[0].set_ylabel('Concentration (ppm)')
fig.suptitle('The sample now, the instrument’s history, and the reported result',fontsize=16)
fig.supxlabel('Three instants in the integrated teaching model. These are synthetic values, not device data.',fontsize=11,color=MUTED)
assert snap[28][2] is None and snap[55][0]==0 and snap[55][1]>0
export(fig,'u030','u030-docs-index','Three moments in a delayed chemical measurement','Three snapshots compare current inlet concentration and delayed effective state at 20, 28, and 55 seconds; the disconnected reading at 28 seconds is explicitly unreported even though the model has a state.','*One question you will learn to answer: does the signal represent the sample now, or its recent history? These three synthetic snapshots come from the [integrated worked example](integrated-example.md); a modeled state can exist even when no valid reading is available. They are not measured device performance.*')

Path('/private/tmp/course-unique-images-20261130/results-technical.json').write_text(json.dumps(RESULTS,indent=2))
print(f'Generated {len(RESULTS)} distinct technical figures; numerical assertions passed.')
```
