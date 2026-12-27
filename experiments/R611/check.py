#!/usr/bin/env python3
"""R611 parts 3 and 4: from the nucleosynthesis ceiling to the Hubble constant.

Inputs are typed in from this lab's notes and are named where they come from:
  - allowed constant shift of v at 95 %, upper edges: experiments/R509/NOTES.md,
    table "Constant shift" (s = 1.0, and fixed baryon density in brackets);
  - slopes d ln H0 / d ln m_e: experiments/R611/SLOPES.md;
  - baseline and local H0: experiments/R611/SLOPES.md (arXiv:2503.14738 table V;
    SH0ES 73.17 +/- 0.86 as used in arXiv:2503.14454 and 2506.20707).
Pure standard library. No fit, no network run.

Revised after review (experiments/R611/review.md, 2026-12-27): the lowest slope is
derived here (1.50, not 1.0); the ceiling is taken over the union of the four
neutron-proton inputs ("any"), not their intersection; the lattice-response error
is reported (KSW within one error reaches the scan edge); f is bounded by 1.
"""
from math import log, sqrt
import sys

H0_BASE, H0_BASE_ERR = 68.17, 0.28
H0_LOCAL, H0_LOCAL_ERR = 73.17, 0.86
GAP = H0_LOCAL - H0_BASE
SCAN_EDGE = 1.20

# Baseline numbers for the derived slope (round Planck-like inputs, as in slopes_check.py)
OMEGA_M, OMEGA_B, OMEGA_R, OMEGA_GAMMA, Z_DRAG = 0.1424, 0.02237, 4.18e-5, 2.47e-5, 1059.9


def gamma_rd():
    """-d ln G / d ln y for G(y) = int_0^1 c_s(x) dx / sqrt(1 + y x).

    r_d = (c/100) a_d G(y) / sqrt(omega_r), y = omega_m a_d / omega_r, with the baryon
    loading at fixed x = a/a_d unchanged (omega_b a_d fixed). Simpson's rule.
    """
    a_d = 1 / (1 + Z_DRAG)
    r_d_load = 3 * OMEGA_B * a_d / (4 * OMEGA_GAMMA)

    def G(y, n=4000):
        h = 1.0 / n
        f = lambda x: (3 * (1 + r_d_load * x)) ** -0.5 / (1 + y * x) ** 0.5
        return h / 3 * (f(0) + f(1) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, n)))

    y0, e = OMEGA_M * a_d / OMEGA_R, 1e-4
    return -(log(G(y0 * (1 + e))) - log(G(y0 * (1 - e)))) / (log(1 + e) - log(1 - e)), y0


GAMMA, Y0 = gamma_rd()
# d ln r_d = -(1 - gamma) d ln m_e - gamma d ln omega_m.  Galaxy distances fix Omega_m and h r_d:
# omega_m = Omega_m h^2, so d ln h = (1 - gamma) / (1 - 2 gamma) d ln m_e.
S_BAO_DERIVED = (1 - GAMMA) / (1 - 2 * GAMMA)
RD_SLOPE_CMB_SCALING = -(1 - GAMMA) - GAMMA          # omega_m ∝ m_e
RD_SLOPE_OMEGA_M_SQ = -(1 - GAMMA) - 2 * GAMMA       # omega_m ∝ m_e^2

