"""Illustrate the normalized analytical extrema and the pressure cone."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

T, a, cap = 1., 4., 1.5
D = .30
speed = lambda w: w / np.sqrt(1 + w*w)
distance = lambda w: 2/a*(np.hypot(1,w)-1)
lo, hi = 0., cap
for _ in range(60):
    mid = (lo+hi)/2
    if distance(mid)+(T-2*mid/a)*speed(mid) < D:
        lo = mid
    else:
        hi = mid
W = (lo+hi)/2
P = min(cap, np.sqrt((1+D*a/2)**2-1))
dwell = (D-distance(P))/speed(P)
t = np.linspace(0,T,1001)
upper = np.minimum(np.minimum(a*t,a*(T-t)),W)
lower = np.minimum(np.minimum(a*t,P),np.maximum(0,a*(2*P/a+dwell-t)))
fig, axes = plt.subplots(1,2,figsize=(8,3),layout='constrained')
axes[0].plot(t,speed(upper),label='Maximum clock time',color='#006862')
axes[0].plot(t,speed(lower),label='Minimum clock time',color='#bc4625')
axes[0].set(xlabel='Lab time / T',ylabel='Speed / c',title='Equal-distance histories')
axes[0].legend(frameon=False,fontsize=8)
x=np.linspace(0,1,1001)
axes[1].plot(x,0*x+.25,label='Mean',color='#006862')
axes[1].plot(x,np.maximum(0,np.sqrt(.5)-x),label='Peak bound',color='#bc4625')
axes[1].set(xlabel='Position / L',ylabel='Pressure (scaled units)',title='Equal-force profiles')
axes[1].legend(frameon=False,fontsize=8)
for ax in axes:
    ax.grid(alpha=.2)
    ax.spines[['top','right']].set_visible(False)
fig.savefig(Path(__file__).resolve().parents[2]/'papers/P019/bounds.png',dpi=200)
