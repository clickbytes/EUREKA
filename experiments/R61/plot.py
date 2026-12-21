import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path

fig, axes = plt.subplots(2,2,figsize=(9,5.6),layout='constrained')
speed, path, clock, bounds = axes.flat
t = np.linspace(0,1,2001)
for name, v, color in [('A',.5+0*t,'#006862'), ('B',np.where(t<.5,.1,.9),'#bc4625'),
                       ('Smooth',.5-.4*np.cos(np.pi*t),'#4e5899')]:
    mid = (t[1:]+t[:-1])/2
    u = np.where(mid<.5,.1,.9) if name=='B' else (v[1:]+v[:-1])/2
    speed.plot(t,v,color=color,label=name)
    path.plot(t,np.r_[0,np.cumsum(u*np.diff(t))],color=color)
    clock.plot(t,np.r_[0,np.cumsum(np.sqrt(1-u*u)*np.diff(t))],color=color)
x = .9*t
bounds.fill_between(x,1-x*.9/(1+np.sqrt(.19)),np.sqrt(1-x*x),color='#b4ddd7')
bounds.scatter([.5]*3,[.8660254,.7154387,.7950381],c=['#006862','#bc4625','#4e5899'])
speed.legend(frameon=False,ncol=3,fontsize=9)
for ax, title in zip(axes.flat,['Speed / c','Path length (ly)','Elapsed proper time (yr)','Allowed proper time (yr) at V = 0.9c']):
    ax.set_title(title,loc='left',size=11,weight='bold',color='#183348')
    ax.set_xlabel('Distance (ly)' if ax==bounds else 'Lab time (yr)')
    ax.grid(alpha=.2)
    ax.spines[['top','right']].set_visible(False)
speed.set_ylim(0,1.22)
fig.savefig(Path(__file__).resolve().parents[2]/'papers/P017/trips.png',dpi=200)
