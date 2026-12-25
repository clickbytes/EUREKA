"""R473: the two-parameter (d_g, d_h) free-fall fit and the numbers of the rescue table. Pure Python.
Linear, unscreened, massless-on-solar-system-scales field; charges and limits as in R468."""
import math

# charges dQ/d d_q as in R468 (all fermion masses follow v, alpha fixed)
def Qm(A, Z): return 0.093 - 0.036*A**(-1/3) - 0.020*((A-2*Z)/A)**2 - 1.4e-4*Z*(Z-1)/A**(4/3)
def Qf(A, Z): return Qm(A, Z) + 0.0017*(A-2*Z)/A + 5.5e-4*Z/A
Q = {k: Qf(A, Z) for k, (A, Z) in dict(Be=(9.012, 4), Al=(26.98, 13), Ti=(47.87, 22), Pt=(195.08, 78),
     Fe=(55.85, 26), O=(16.0, 8), Si=(28.09, 14), He=(4.0026, 2)).items()}
silica = (28.09*Q["Si"] + 32.0*Q["O"])/60.09
Q["Earth"] = 0.32*Q["Fe"] + 0.68*silica
Q["Moon"] = silica
Q["Sun"] = 0.735*(0.048 - 0.0017 + 5.5e-4) + 0.25*Q["He"] + 0.015*Q["O"]
for k, ref in (("Earth", .0810), ("Moon", .0799), ("Sun", .0533)):
    assert abs(Q[k] - ref) < 1e-4, (k, Q[k])
QE, QS, QM = Q["Earth"], Q["Sun"], Q["Moon"]
DS = QS - QE
# (name, central, sigma, charge difference, source is the Sun)
MIC = ("MICROSCOPE Ti-Pt", -1.5e-15, math.hypot(2.3e-15, 1.5e-15), Q["Ti"]-Q["Pt"], False)
BET = ("Be-Ti Sun", -3.1e-13, 4.7e-13, Q["Be"]-Q["Ti"], True)
BEA = ("Be-Al Sun", -5.2e-13, 4.0e-13, Q["Be"]-Q["Al"], True)
LLR_V = ("LLR Viswanathan", -3.8e-14, 7.1e-14, QE-QM, True)
LLR_W = ("LLR Williams", -0.8e-13, 1.3e-13, QE-QM, True)

# eta_i = alpha_source * q * dQ_i, alpha_Earth = g, alpha_Sun = g + q*DS, q = d_h - d_g, g = d_g + q*Q_E
def chi2(q, data):
    """chi^2 minimised over g (quadratic in g)."""
    a = [q*d[3] for d in data]
    b = [q*q*DS*d[3] if d[4] else 0.0 for d in data]
    den = sum((ai/d[2])**2 for ai, d in zip(a, data))
    g = 0.0 if den == 0 else sum(ai*(d[1]-bi)/d[2]**2 for ai, bi, d in zip(a, b, data))/den
    return sum(((ai*g+bi-d[1])/d[2])**2 for ai, bi, d in zip(a, b, data)), g

def fit(data, dchi2=4.0):
    best = min(chi2(i*1e-7, data)[0] for i in range(0, 3001))
    lo, hi = 1e-7, 1e-2
    while chi2(lo, data)[0] - best > dchi2: lo /= 2
    for _ in range(200):
        mid = math.sqrt(lo*hi)
        lo, hi = (mid, hi) if chi2(mid, data)[0] - best <= dchi2 else (lo, mid)
    return lo, chi2(lo, data)[1], best

print("parameters 2 (d_g, d_h); Q_Sun-Q_Earth = %.5f" % DS)
res = {}
for label, data in (("all, LLR Viswanathan", [MIC, BET, BEA, LLR_V]), ("all, LLR Williams", [MIC, BET, BEA, LLR_W]),
                    ("MICROSCOPE + Be-Ti only", [MIC, BET]), ("MICROSCOPE + LLR only", [MIC, LLR_V])):
    q, g, best = fit(data)
    res[label] = q
    print("%-24s |d_q|max=%.3e  |du/dphi|max=%.3e  g=%.2e d_g=%.3e d_h=%.3e (chi2min %.2f)"
          % (label, q, q/math.sqrt(2), g, g-q*QE, g-q*QE+q, best))
beta = res["all, LLR Viswanathan"]/math.sqrt(2)
assert 3e-5 < beta < 7e-5

# simple box limits |c|+2sigma: |q g dQ_TiPt| <= L1, |q (g+q DS) dQ| <= L
lim = lambda d: abs(d[1]) + 2*d[2]
K = min(lim(d)/abs(d[3]) for d in (BET, BEA, LLR_V))
box = math.sqrt((K + lim(MIC)/abs(MIC[3]))/abs(DS))
print("box limits: |d_q|max=%.3e, |du/dphi|max=%.3e" % (box, box/math.sqrt(2)))
print("short of 0.02 (N4) by %.0f; of 0.026 (N10) by %.0f" % (0.02/beta, 0.026/beta))
print("largest shift with N10's energy floor at m=H_rec: %.1e (N7 free field: 2.3e-6)" % (0.01*beta/0.026))
for s in (1, -1):  # region at q = 0.02*sqrt2: no g satisfies both
    q = s*0.02*math.sqrt(2)
    g_mic = lim(MIC)/abs(q*MIC[3]); g_sun = -q*DS
    assert abs(g_sun) - lim(BET)/abs(q*BET[3]) > g_mic
    print("N4 point d_q=%+.4f: MICROSCOPE |g|<%.1e, Sun needs g=%+.1e" % (q, g_mic, g_sun))

# R2: mass and range
HBARC, HBAR, YR, AU = 1.97327e-7, 6.582e-16, 3.156e7, 1.496e11
h0 = 67.4/977.8e9
hrec = h0*math.sqrt(0.315*1101**3 + 9.1e-5*1101**4)*HBAR/YR
mAU, mtop = HBARC/AU, 0.1*HBAR/YR
print("H_rec=%.2e eV (range %.1e AU); text's top mass 0.1/yr=%.2e eV (range %.1e AU); 1 AU is %.2e eV = %.1e x top"
      % (hrec, mAU/hrec, mtop, mAU/mtop, mAU, mAU/mtop))
d_heavy = 0.026*mAU/hrec
print("N10 floor at m(1 AU): d>%.1e; MICROSCOPE then needs |alpha_E|<%.1e"
      % (d_heavy, lim(MIC)/abs(MIC[3])/(math.sqrt(2)*d_heavy)))
for t in (3.7e5, 8.2e8):
    print("lifetime %.1e yr: Gamma=%.1e eV" % (t, HBAR/(t*YR)))

# R1/R3: decay self-energy at momentum 1/AU, assumed L = (mu/2) phi chi^2, massless chi, even with Gamma = m
dm2 = hrec*hrec/math.pi*math.log((mAU/hrec)**2)
print("delta m^2 / (1/AU)^2 <= %.1e" % (dm2/mAU**2))
assert dm2/mAU**2 < 1e-18

# R5: the text's own clock bound in the Sun's potential (1.0e-6 per unit U) with the Sun's charge
q = 0.02*math.sqrt(2)
rate = q*q*abs(DS)
print("d ln(v/Lambda)/dU_Sun=%.1e, over 1.0e-6 by %.0f" % (rate, rate/1.0e-6))
print("PASS R473")
