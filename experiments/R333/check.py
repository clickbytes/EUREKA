"""R333 F01: exact checks of the closure identity and of readings that make it empty. No simulation."""
import pathlib, re
import sympy as sp
from mpmath import mp, mpf, sin, sqrt, pi, quad, findroot
mp.dps = 30
ROOT = pathlib.Path(__file__).resolve().parents[2]
STO = ROOT / "related/SPECIAL-THEORY-OF-OBJECTIVITY"

# 0. Every quotation in NOTES.md F01 is a substring of the cited line.
notes = pathlib.Path(__file__).with_name("NOTES.md").read_text(encoding="utf-8").split("\n")
n = 0
for i, s in enumerate(notes):
    m = re.match(r"- \*\*Q\d+\*\* `([^:]+):(\d+)`", s)
    if m:
        src = (STO / m[1]).read_text(encoding="utf-8").split("\n")[int(m[2]) - 1]
        # Links inside a quotation are rebased so that they work from this folder.
        quoted = notes[i + 1][4:].replace("](../../related/SPECIAL-THEORY-OF-OBJECTIVITY/docs/", "](")
        assert quoted in src, s
        n += 1
assert n == 52

# 1. Trace of G + Lambda g = kappa T gives R = 4 Lambda - kappa T (signature -+++, STO T4).
L, k, T, V = sp.symbols("Lambda kappa T_avg V", real=True)
R_avg = 4 * L - k * T                      # averaging is linear, Lambda and kappa constant
assert sp.solve(sp.Eq(R_avg, 0), L) == [k * T / 4]
assert sp.simplify(R_avg.subs(L, k * T / 4)) == 0
D = sp.symbols("DeltaLambda")
assert sp.simplify(R_avg.subs(L, k * T / 4 + D) - 4 * D) == 0      # local form: <R> = 4 DeltaLambda
# a constant vacuum term T -> T - 4V (trace) moved to Lambda -> Lambda - kappa V leaves <R> unchanged
assert sp.simplify(R_avg.subs({L: L - k * V, T: T - 4 * V}, simultaneous=True) - R_avg) == 0

# 2. FRW: R = 6(a''/a + a'^2/a^2 + k/a^2) equals rho + 4 Lambda for closed dust (8 pi G = 1).
a, u = sp.symbols("a u", positive=True)
adot2 = (1 + u) / a - u * a**2 - 1          # turnaround a = 1, Lambda = -3u, rho = 3(1+u)/a^3
addot = sp.diff(adot2, a) / 2
R = 6 * (addot / a + adot2 / a**2 + 1 / a**2)
assert sp.simplify(R - (3 * (1 + u) / a**3 - 12 * u)) == 0

# 3. Control H3: closed dust. a = sin^2(th) removes the end singularities; half history th in [0, pi/2].
def parts(uu, lo=0, hi=None):
    hi = pi / 2 if hi is None else hi
    Q = lambda x: 1 + uu + uu * x + uu * x * x            # a adot^2 = (1-a) Q(a)
    dt = lambda th: 2 * sin(th)**2 / sqrt(Q(sin(th)**2))
    return (quad(dt, [lo, hi]), quad(lambda th: sin(th)**6 * dt(th), [lo, hi]))
def intR(uu, lo=0, hi=None):                              # int R a^3 dt
    t, v = parts(uu, lo, hi)
    return 3 * (1 + uu) * t - 12 * uu * v
assert sp.expand((1 - a) * (1 + u + u * a + u * a**2) - a * adot2) == 0
ustar = findroot(lambda x: intR(x), mpf("0.9"))
assert abs(ustar - mpf("0.938")) < mpf("0.001")           # STO H3
t, v = parts(ustar)
assert abs(3 * ustar - 3 * (1 + ustar) * t / v / 4) < mpf("1e-20")   # Lambda = <T>/4
# negative control: another u does not satisfy the closure over the whole history
assert intR(mpf("0.5")) > mpf("0.1")

# 4. Empty reading A: free region. At u = 0.5 a symmetric piece around the turnaround has <R> = 0.
uu = mpf("0.5")
lo = findroot(lambda x: intR(uu, x), (mpf("0.01"), pi / 2 - mpf("0.01")), solver="anderson")
assert 0 < lo < pi / 2 and abs(intR(uu, lo)) < mpf("1e-20")
assert intR(uu) > 0 and intR(uu, mpf("1.4")) < 0          # sign change, so a root exists
assert 3 * (1 + sp.Rational(1, 3)) - 12 * sp.Rational(1, 3) == 0   # u <= 1/3: R >= 0, no region works

# 5. Empty reading B: average as a limit. Flat dust, Lambda = 0, a^3 = t^2: <rho> -> 0 = 4 Lambda.
tt, x, C = sp.symbols("tt x C", positive=True)
avg = sp.integrate(C, (x, 0, tt)) / sp.integrate(x**2, (x, 0, tt))   # int rho a^3 / int a^3
assert sp.limit(avg, tt, sp.oo) == 0

# 6. Conformal matter: closed radiation, Lambda = 0, a^2 = 1-(t-1)^2: R = 0 at every point.
s = sp.sqrt(1 - (x - 1)**2)
assert sp.simplify(6 * (sp.diff(s, x, 2) / s + (sp.diff(s, x)**2 + 1) / s**2)) == 0

# 7. Kinetic end: a^3 = t, rho = p = c/a^6; int rho a^3 dt = c ln(1/eps) diverges, volume stays finite.
e, c = sp.symbols("e c", positive=True)
assert sp.limit(sp.integrate(c / x**2 * x, (x, e, 1)), e, 0, "+") == sp.oo
assert sp.integrate(x, (x, 0, 1)) == sp.Rational(1, 2)

print("u* =", mp.nstr(ustar, 8), " region start at u=0.5: a =", mp.nstr(sin(lo)**2, 6))
print("PASS R333")
