"""R489 part 1: own calculation of the N12 numbers, then mutation tests of R486. Pure Python.
Own method: phi integrated in ln a all the way to today (no adiabatic invariant)."""
import contextlib, io, math, sys, types
from pathlib import Path

H0 = 67.4/977.8e9*6.582119569e-16/3.15576e7      # eV
OM, OR, OB = 0.315, 9.1e-5, 0.049
OL = 1-OM-OR
C27 = 2/7

def run(m, k, a0=1e-6, step=0.08):
    """k = C sum q Omega. Returns (u(z=1100)/u_ini, envelope of u today/u_ini)."""
    M2 = (m/H0)**2 if m else 0.0
    N, y, p = math.log(a0), 1.0, 0.0
    Nrec = -math.log(1101); urec = None
    def f(N, y, p):
        a = math.exp(N); e2 = OM/a**3 + OR/a**4 + OL
        return p, -(3 - (3*OM/a**3 + 4*OR/a**4)/(2*e2))*p - (M2 + 3*k/a**3)/e2*y
    while N < -1e-13:
        a = math.exp(N)
        w = math.sqrt((M2 + 3*k/a**3)/(OM/a**3 + OR/a**4 + OL))
        h = min(0.01, step/max(w, 1e-9), -N)
        if urec is None: h = min(h, Nrec-N)
        k1 = f(N, y, p); k2 = f(N+h/2, y+h/2*k1[0], p+h/2*k1[1])
        k3 = f(N+h/2, y+h/2*k2[0], p+h/2*k2[1]); k4 = f(N+h, y+h*k3[0], p+h*k3[1])
        y += h/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); p += h/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); N += h
        if urec is None and N >= Nrec-1e-12: urec = y*y
    om = math.sqrt(M2 + 3*k - 2.25*(OL - OR/3))
    return urec, y*y + ((p+1.5*y)/om)**2        # E(a=1) = 1

masses = (7.4e-30, 2e-29, 5.08e-29)
free = {m: run(m, 0.0) for m in masses}
def low(m, C, c, f, dm=False):
    base = free.get(m) or free.setdefault(m, run(m, 0.0))
    r = run(m, C*((c+f)*OB + (c*0.266 if dm else 0)))
    return 100*(1-r[1]/base[1]), r[0]

print("free u(1100)/u_ini", ["%.3f" % free[m][0] for m in masses])
res = {}
for f in (45/938.9, 0.093, 0.109, 0.117):
    for c, C in ((0, .25), (C27, .25), (C27, 1.0)):
        r = [low(m, C, c, f) for m in masses]
        res[f, c, C] = r
        print("f=%.3f c=%.3f C=%.2f lowering %% %s  u_rec %s" % (f, c, C, ["%.2f" % x[0] for x in r], ["%.3f" % x[1] for x in r]))
print("dark shared, C=.25:", {round(f, 3): ["%.1f" % low(m, .25, C27, f, True)[0] for m in masses] for f in (45/938.9, .109)})
for m, C in ((6.5e-30, .25), (3.9e-30, 1.0)):
    print("at moved edge %.1e C=%.2f: %.1f %% (f=.048), %.1f %% (f=.109)" % (m, C, low(m, C, C27, 45/938.9)[0], low(m, C, C27, .109)[0]))
for C in (.25, 1.0):
    print("interior C=%.2f:" % C, ["%.1f" % low(m, C, C27, 45/938.9)[0] for m in (1e-29, 3.5e-29)])

sig = lambda shift: (shift-0.19)/0.67
print("frozen 1%%: %.3f %.3f %.3f" % (sig(1), sig(1.109), sig(1.323)))
for f in (45/938.9, 0.109):
    for m, i in ((masses[0], 0), (masses[2], 2)):
        a = res[f, 0, .25][i][1]
        print("value at z=1100 = 1%%, f=%.3f m=%.2e a=%.3f: %.2f to %.2f sigma" % (f, m, a, sig(1.109/a), sig(1.323/a)))
ud = res[45/938.9, 0, .25]; st = res[0.109, 0, .25]
assert max(x[0] for x in ud) < 2 < 3 < max(x[0] for x in st)

# ---- teeth of R486/check.py: mutate quadratic_medium.py in memory -----------------------------------
here = Path(__file__).resolve().parent.parent / "R486"
src = (here/"quadratic_medium.py").read_text(); chk = (here/"check.py").read_text()
def trial(old, new):
    s = src
    if old:
        assert old in s, old; s = s.replace(old, new, 1)
    mod = types.ModuleType("quadratic_medium"); exec(compile(s, "qm", "exec"), mod.__dict__)
    sys.modules["quadratic_medium"] = mod
    ns = {"__name__": "c"}; exec(compile(chk, "chk", "exec"), ns)
    try:
        with contextlib.redirect_stdout(io.StringIO()): ns["main"]()
        return "passes"
    except (AssertionError, ValueError): return "FAILS"
assert trial(None, None) == "passes"
for old, new in (("SIGMA_UD_MEV = 45.0", "SIGMA_UD_MEV = 60.0"), ("2.0 / 27.0", "2.0 / 29.0"),
                 ("OMEGA_B, OMEGA_DM = 0.049", "OMEGA_B, OMEGA_DM = 0.060"),
                 ("-0.0048, 0.0086", "-0.0048, 0.0095"), ("T_NU_DEC_MEV = 2.0", "T_NU_DEC_MEV = 0.3"),
                 ("Z_REC = 1100.0", "Z_REC = 900.0"), ("* (1 + c) * s * y", "* 1.0 * s * y"),
                 ("-(1 + s / 2) * p", "-1.0 * p"), ("DRIFT_BOUND = 1.04e-16", "DRIFT_BOUND = 1.3e-16"),
                 ("M_E_MEV = 0.51099895", "M_E_MEV = 0.6"), ("- 2.25 * (OMEGA_L", "- 0.0 * (OMEGA_L")):
    print("  mutation %-28s %s" % (new, trial(old, new)))

