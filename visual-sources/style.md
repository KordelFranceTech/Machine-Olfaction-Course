# Shared figure style and export helper

Extract this block as `style.py` alongside the other generators. See [regeneration instructions](README.md).

```python
from pathlib import Path
import os, re, html
os.environ.setdefault('MPLCONFIGDIR','/private/tmp/course-mpl-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Rectangle, Circle
ROOT=Path(os.environ.get('CURRICULUM_ROOT',Path.cwd()))
OUT=ROOT/'docs/assets/figures'
PREVIEW=Path('/private/tmp/course-figure-previews')
OUT.mkdir(parents=True,exist_ok=True); PREVIEW.mkdir(parents=True,exist_ok=True)
BG='#0c1419'; FG='#e5edf0'; MUTED='#aebec7'; GRID='#33454e'
TEAL='#56d9c9'; ORANGE='#ffbe78'; BLUE='#8dbdff'; PURPLE='#c1a5ff'
plt.rcParams.update({'figure.facecolor':BG,'axes.facecolor':BG,'savefig.facecolor':BG,'text.color':FG,'axes.labelcolor':FG,'xtick.color':MUTED,'ytick.color':MUTED,'axes.edgecolor':GRID,'grid.color':GRID,'font.family':'DejaVu Sans','font.size':13,'axes.titlesize':16,'axes.titleweight':'bold','axes.labelsize':13,'legend.fontsize':11,'legend.facecolor':BG,'legend.edgecolor':GRID,'svg.fonttype':'none','svg.hashsalt':'course-visuals','lines.linewidth':2.5})
def figure(nrows=1,ncols=1,size=(10,5.8),**kw):
    return plt.subplots(nrows,ncols,figsize=size,layout='constrained',**kw)
def diagram(title,size=(10,5.8)):
    fig,ax=figure(size=size);ax.set(xlim=(0,10),ylim=(0,6));ax.axis('off');ax.set_title(title,pad=16);return fig,ax
def box(ax,x,y,w,h,text,color=TEAL,fontsize=13):
    ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.02,rounding_size=0.10',facecolor=BG,edgecolor=color,linewidth=1.7))
    ax.text(x+w/2,y+h/2,text,ha='center',va='center',fontsize=fontsize,color=FG)
def arrow(ax,start,end,color=MUTED,label=None):
    ax.add_patch(FancyArrowPatch(start,end,arrowstyle='-|>',mutation_scale=15,color=color,lw=1.8))
    if label:ax.text((start[0]+end[0])/2,(start[1]+end[1])/2+.15,label,ha='center',color=color,fontsize=11)
def save(fig,slug,title,description):
    fig.savefig(OUT/f'{slug}.svg',metadata={'Title':title,'Description':description,'Creator':'Original curriculum teaching figure','Date':None})
    svgpath=OUT/f'{slug}.svg'
    svg=svgpath.read_text().replace("'DejaVu Sans'", "'DejaVu Sans', Arial, sans-serif")
    svg=re.sub(r'(<svg\b[^>]*)(>)',lambda m:m.group(1)+' role="img" aria-labelledby="figure-title figure-description"'+m.group(2)+'\n<title id="figure-title">'+html.escape(title)+'</title>\n<desc id="figure-description">'+html.escape(description)+'</desc>',svg,count=1,flags=re.S)
    svgpath.write_text(svg)
    fig.savefig(PREVIEW/f'{slug}.png',dpi=120)
    plt.close(fig)
```
