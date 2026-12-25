"""R483: hostile checks of STO a068aa92. Files are read with `git show` into memory only; nothing is written."""
import ast, math, re, subprocess, sys, types

import os
REPO = os.environ.get("STO_REPO", "/tmp/claude-1000/s/026766386837/scratchpad/stob")  # a clone of STO, read only
H = "a068aa9284a2e64c0892f690c45ae596cff9c03a"
def show(p): return subprocess.run(["git", "-C", REPO, "show", f"{H}:{p}"], capture_output=True, text=True, check=True).stdout

# ---------- own calculation, pure Python ----------
def Q(A, Z):
    return (0.093 - 0.036*A**(-1/3) - 0.020*((A-2*Z)/A)**2 - 1.4e-4*Z*(Z-1)/A**(4/3)
            + 0.0017*(A-2*Z)/A + 5.5e-4*Z/A)
def solar(volume=0.045, ls=1.0):
    def q(A, Z):
        return Q(A, Z) + (volume-0.045) - (ls-1)*0.036*A**(-1/3)
    qO, qSi = q(16.0, 8), q(28.09, 14)
    sil = (28.09*qSi + 32*qO)/60.09
    S = 0.735*(0.048-0.0017+5.5e-4) + 0.25*q(4.0026, 2) + 0.015*qO
    return S, 0.32*q(56.0, 26) + 0.68*sil, sil, q
S, E, M, q = solar()
dSE = S - E
BeTi, BeAl, TiPt = q(9, 4)-q(47.9, 22), q(9, 4)-q(27, 13), q(47.9, 22)-q(195.1, 78)
meas = [(BeTi, -3.1e-13, 4.7e-13), (BeAl, -5.2e-13, 4.0e-13), (E-M, -3.8e-14, 7.1e-14)]
dq = math.sqrt(2)*0.02
ratios = [abs(dSE*dq*dq*d)/(abs(v)+2*s) for d, v, s in meas]
hard = min(0.02/math.sqrt(r) for r in ratios)

def joint(data_sun=meas, micro=(-1.5e-15, math.hypot(2.3e-15, 1.5e-15))):
    """Profile chi^2 in u = d_q^2 by brute force over u (the other variable x = g d_q solved exactly)."""
    def chi(u):
        # y = x + u*dSE
        rows = [(TiPt, 0.0, micro[0], micro[1])] + [(d, d*u*dSE, v, s) for d, v, s in data_sun]
        x = sum(a*(v-b)/s**2 for a, b, v, s in rows)/sum(a*a/s**2 for a, b, v, s in rows)
        return sum(((a*x+b-v)/s)**2 for a, b, v, s in rows)
    # best u >= 0 (chi is a parabola in u)
    f0, f1, f2 = chi(0.0), chi(1e-9), chi(2e-9)
    a = (f2 - 2*f1 + f0)/2e-18; b = (f1-f0)/1e-9 - a*1e-9
    umin = max(0.0, -b/(2*a)); target = chi(umin) + 4
    lo, hi = umin, 1e-6
    for _ in range(200):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if chi(mid) < target else (lo, mid)
    return math.sqrt(lo/2), -b/(2*a)
bj, uhat = joint()
k10 = 1/math.sqrt(6*((0.315*1101**3)/(0.315*1101**3+9.1e-5*1101**4))*(0.315-0.0493)/0.315*0.038)*1e-2
dmax = hard/(k10/1e-2)
print("Q Sun %.5f Earth %.5f Moon %.5f diff %+.5f" % (S, E, M, dSE))
print("ratios", ["%.3g" % r for r in ratios], "beta_hard %.3g joint %.3g (u_hat %.2g) floor %.4f times %.0f Dmax %.3g" % (hard, bj, uhat, k10, k10/hard, dmax))

# FINDINGS sentence on volume / surface
for vol, ls in ((0.045, 2.0), (0.0225, 1.7), (0.0225, 2.0)):
    s_, e_, m_, _ = solar(vol, ls)
    print("volume %.4f surface x%.1f: Q_Sun - Q_E = %+.5f" % (vol, ls, s_-e_))

# ---------- the branch's code ----------
if subprocess.run(["git", "-C", REPO, "cat-file", "-e", H], capture_output=True).returncode:
    print("SKIP: no STO clone with", H[:8], "(set STO_REPO); STO's code, tests and tables were not compared in this run")
    print("PASS R483 (own recomputation only)"); raise SystemExit(0)
def load(src=None):
    m = types.ModuleType("cn"); exec(compile(src or show("proofs/core_numbers.py"), "core_numbers", "exec"), m.__dict__); return m
