"""Reproduce the two analytical figures and the tabulated clock map."""
import csv
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from model import boost, c, k, masses, moments, mp, spectrum

out = Path(__file__).parent
mpl.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False,
                     "axes.labelcolor": "#19334b", "text.color": "#19334b",
                     "svg.hashsalt": "ET", "svg.fonttype": "none"})


def export(fig, name):
    fig.tight_layout()
    for extension in ("svg", "png"):
        fig.savefig(out / f"{name}.{extension}", dpi=170, metadata={"Date": None} if extension == "svg" else {})
    svg = out / f"{name}.svg"
    svg.write_text("\n".join(line.rstrip() for line in svg.read_text().splitlines())+"\n")
    plt.close(fig)


speeds = list(map(mp.mpf, ("0", ".9", ".99", ".999", ".99999")))
temperatures = list(map(mp.mpf, (".01", ".1", "1", "10", "100")))
with (out/"clock.csv").open("w") as stream:
    writer = csv.writer(stream, lineterminator="\n")
    writer.writerow(["beta", "Gamma", *[f"theta={t}" for t in temperatures]])
    for b in speeds:
        writer.writerow([b, mp.nstr(boost(b), 12),
                         *[mp.nstr(moments(t)[0]/boost(b), 12) for t in temperatures]])

theta = np.geomspace(.01, 100, 120)
rates = np.array([float(moments(mp.mpf(float(t)))[0]) for t in theta])
fig, ax = plt.subplots(figsize=(8, 3.8))
for beta, color in zip(speeds, ("#123754", "#067f82", "#66862f", "#c45e16", "#87357e")):
    ax.loglog(theta, rates/float(boost(beta)), label=f"β = {beta}", color=color, lw=2.3)
ax.grid(alpha=.22)
ax.legend(frameon=False, loc="lower left", ncol=2, fontsize=9)
ax.set(xlabel="Proper temperature  θ = kT₀ / mc²", ylabel="Mean clock rate per lab second")
export(fig, "clock")

fig, axes = plt.subplots(1, 2, figsize=(9, 3.7))
beta = mp.mpf(".9")
temperature = mp.mpf("1e12")
for (name, mass), color in zip(masses.items(), ("#143b5b", "#bb551c", "#007c78")):
    unit = mp.mpf(mass)*c**2
    t = k*temperature/unit
    y = np.geomspace(1.00001, 1+float(80*t+10), 560)
    q = np.sqrt((y-1)*(y+1))
    fy, fq = np.array([spectrum(mp.mpf(float(x)), t, beta) for x in y], float).T
    for axis, scale, density in zip(axes, (y, q), (fy, fq)):
        axis.semilogx(scale, scale*density, color=color, lw=2, label=name)
for axis, label in zip(axes, ("y = E / mc²", "q = |p| / mc")):
    axis.set(xlabel=label, ylabel="Probability per natural log interval", ylim=(0, None))
    axis.grid(alpha=.2)
axes[1].legend(frameon=False)
export(fig, "spectra")
