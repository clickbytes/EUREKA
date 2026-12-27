#!/usr/bin/env python3
"""R611 parts 3 and 4: from the nucleosynthesis ceiling to the Hubble constant.

Inputs are typed in from this lab's notes and are named where they come from:
  - allowed constant shift of v at 95 %, upper edges: experiments/R509/NOTES.md,
    table "Constant shift" (s = 1.0, and fixed baryon density in brackets);
  - slopes d ln H0 / d ln m_e: experiments/R611/SLOPES.md;
  - baseline and local H0: experiments/R611/SLOPES.md (arXiv:2503.14738 table V;
    SH0ES 73.17 +/- 0.86 as used in arXiv:2503.14454 and 2506.20707).
Pure standard library. No fit, no network run.
"""
from math import log, sqrt
import sys

H0_BASE, H0_BASE_ERR = 68.17, 0.28
H0_LOCAL, H0_LOCAL_ERR = 73.17, 0.86
GAP = H0_LOCAL - H0_BASE
SCAN_EDGE = 1.20

# slopes: BAO direction (derived), median and top of the published DESI rows, CMB alone (derived)
S_BAO, S_MED, S_TOP, S_CMB = 1.0, 1.83, 2.48, 3.18
SLOPES = {"BAO direction": S_BAO, "median published": S_MED, "largest published with DESI": S_TOP}

# (scenario, rates, helium, inputs): (upper edge with density following m_e, upper edge at fixed density), per cent
EDGES = {
    ("W", "PRIMAT", "LBT", "any"): (0.70, 0.68), ("W", "PRIMAT", "LBT", "all"): (0.37, 0.36),
    ("W", "NACRE II", "LBT", "any"): (0.68, 0.66), ("W", "NACRE II", "LBT", "all"): (0.36, 0.35),
    ("W", "PRIMAT", "PDG", "any"): (0.93, 0.76), ("W", "PRIMAT", "PDG", "all"): (0.77, 0.71),
    ("W", "NACRE II", "PDG", "any"): (1.20, 1.02), ("W", "NACRE II", "PDG", "all"): (0.76, 0.75),
    ("KSW", "PRIMAT", "LBT", "any"): (1.00, 0.97), ("KSW", "PRIMAT", "LBT", "all"): (0.43, 0.43),
    ("KSW", "NACRE II", "LBT", "any"): (0.97, 0.95), ("KSW", "NACRE II", "LBT", "all"): (0.42, 0.42),
    ("KSW", "PRIMAT", "PDG", "any"): (1.20, 1.01), ("KSW", "PRIMAT", "PDG", "all"): (0.92, 0.91),
    ("KSW", "NACRE II", "PDG", "any"): (1.20, 1.20), ("KSW", "NACRE II", "PDG", "all"): (0.91, 0.90),
}
F_QUAD = (0.58, 0.96)        # recombination shift / frozen shift, quadratic field (R509, from R496)

ok = True


def check(name, cond, shown=""):
    global ok
    ok &= bool(cond)
    print(f"{'PASS' if cond else 'FAIL'} {name}{': ' + str(shown) if shown != '' else ''}")


def dH(delta_pc, slope):
    """Rise of H0 in km/s/Mpc for a recombination shift of delta_pc per cent."""
    return H0_BASE * ((1 + delta_pc / 100) ** slope - 1)


def frac(delta_pc, slope):
    return dH(delta_pc, slope) / GAP


check("gap between the local value and the fit without a shift", abs(GAP - 5.00) < 1e-9,
      f"{GAP:.2f} +/- {sqrt(H0_BASE_ERR**2 + H0_LOCAL_ERR**2):.2f} km/s/Mpc")

# Fail condition 1 of the plan (control slope) and 2 (spread of published slopes) are tested in slopes_check.py.
check("published slopes lie between the two derived directions", S_BAO < 1.48 and S_TOP < S_CMB, "1.48 to 2.48 inside (1.0, 3.18)")

bounded = {k: v for k, v in EDGES.items() if v[0] < SCAN_EDGE}
unbounded = {k: v for k, v in EDGES.items() if v[0] >= SCAN_EDGE}
check("cells with a ceiling inside the scan", len(bounded) == 13, len(bounded))
check("cells that reach the scan edge (no ceiling from the scan)", len(unbounded) == 3, sorted(unbounded))
check("every cell without a ceiling uses PDG helium and 'any' input",
      all(k[2] == "PDG" and k[3] == "any" for k in unbounded))
check("every LBT cell has a ceiling", all(k in bounded for k in EDGES if k[2] == "LBT"))