# slopes: galaxy-distance direction (derived here), median and top of the published rows, CMB alone (derived)
S_BAO, S_MED, S_TOP, S_TOP_OWN, S_TOP_ALL, S_CMB = 1.50, 1.83, 2.48, 1.98, 2.71, 3.18
SLOPES = {"distance scale fixed": S_BAO, "median published": S_MED, "largest published with DESI": S_TOP}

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
check("derived: -d ln G / d ln y at the drag epoch", abs(GAMMA - 0.25) < 0.02, f"gamma = {GAMMA:.4f} at y = {Y0:.3f}")
check("derived: r_d slope under the microwave-background scaling is -1", abs(RD_SLOPE_CMB_SCALING + 1) < 1e-12, f"{RD_SLOPE_CMB_SCALING:.4f}")
check("derived: r_d slope with omega_m ∝ m_e^2 (referee: -1.249)", abs(RD_SLOPE_OMEGA_M_SQ + 1.249) < 0.01, f"{RD_SLOPE_OMEGA_M_SQ:.4f}")
check("derived: slope with Omega_m and h r_d fixed (referee: 1.50; first version of this note used 1.0)", abs(S_BAO_DERIVED - S_BAO) < 0.02, f"{S_BAO_DERIVED:.4f}")
check("published slopes: flat with DESI 1.53 to 2.48, curved 1.40 to 2.07; the derived 1.50 lies inside, not below", 1.40 < S_BAO < S_TOP < S_CMB, "two curved rows (1.40, 1.48) lie below 1.50")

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
for d in (0.68, 0.70, 0.97, 1.00, 1.20):
    cells = " | ".join(f"{dH(d, s):>12.2f} = {100 * frac(d, s):>4.0f} % of gap" for s in SLOPES.values())
    print(f"{d:>8.2f} | {cells}" + ("   (scan edge, not a ceiling)" if d == SCAN_EDGE else ""))
print()

# The neutron-proton input is one unknown number, so an upper limit uses the union over inputs ("any").
ceil_lbt = max(lbt_any)
check("LBT helium, central response: ceiling on the shift (largest 'any' entry)", ceil_lbt == 1.00, f"{ceil_lbt:.2f} %")
hi = frac(ceil_lbt, S_TOP)
check("ceiling on the rise of H0, largest published slope with DESI", abs(dH(ceil_lbt, S_TOP) - 1.70) < 0.01, f"{dH(ceil_lbt, S_TOP):.2f} km/s/Mpc = {100 * hi:.1f} % of the SH0ES gap")
check("same at the median published slope", abs(dH(ceil_lbt, S_MED) - 1.25) < 0.01, f"{dH(ceil_lbt, S_MED):.2f} km/s/Mpc = {100 * frac(ceil_lbt, S_MED):.1f} %")
check("same at the derived distance-scale slope", abs(dH(ceil_lbt, S_BAO) - 1.03) < 0.01, f"{dH(ceil_lbt, S_BAO):.2f} km/s/Mpc = {100 * frac(ceil_lbt, S_BAO):.1f} %")
check("same at the largest slope whose baseline is from the same paper (1.98)", True, f"{dH(ceil_lbt, S_TOP_OWN):.2f} km/s/Mpc = {100 * frac(ceil_lbt, S_TOP_OWN):.1f} %")
check("same at the largest published slope of all (2.71, before DESI)", abs(100 * frac(ceil_lbt, S_TOP_ALL) - 37.3) < 0.3, f"{dH(ceil_lbt, S_TOP_ALL):.2f} km/s/Mpc = {100 * frac(ceil_lbt, S_TOP_ALL):.1f} %")
check("H0 after the largest allowed rise", abs(H0_BASE + dH(ceil_lbt, S_TOP) - 69.87) < 0.01, f"{H0_BASE + dH(ceil_lbt, S_TOP):.2f} km/s/Mpc")
check("smallest 'any' ceiling with LBT (W, NACRE II)", min(lbt_any) == 0.68, f"{min(lbt_any):.2f} %: {dH(min(lbt_any), S_BAO):.2f} to {dH(min(lbt_any), S_TOP):.2f} km/s/Mpc = {100 * frac(min(lbt_any), S_BAO):.0f} to {100 * frac(min(lbt_any), S_TOP):.0f} %")
check("'all inputs' entries are an intersection, not a ceiling (kept for the record)", True, f"{min(lbt_all):.2f} to {max(lbt_all):.2f} %")

# Lattice-response error (R507 NOTES, "Response errors", joint, any input, LBT, fixed density): upper edges.
RESP = {("W", "PRIMAT"): 0.76, ("W", "NACRE II"): 0.74, ("KSW", "PRIMAT"): 1.20, ("KSW", "NACRE II"): 1.20}
check("within one error of the lattice response, Weinberg still has a ceiling", max(v for k, v in RESP.items() if k[0] == "W") < SCAN_EDGE, "0.74 to 0.76 %")
check("within one error of the lattice response, KSW reaches the scan edge (no ceiling)", all(v >= SCAN_EDGE for k, v in RESP.items() if k[0] == "KSW"), "1.20 % with both rate sets")