# ---- part 2 -----------------------------------------------------------------------------------------
import os, subprocess
REPO = os.environ.get("STO_REPO", "/tmp/claude-1000/s/026766386837/scratchpad/stob")  # a clone of STO, read only
HAVE = subprocess.run(["git", "-C", REPO, "cat-file", "-e", "b7ded877"], capture_output=True).returncode == 0
def show(rev, path):
    return subprocess.run(["git", "-C", REPO, "show", rev+":"+path],
                          capture_output=True, text=True, check=True).stdout
if HAVE:
    cn = types.ModuleType("cn"); src = show("b7ded877", "proofs/core_numbers.py"); exec(compile(src, "cn", "exec"), cn.__dict__)
    r = cn.n4_solar_source()
else:
    print("SKIP: no STO clone with b7ded877 (set STO_REPO); the comparison with STO's code was not made in this run")
def Q(A, Z):
    return 0.093-0.036*A**(-1/3)-0.020*((A-2*Z)/A)**2-1.4e-4*Z*(Z-1)/A**(4/3)+0.0017*(A-2*Z)/A+5.5e-4*Z/A
sil = (28.09*Q(28.09, 14)+32*Q(16, 8))/60.09
S = .735*(0.048-0.0017+5.5e-4)+.25*Q(4.0026, 2)+.015*Q(16, 8); E = .32*Q(56, 26)+.68*sil
BeTi, BeAl, TiPt = Q(9, 4)-Q(47.9, 22), Q(9, 4)-Q(27, 13), Q(47.9, 22)-Q(195.1, 78)
ross = (0.66e-15/5.9e-3, 0.61e-15/5.9e-3)
def fit(beal):
    meas = [(BeTi, -3.1e-13, 4.7e-13), (BeAl,)+beal, (E-sil, -3.8e-14, 7.1e-14)]
    dq = math.sqrt(2)*0.02
    ratios = [abs((S-E)*dq*dq*d)/(abs(v)+2*e) for d, v, e in meas]
    hard = min(0.02/math.sqrt(x) for x in ratios)
    def chi(u):
        rows = [(TiPt, 0.0, -1.5e-15, math.hypot(2.3e-15, 1.5e-15))] + [(d, d*u*(S-E), v, e) for d, v, e in meas]
        x = sum(a*(v-b)/e**2 for a, b, v, e in rows)/sum(a*a/e**2 for a, b, v, e in rows)
        return sum(((a*x+b-v)/e)**2 for a, b, v, e in rows)
    f0, f1, f2 = chi(0), chi(1e-9), chi(2e-9)
    a = (f2-2*f1+f0)/2e-18; b = (f1-f0)/1e-9-a*1e-9
    target = chi(max(0.0, -b/(2*a)))+4; lo, hi = max(0.0, -b/(2*a)), 1e-6
    for _ in range(200):
        m = (lo+hi)/2
        lo, hi = (m, hi) if chi(m) < target else (lo, m)
    return ratios, hard, math.sqrt(lo/2)
k = (cn.n10_min_coupling() if HAVE else 0.026)/1e-2  # 0.026 is the value printed in STO, N10
ivw = lambda a, b: ((a[0]/a[1]**2+b[0]/b[1]**2)/(a[1]**-2+b[1]**-2), (a[1]**-2+b[1]**-2)**-0.5)
print("Ross eta %.3g +- %.3g; printed 2.1e-13 equals 2 sigma alone %.3g; |c|+2s %.3g" % (ross+(2*ross[1], ross[0]+2*ross[1])))
for name, val in (("2012", (-5.2e-13, 4.0e-13)), ("Ross", ross), ("Ross, sign flipped", (-ross[0], ross[1])),
                  ("2012+Ross combined", ivw((-5.2e-13, 4.0e-13), ross))):
    ratios, hard, joint = fit(val)
    print("Be-Al %-20s ratios %s hard %.3g joint %.3g floor x%.0f decay %.3g" % (name,
          ["%.3g" % x for x in ratios], hard, joint, k*1e-2/hard, hard/k))
ratios, hard, joint = fit(ross)
if HAVE: assert abs(hard/r["beta_hard"]-1) < .01 and abs(joint/r["beta_joint"]-1) < .01
assert abs(k*1e-2/hard-800) < 50 and 1e-5 < hard/k < 1.5e-5

# R487: algebra of the two remarks, from the printed numbers
dw = -1.04*(-0.22-(-1.45)); print("R487 dw %.2f MeV, K(7.6 eV) %.3g, K(8.36) %.3g" % (dw, dw/7.6e-6, dw/8.36e-6))
lam, mq = 12*0.909-6*0.5, 12*(0.084+3e-4*0+0.043)-6*0.5
print("R487 E_S: %.2f Lambda %.2f m_q, sum %.2f; eq 35 sum %.2f" % (lam, mq, lam+mq, 1-lam+(-mq)))
assert abs(lam-7.9) < .05 and abs(mq+1.5) < .05 and abs(lam+mq-6.4) < .05
# R488
S_need = math.log((2.435e18/0.264)**2); print("R488 S needed %.1f, factor %.2g to %.2g; dim-3 eps^2/f %.2g GeV" % (
    S_need, math.exp(S_need-1.92), math.exp(S_need-0.96), 0.264**2/2.435e18))
assert abs(math.pi*6**.5/4-1.92) < .01
print("PASS R489")