lbt = [v[0] for k, v in bounded.items() if k[2] == "LBT"]
lbt_all = [v[0] for k, v in bounded.items() if k[2] == "LBT" and k[3] == "all"]
lbt_any = [v[0] for k, v in bounded.items() if k[2] == "LBT" and k[3] == "any"]
pdg_all = [v[0] for k, v in bounded.items() if k[2] == "PDG" and k[3] == "all"]
check("LBT helium, all inputs: ceiling range", (min(lbt_all), max(lbt_all)) == (0.36, 0.43), f"{min(lbt_all)} to {max(lbt_all)} %")
check("LBT helium, any input: ceiling range", (min(lbt_any), max(lbt_any)) == (0.68, 1.00), f"{min(lbt_any)} to {max(lbt_any)} %")
check("PDG helium, all inputs: ceiling range", (min(pdg_all), max(pdg_all)) == (0.76, 0.92), f"{min(pdg_all)} to {max(pdg_all)} %")

print("\nRise of H0 (km/s/Mpc) and share of the gap, constant shift (f = 1):")
print(f"{'shift %':>8} | " + " | ".join(f"{n:>28}" for n in SLOPES))
for d in (0.36, 0.43, 0.70, 1.00, 1.20):
    cells = " | ".join(f"{dH(d, s):>12.2f} = {100 * frac(d, s):>4.0f} % of gap" for s in SLOPES.values())
    print(f"{d:>8.2f} | {cells}" + ("   (scan edge, not a ceiling)" if d == SCAN_EDGE else ""))
print()

lo, hi = frac(min(lbt), S_BAO), frac(max(lbt), S_TOP)
check("LBT helium: share of the gap, least to most", abs(100 * lo - 4.9) < 0.1 and abs(100 * hi - 34.1) < 0.2, f"{100 * lo:.1f} % to {100 * hi:.1f} %")
check("LBT helium: rise of H0, least to most", True, f"{dH(min(lbt), S_BAO):.2f} to {dH(max(lbt), S_TOP):.2f} km/s/Mpc")
mid = frac(0.70, S_MED)
check("middle case (0.70 %, median slope)", abs(100 * mid - 17.5) < 0.2, f"{dH(0.70, S_MED):.2f} km/s/Mpc = {100 * mid:.1f} % of the gap")

# Fail condition 3 of the plan: does the upper end reach half of the gap?
check("plan fail condition 3 NOT met where a ceiling exists (upper end below half of the gap)", hi < 0.5, f"{100 * hi:.1f} % < 50 %")
edge_top = frac(SCAN_EDGE, S_TOP)
check("at the scan edge the share is still below half with published slopes", edge_top < 0.5, f"{100 * edge_top:.1f} %")
check("at the scan edge the CMB-alone slope would exceed half (why that slope is not used)", frac(SCAN_EDGE, S_CMB) > 0.5, f"{100 * frac(SCAN_EDGE, S_CMB):.1f} %")

# The shift that the whole gap would need, and how far outside the scan it lies.
need = {n: 100 * (pow(H0_LOCAL / H0_BASE, 1 / s) - 1) for n, s in SLOPES.items()}
check("shift needed for the whole gap", abs(need["largest published with DESI"] - 2.90) < 0.02 and abs(need["median published"] - 3.94) < 0.02,
      ", ".join(f"{n}: {v:.2f} %" for n, v in need.items()))
check("the whole gap needs more than twice the scan edge at every slope", min(need.values()) > 2 * SCAN_EDGE, f"{min(need.values()):.2f} > {2 * SCAN_EDGE:.2f}")

# Quadratic field: a frozen 1 % fails at the central response (R507), so the recombination shift is below f * 1 %.
q_top = F_QUAD[1] * 1.00
check("quadratic field: recombination shift stays below", abs(q_top - 0.96) < 1e-9, f"{q_top:.2f} %")
check("quadratic field: share of the gap stays below", frac(q_top, S_TOP) < 0.34, f"{dH(q_top, S_TOP):.2f} km/s/Mpc = {100 * frac(q_top, S_TOP):.1f} %")
half = [f * 0.5 for f in F_QUAD]
check("quadratic field at a frozen 0.5 %", True, f"shift {half[0]:.2f} to {half[1]:.2f} %, {dH(half[0], S_BAO):.2f} to {dH(half[1], S_TOP):.2f} km/s/Mpc = {100 * frac(half[0], S_BAO):.0f} to {100 * frac(half[1], S_TOP):.0f} % of the gap")

# Does moving the baryon density with the electron mass matter for the ceiling?
moved = max(v[0] - v[1] for v in bounded.values())
check("largest change of a ceiling from the moving baryon density", abs(moved - 0.17) < 1e-9, f"{moved:.2f} points (W, PRIMAT, PDG, any)")

# Negative controls.
check("negative control: zero shift gives zero rise", dH(0.0, S_TOP) == 0.0)
check("negative control: a local value equal to the baseline would make every share undefined, not small", H0_LOCAL != H0_BASE)
check("negative control: with the CMB-alone slope the LBT top would read 44 %, not 34 %", abs(100 * frac(1.00, S_CMB) - 43.9) < 0.3, f"{100 * frac(1.00, S_CMB):.1f} %")

print("PASS R611" if ok else "FAIL R611")
sys.exit(0 if ok else 1)