# Fail condition 3 of the plan: does the upper end reach half of the gap?
check("plan fail condition 3 NOT met at the central response with LBT helium (upper end below half of the gap)", hi < 0.5, f"{100 * hi:.1f} % < 50 %")
half_need = 100 * ((1 + 0.5 * GAP / H0_BASE) ** (1 / S_TOP) - 1)
check("shift at which half of the gap would be reached, largest DESI slope", abs(half_need - 1.46) < 0.02, f"{half_need:.2f} %, beyond the scan edge")
edge_top = frac(SCAN_EDGE, S_TOP)
check("at the scan edge the share is still below half with published slopes", edge_top < 0.5, f"{100 * edge_top:.1f} %")
check("at the scan edge the CMB-alone slope would exceed half (why that slope is not used)", frac(SCAN_EDGE, S_CMB) > 0.5, f"{100 * frac(SCAN_EDGE, S_CMB):.1f} %")

# The shift that the whole gap would need, and how far outside the scan it lies.
need = {n: 100 * (pow(H0_LOCAL / H0_BASE, 1 / s) - 1) for n, s in SLOPES.items()}
need["largest published of all"] = 100 * (pow(H0_LOCAL / H0_BASE, 1 / S_TOP_ALL) - 1)
check("shift needed for the whole gap", abs(need["largest published with DESI"] - 2.90) < 0.02 and abs(need["median published"] - 3.94) < 0.02
      and abs(need["largest published of all"] - 2.65) < 0.02, ", ".join(f"{n}: {v:.2f} %" for n, v in need.items()))
check("the whole gap needs more than twice the scan edge at every slope", min(need.values()) > 2 * SCAN_EDGE, f"{min(need.values()):.2f} > {2 * SCAN_EDGE:.2f}")

# Quadratic field. With LBT helium a frozen 1 % fails at the central response (R507, R509); with PDG helium one
# threshold cell passes (R509). f is at most 1 for a positive coupling (0.58 to 0.96 in the cases run; the
# referee's runs reach 0.998), so below a frozen 1 % the recombination shift is below 1 %.
F_MAX = 1.0
q_top = F_MAX * 1.00
check("quadratic field, LBT helium: recombination shift stays below", q_top == 1.00, f"{q_top:.2f} % (f <= 1)")
check("quadratic field, LBT helium: rise of H0 stays below", abs(dH(q_top, S_TOP) - 1.70) < 0.01, f"{dH(q_top, S_TOP):.2f} km/s/Mpc = {100 * frac(q_top, S_TOP):.1f} %")
check("with the sampled f = 0.96 the same line reads", True, f"{dH(0.96, S_TOP):.2f} km/s/Mpc = {100 * frac(0.96, S_TOP):.1f} %")
half = [f * 0.5 for f in F_QUAD]
check("quadratic field at a frozen 0.5 %", True, f"shift {half[0]:.2f} to {half[1]:.2f} %, {dH(half[0], S_BAO):.2f} to {dH(half[1], S_TOP):.2f} km/s/Mpc = {100 * frac(half[0], S_BAO):.0f} to {100 * frac(half[1], S_TOP):.0f} % of the gap")

# Other local values: the share depends on which one is used; the rise in km/s/Mpc does not.
for name, val, err in (("H0DN", 73.50, 0.81), ("CCHP", 70.39, 1.94)):
    g = val - H0_BASE
    check(f"against {name} {val} +/- {err}", True, f"gap {g:.2f}; the largest rise 1.70 is {100 * dH(ceil_lbt, S_TOP) / g:.0f} % of it")
check("H0DN multiplies every share by 0.938 (a fall of 6 %, not a tenth)", abs(GAP / (73.50 - H0_BASE) - 0.938) < 0.001, f"{GAP / (73.50 - H0_BASE):.3f}")
resid = (H0_LOCAL - H0_BASE - dH(ceil_lbt, S_TOP)) / sqrt(H0_BASE_ERR**2 + H0_LOCAL_ERR**2)
check("distance left to SH0ES after the largest rise, errors unchanged", abs(resid - 3.65) < 0.05, f"{resid:.2f} standard errors (before: {GAP / sqrt(H0_BASE_ERR**2 + H0_LOCAL_ERR**2):.2f})")