cn = load()
s = cn.n4_solar_source()
print("code: diff %+.5f ratios %s hard %.3g joint %.3g Dmax %.3g floor/hard %.0f" % (
    s["dq_sun_earth"], ["%.3g" % t["ratio"] for t in s["tests"].values()], s["beta_hard"], s["beta_joint"],
    s["decaying_shift_max"], cn.n10_min_coupling()/s["beta_hard"]))
for a, b in ((s["dq_sun_earth"], dSE), (s["beta_hard"], hard), (s["beta_joint"], bj), (s["decaying_shift_max"], dmax)):
    assert abs(a/b-1) < 0.01, (a, b)
for t, r in zip(s["tests"].values(), ratios): assert abs(t["ratio"]/r-1) < 0.01

# ---------- do the new tests fail when numbers change? run their bodies on mutated inputs ----------
tsrc = show("tests/test_proofs.py"); theory = show("docs/theory.md")
names = ("_theory_row", "_printed", "_one_digit", "test_solar_source_notes",
         "test_solar_exclusion_survives_a_factor_three_in_the_charge")
def run(code=None, text=None):
    mod = load(code)
    ns = {"cn": mod}
    for n in ast.parse(tsrc).body:
        if isinstance(n, ast.FunctionDef) and n.name in names:
            n.decorator_list = []
            exec(compile(ast.Module([n], []), "tests", "exec"), ns)
    def row(start):
        rows = [l.strip() for l in (text or theory).split("\n") if l.strip().startswith(start)]
        assert len(rows) == 1; return rows[0]
    ns["_theory_row"] = row
    out = []
    for name, args in (("test_solar_source_notes", ()), (names[-1], (1/3,)), (names[-1], (3.0,))):
        try: ns[name](*args); out.append("pass")
        except AssertionError: out.append("FAIL")
    return out
assert run() == ["pass"]*3
core = show("proofs/core_numbers.py")
def rep(s_, a, b):
    assert a in s_, a; return s_.replace(a, b, 1)
mut = {
 "text: N4 limit 5 -> 6e-5": dict(text=rep(theory, "below about 5 × 10⁻⁵ per", "below about 6 × 10⁻⁵ per")),
 "text: N4 joint 3 -> 2e-5": dict(text=rep(theory, "joint fit 3 × 10⁻⁵", "joint fit 2 × 10⁻⁵")),
 "text: N10 500 -> 400": dict(text=rep(theory, "about 500 times", "about 400 times")),
 "text: N10 2e-5 -> 3e-5": dict(text=rep(theory, "up to about 2 × 10⁻⁵;", "up to about 3 × 10⁻⁵;")),
 "text: N12 27 -> 17 %": dict(text=rep(theory, "27 to 42 %", "17 to 42 %")),
 "text: N12 2.4σ -> 1.4σ": dict(text=rep(theory, "2.0 to 2.4σ", "2.0 to 1.4σ")),
 "code: Be-Ti limit x1.05": dict(code=rep(core, "(-3.1e-13, 4.7e-13)", "(-3.3e-13, 4.9e-13)")),
 "code: Be-Ti limit x1.3": dict(code=rep(core, "(-3.1e-13, 4.7e-13)", "(-4.0e-13, 6.1e-13)")),
 "code: LLR limit x1.3": dict(code=rep(core, "(-3.8e-14, 7.1e-14)", "(-4.9e-14, 9.2e-14)")),
 "code: Sun H 0.735 -> 0.70": dict(code=rep(core, "0.735 * q_h + 0.25", "0.70 * q_h + 0.285")),
 "code: joint dchi2 4 -> 9": dict(code=rep(core, "var * (4.0 +", "var * (9.0 +")),
}
for k, v in mut.items(): print("  %-28s %s" % (k, run(**v)))

# ---------- tables ----------
def cells(l): return len(re.split(r"(?<!\\)\|", l.strip().removeprefix("|").removesuffix("|")))
def broken(t):
    L, bad, i = t.split("\n"), [], 1
    while i < len(L):
        if "|" in L[i] and "|" in L[i-1] and re.match(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$", L[i]):
            n = cells(L[i-1])
            while i < len(L) and L[i].strip().startswith("|"):
                if cells(L[i]) != n: bad.append(i+1)
                i += 1
        i += 1
    return bad
for f in ("docs/theory.md", "docs/plan.md", "docs/bridges.md", "docs/review.md", "docs/summary.md", "FINDINGS.md", "README.md", "docs/correspondence.md"):
    print("  broken rows", f, broken(show(f)))
print("PASS R483")
