"""R298 exact checks. One-loop thresholds, scalar-tensor relation, numbers."""
import sympy as sp

# F01: match 1/alpha continuously at each heavy mass
def b(n):
    return 11 - sp.Rational(2, 3) * n

L6, mc, mb, mt, dv = sp.symbols("L6 mc mb mt dv")
lnL = L6  # logs throughout
for n, lm in ((6, mt), (5, mb), (4, mc)):
    x = sp.Symbol("x")
    lnL = sp.solve(b(n) * (lm - lnL) - b(n - 1) * (lm - x), x)[0]
assert sp.expand(lnL - (7 * L6 + sp.Rational(2, 3) * (mc + mb + mt)) / 9) == 0
dL3 = sum(sp.diff(lnL, m) for m in (mc, mb, mt))
assert dL3 == sp.Rational(2, 9)

# F02
fA, fB = sp.symbols("fA fB")
a = lambda f: sp.expand((1 - f) * dL3 + f)
assert a(fA) == sp.Rational(2, 9) + sp.Rational(7, 9) * fA
assert sp.expand(a(fA) - a(fB) - (fA - fB) * (1 - dL3)) == 0

# F03
aS, aP, aA, aB, aE, d = sp.symbols("aS aP aA aB aE d", positive=True)
g = sp.Symbol("g")
gam = sp.solve(4 - 2 * (1 + g) * (1 + aS * aP * d**2), g)[0]
assert sp.simplify(gam - 1 + 2 * aS * aP * d**2 / (1 + aS * aP * d**2)) == 0
acc = lambda x: 1 + x * aE * d**2
eta = 2 * (acc(aA) - acc(aB)) / (acc(aA) + acc(aB))
ratio = sp.limit((1 - gam) / eta, d, 0)
assert sp.simplify(ratio - 2 * aS * aP / ((aA - aB) * aE)) == 0

# F04 numbers
df = sp.Rational(283, 100000)          # STO N1, |f_Ti - f_Pt|
da = sp.Rational(7, 9) * df
aSun, aEarth = sp.Rational(30, 100), sp.Rational(30, 100)
R = 2 * aSun / da
etamax = sp.Rational(15, 10**16) + 2 * sp.sqrt(sp.Rational(23, 10)**2 + sp.Rational(15, 10)**2) / 10**15
assert 6.9e-15 < float(etamax) < 7.1e-15
assert 270 < float(R) < 276
assert 1.8e-12 < float(R * etamax) < 2.0e-12
cass = -(sp.Rational(21, 10) - 2 * sp.Rational(23, 10)) / 10**5
assert cass == sp.Rational(25, 10**6)
assert 1.2e7 < float(cass / (R * etamax)) < 1.5e7
dh = sp.sqrt(etamax / (aEarth * da))
assert 3.2e-6 < float(dh) < 3.3e-6
x = sp.sqrt(2) * sp.Rational(2, 100) * sp.Rational(9, 7) / dh
assert 1.1e4 < float(x) < 1.2e4
# N4 cancellation needs d_g/d_h < 0; thresholds give +2/9
dg = sp.Symbol("dg")
need = sp.solve(dg + sp.Rational(93, 1000) * (1 - dg), dg)[0]
assert need < 0 < dL3
# common charge does not vanish
assert a(sp.Rational(93, 1000)) > sp.Rational(29, 100)

# Negative control: without the threshold step (Lambda_3 fixed) the
# composition factor and the ratio differ, so the 2/9 is doing work.
R0 = 2 * sp.Rational(10, 100) / df
assert not (270 < float(R0) < 276) and 65 < float(R0) < 75
print("PASS R298")