# Does moving the baryon density with the electron mass matter for the ceiling?
moved = max(v[0] - v[1] for v in bounded.values())
check("largest change of a ceiling from the moving baryon density", abs(moved - 0.17) < 1e-9, f"{moved:.2f} points (W, PRIMAT, PDG, any)")

# Negative controls.
check("negative control: zero shift gives zero rise", dH(0.0, S_TOP) == 0.0)
check("negative control: a local value equal to the baseline would make every share undefined, not small", H0_LOCAL != H0_BASE)
check("negative control: with the CMB-alone slope the LBT top would read 44 %, not 34 %", abs(100 * frac(1.00, S_CMB) - 43.9) < 0.3, f"{100 * frac(1.00, S_CMB):.1f} %")
check("negative control: holding omega_m fixed instead of Omega_m gives slope 1 - gamma, not 1.5", abs((1 - GAMMA) - 0.75) < 0.02, f"{1 - GAMMA:.3f}")

# Added after the referee report on P190 (review-paper.md).
# Upper edges per neutron-proton input, LBT helium, central response, moving baryon density, in per cent
# (referee's re-analysis of R509/results.json; the row 1.71 is the "any input" row of R509, 2.49 the "all inputs" row).
PER_INPUT = {1.71: (0.70, 0.68, 1.00, 0.97), 1.87: (0.59, 0.57, 0.79, 0.77),
             2.05: (0.50, 0.49, 0.64, 0.62), 2.49: (0.37, 0.36, 0.43, 0.42)}
check("every LBT ceiling is set by the lowest neutron-proton input, 1.71 MeV",
      all(max(PER_INPUT, key=lambda q: PER_INPUT[q][i]) == 1.71 for i in range(4)) and max(PER_INPUT[1.71]) == ceil_lbt,
      f"largest entry {max(PER_INPUT[1.71]):.2f} % at 1.71 MeV")
check("ceiling if the input were 2.05 MeV", abs(dH(max(PER_INPUT[2.05]), S_TOP) - 1.09) < 0.01,
      f"{max(PER_INPUT[2.05]):.2f} % -> {dH(max(PER_INPUT[2.05]), S_TOP):.2f} km/s/Mpc; at 2.49 MeV {max(PER_INPUT[2.49]):.2f} % -> {dH(max(PER_INPUT[2.49]), S_TOP):.2f}")
need_low = 100 * (pow(H0_LOCAL / H0_BASE, 1 / 1.50) - 1)  # the slope as quoted, 1.50
check("shift needed for the whole gap at the derived slope 1.50", abs(need_low - 4.83) < 0.02, f"{need_low:.2f} %")
left = H0_LOCAL - H0_BASE - dH(ceil_lbt, S_TOP)
se_free = [left / sqrt(H0_LOCAL_ERR**2 + e**2) for e in (0.69, 0.86)]
check("distance left to SH0ES with the H0 error of fits that leave the electron mass free (0.69 to 0.86)",
      abs(se_free[0] - 2.99) < 0.03 and abs(se_free[1] - 2.71) < 0.03, f"{left:.2f} km/s/Mpc = {se_free[0]:.2f} to {se_free[1]:.2f} standard errors")
check("gap with the baseline that includes supernovae (68.39)", abs((H0_LOCAL - 68.39) - 4.78) < 1e-9,
      f"{H0_LOCAL - 68.39:.2f} km/s/Mpc; rise at 1.00 % and the largest slope {68.39 * ((1 + ceil_lbt / 100) ** S_TOP - 1):.2f}")

# The slopes have their own script; run it so that this file is the single entry point.
import subprocess
from pathlib import Path
_r = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("slopes_check.py"))], capture_output=True, text=True)
_last = _r.stdout.strip().splitlines()[-1] if _r.stdout.strip() else "no output"
check("slopes_check.py passes (control slope against the published 3.23, published rows)", _r.returncode == 0 and _last == "PASS R611 slopes", _last)

print("PASS R611" if ok else "FAIL R611")
sys.exit(0 if ok else 1)
