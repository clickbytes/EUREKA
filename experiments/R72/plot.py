"""Display the exact singular limit and tested regular-prefix ratios."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
w = np.linspace(0,.22,401)
fig, ax = plt.subplots(figsize=(7.8,2.4),layout='constrained')
ax.plot(w,np.sqrt(1+6*w+w*w),label='Singular TOV exact ratio',color='#006862')
ax.plot(w,1+2.6*w,label='Empirical guard divisor',color='#bc4625')
ax.scatter([.01,.05,.10],[1.02992252573,1.14300608733,1.27176932669],
           label='Regular-center TOV prefixes',color='#183348',zorder=4)
ax.axvline(5/36,color='#777777',ls=':',label='Exact crossing 5/36')
ax.set(xlabel='Constant pressure ratio w',ylabel='Mass ratio $m_N/m$')
ax.legend(frameon=False,fontsize=8,ncol=2)
ax.grid(alpha=.2)
ax.spines[['top','right']].set_visible(False)
fig.savefig(Path(__file__).resolve().parents[2]/'papers/P025/guard.png',dpi=200)
