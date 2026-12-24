"""Draws map.svg from the rows in check.py. Optional argument: PNG preview path."""
import sys, pathlib
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
here = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import check as c

INK, MUTED, GRID = '#1a1a19', '#6b6a66', '#e4e3df'
BLUE, ORANGE, BG = '#2a78d6', '#c65318', '#fcfcfb'
plt.rcParams.update({'font.size': 11, 'svg.fonttype': 'none', 'svg.hashsalt': 'R317',
                     'font.family': 'sans-serif', 'text.color': INK})
fig, ax = plt.subplots(figsize=(9, 5.6), dpi=100)
fig.patch.set_facecolor(BG); ax.set_facecolor(BG)

def point(x, y, marker, cond, **kw):
    col = ORANGE if cond else BLUE
    ax.plot(x, y, marker, ms=9, mew=2, mec=col, mfc=BG if cond else col, ls='none', **kw)

def label(x, y, text, dx, dy, ha='left'):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords='offset points', ha=ha, va='center', fontsize=10)

r = c.ROWS
ax.text(.02, .04, 'clocks today: |du/dt| < 1.0e-16 per year (a rate, not drawn)',
        transform=ax.transAxes, fontsize=10)
point(1+r['Oklo'][0], 4e-9, 'D', True); label(1+r['Oklo'][0], 4e-9, 'Oklo 4e-9\n(u, d quarks only)', 9, -4)
def lead(x, y, text, tx, ty):
    ax.annotate(text, (x, y), xytext=(tx, ty), va='center', fontsize=10,
                arrowprops=dict(arrowstyle='-', color=MUTED, lw=.7, shrinkA=2, shrinkB=7))
point(1+r['methanol'][0], 4.2e-7, 's', False); lead(1+r['methanol'][0], 4.2e-7, 'methanol 4.2e-7', 14, 1.5e-7)
point(1+r['21 cm'][0], 3.2e-6, 'o', True); lead(1+r['21 cm'][0], 3.2e-6, 'H I 21 cm 3.2e-6 (g_p model)', 14, 2.5e-6)
ax.plot([3, 5.2], [5.3e-6]*2, color=BLUE, lw=2)
point(3, 5.3e-6, '^', False); lead(4, 5.3e-6, 'H2 quasars 5.3e-6 (3 sigma)', 14, 4e-5)
point(1091, 1.9e-2, 'P', True); label(1091, 1.9e-2, 'CMB 1.9e-2\n(electron mass alone)', -10, 3, 'right')
x = 1+r['helium'][0]
lo = c.he_range(-5)[1]
ax.plot([x, x], [lo, 7e-3], color=ORANGE, lw=6, alpha=.35, solid_capstyle='butt')
point(x, 7e-3, 'h', True)
label(x, lo, 'helium: -3.5e-3 < u < +7e-3\nbar: positive side only, for\ndeuteron response -5 to -0.41\nno bound if it is positive', 4, -38, 'right')

ax.set_xscale('log'); ax.set_yscale('log')
ax.set_xlim(.8, 2e9); ax.set_ylim(1e-11, 2e-1)
ax.set_xlabel('1 + redshift   (today on the left, nucleosynthesis on the right)')
ax.set_ylabel('allowed |u|,  u = change of ln(v/Λ) from today')
ax.grid(True, which='major', color=GRID, lw=.8); ax.minorticks_off(); ax.set_axisbelow(True)
for s in ('top', 'right'): ax.spines[s].set_visible(False)
for s in ('left', 'bottom'): ax.spines[s].set_color(MUTED)
ax.tick_params(colors=MUTED, labelcolor=INK)
key = lambda col, fc, t: Line2D([], [], marker='o', ls='none', ms=9, mew=2, mec=col, mfc=fc, label=t)
ax.legend(handles=[key(BLUE, BLUE, 'filled: fewer model inputs'), key(ORANGE, BG, 'hollow: rests on a named model input')],
          loc='center right', frameon=False, fontsize=10)
fig.tight_layout()
fig.savefig(here/'map.svg', facecolor=BG, metadata={'Date': None})
svg = here/'map.svg'
svg.write_text('\n'.join(l.rstrip() for l in svg.read_text().split('\n')))
if len(sys.argv) > 1: fig.savefig(sys.argv[1], dpi=100, facecolor=BG)
