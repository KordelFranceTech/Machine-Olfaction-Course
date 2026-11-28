# Overview figure source

Original course artwork. Extract this Python block as `overview.py` alongside the other figure scripts. Run from the repository root with Python, NumPy, and Matplotlib. See [regeneration instructions](README.md).

```python
from style import *
import re,io,contextlib

fig,ax=diagram('From molecules to a defensible decision')
labels=[('Define','What quantity?\nUnder which conditions?'),('Interact','What can change\nat the interface?'),('Measure','Which electrical\nobservable?'),('Interpret','Which calibration\nand uncertainty?'),('Challenge','What evidence would\nreject the explanation?')]
xs=[.1,2.12,4.14,6.16,8.18]
for i,((name,sub),x) in enumerate(zip(labels,xs)):
    box(ax,x,3.1,1.7,1.15,name,[TEAL,BLUE,ORANGE,PURPLE,TEAL][i],15)
    ax.text(x+.85,2.55,sub,ha='center',va='top',fontsize=11.5,linespacing=1.5)
    if i<4:arrow(ax,(x+1.7,3.68),(xs[i+1],3.68))
ax.text(5,5.2,'Each step changes what you can infer.',ha='center',fontsize=17)
ax.text(5,.85,'A useful result carries units, conditions, timing, uncertainty, and limits.',ha='center',fontsize=13,color=MUTED)
save(fig,'learning-chain','From molecules to a defensible decision','Five conceptual questions connect the measurand, interaction, electrical observation, calibrated interpretation, and independent challenge. This is a reasoning map, not a physical device layout.')

# Reuse the exact executable model already taught in the course.
text=(ROOT/'docs/integrated-example.md').read_text()
code=re.search(r'```python\n(.*?)```',text,re.S).group(1)
ns={}
with contextlib.redirect_stdout(io.StringIO()):exec(code,ns)
chamber=sensor=0.; ts=[]; cs=[]; est=[]
for step in range(1,121):
    t=step*.5; inlet=2. if 10<=t-.5<40 else 0.; rh=60. if 20<=t<40 else 50.
    chamber,sensor=ns['advance'](chamber,sensor,inlet)
    adc,quality=ns['acquire'](sensor,rh,connected=t!=28.,overrange=t==45.)
    value=ns['infer'](adc,quality,rh)
    ts.append(t);cs.append(sensor);est.append(np.nan if value is None else value)
fig,ax=figure(size=(10,6))
ax.plot([0,10,10,40,40,60],[0,0,2,2,0,0],color=MUTED,ls='--',label='Known inlet (simulation truth)')
ax.plot(ts,cs,color=TEAL,label='Delayed effective state')
ax.plot(ts,est,color=ORANGE,ls='none',marker='.',ms=4,label='Inferred state (valid readings only)')
for t,label,y in [(28,'Disconnected',2.18),(45,'Clipped current',1.2)]:
    ax.axvline(t,color=PURPLE,ls=':',lw=1.4)
    ax.annotate(label+'\nno reported value',xy=(t,cs[ts.index(t)]),xytext=(t+2,y),fontsize=11,color=PURPLE,arrowprops={'arrowstyle':'->','color':PURPLE})
ax.set(xlabel='Time (s)',ylabel='Concentration (ppm)',ylim=(-.1,2.65),xlim=(0,60),title='A valid estimate can still lag behind the inlet')
ax.legend(loc='upper left',fontsize=10);ax.grid(alpha=.4)
save(fig,'integrated-response','A valid estimate can still lag behind the inlet','Exact synthetic model from the integrated example: 2 ppm inlet pulse, 90 percent recovery, 2 and 4 second time constants. Invalid readings at 28 and 45 seconds are absent, not replaced by zero.')
assert np.isnan(est[ts.index(28)]) and np.isnan(est[ts.index(45)])
assert np.nanmax(np.abs(np.asarray(cs)-np.asarray(est)))<=ns['half_code_error_ppm']+1e-12

fig,axes=figure(1,2,size=(11,5.5),sharey=True)
t=np.linspace(0,9,901)
for ax,tau1,title in zip(axes,[2.,5.],['Matched responses','Upstream sensor responds more slowly']):
    y1=1-np.exp(-t/tau1); y2=np.where(t>=.5,1-np.exp(-np.maximum(t-.5,0)/2),0)
    crossing1=tau1*np.log(2);crossing2=.5+2*np.log(2)
    ax.plot(t,y1,color=TEAL,label=f'Upstream: τ = {tau1:g} s')
    ax.plot(t,y2,color=ORANGE,ls='--',label='Downstream: τ = 2 s')
    ax.axhline(.5,color=MUTED,ls=':',lw=1.3)
    ax.scatter([crossing1,crossing2],[.5,.5],c=[TEAL,ORANGE],s=55,zorder=4)
    ax.set(title=title,xlabel='Time (s)',xlim=(0,9),ylim=(0,1.03))
    ax.text(.5,.1,f'Threshold lag: {crossing2-crossing1:+.3f} s',transform=ax.transAxes,ha='center',fontsize=13)
    ax.legend(loc='lower right',bbox_to_anchor=(1,.18),fontsize=10);ax.grid(alpha=.3)
axes[0].set_ylabel('Normalized sensor response')
fig.suptitle('Gas arrival order and threshold-crossing order can differ',fontsize=17)
save(fig,'timing-mismatch','Gas arrival order and threshold-crossing order can differ','Analytical Lab 07 model. Gas reaches the downstream position 0.50 seconds later in both panels. With a slower upstream response, the downstream channel crosses 50 percent first; this does not imply reversed flow.')
assert abs((.5+2*np.log(2)-5*np.log(2))-(-1.57944154168))<1e-9
```
