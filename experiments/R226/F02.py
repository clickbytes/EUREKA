"""F02: traces from a Weyl variation, scaling weights, compensator countermodel."""
import sympy as sp
from common import ETA, X, check, zero

eps = sp.symbols("eps")
sig = sp.Function("sigma")(*X)
A = [sp.Function(f"A{m}")(*X) for m in range(4)]
r = range(4)
W = sp.exp(2 * eps * sig)
ginv = ETA / W
sqrtg = W ** 2
F = [[sp.diff(A[n], X[m]) - sp.diff(A[m], X[n]) for n in r] for m in r]
F2 = sum(ginv[m, m] * ginv[n, n] * F[m][n] ** 2 for m in r for n in r)
A2 = sum(ginv[m, m] * A[m] ** 2 for m in r)
divA = sum(sp.diff(sqrtg * ginv[m, m] * A[m], X[m]) for m in r) / sqrtg


def vary(L):
    return sp.simplify(sp.diff(sqrtg * L, eps).subs(eps, 0).doit())


check(vary(F2) == 0, "Maxwell is Weyl invariant in d=4")
A2flat = A2.subs(eps, 0)
check(zero(vary(A2) - 2 * sig * A2flat), "mass term has weight 2")
chi = divA.subs(eps, 0).doit()
want = 4 * chi * sum(ETA[m, m] * A[m] * sp.diff(sig, X[m]) for m in r)
check(zero(vary(divA ** 2) - want), "beta term: not Weyl invariant")

# Global dilations x->s x, A->A/s: action weights in d=4.
s = sp.symbols("s", positive=True)


def weight(nA, nd, d=4, w=1):
    return d - nA * w - nd


check(weight(2, 2) == 0 and weight(2, 0) == 2, "kinetic invariant, mass not")
d = sp.symbols("d")
w = (d - 2) / 2
check(zero(d - 2 * w - 2), "Maxwell is scale invariant in any d")
check((1 - d / 4).subs(d, 5) != 0, "but traced for d!=4")

# Proca travelling waves: the mean of A^2 over a period is positive.
th, k, mu = sp.symbols("theta k mu", positive=True)
om = sp.sqrt(k ** 2 + mu ** 2)
for eps_v in [(0, 0, 1, 0), (k / mu, om / mu, 0, 0)]:
    kk = (om, k, 0, 0)
    check(zero(sum(ETA[m, m] * kk[m] * eps_v[m] for m in r)), "transverse")
    e2 = sum(ETA[m, m] * eps_v[m] ** 2 for m in r)
    check(zero(e2 - 1), "unit spacelike")
    check(sp.integrate(sp.cos(th) ** 2, (th, 0, 2 * sp.pi)) * e2 != 0, "mean A^2")

# Conformally coupled scalar: Weyl invariance up to a divergence (profile in z).
z = sp.symbols("z")
Om = sp.Function("Omega")(z)
c = sp.Function("chi")(z)
R = -6 * sp.diff(Om, z, 2) / Om ** 3
new = Om ** 4 * (Om ** -2 * sp.diff(c / Om, z) ** 2 + R / 6 * (c / Om) ** 2)
div = -sp.diff(c ** 2 * sp.diff(Om, z) / Om, z)
check(zero(new - sp.diff(c, z) ** 2 - div), "xi=1/6")
# Negative control: without the curvature term it is not a divergence.
bad = Om ** 2 * sp.diff(c / Om, z) ** 2 - sp.diff(c, z) ** 2 - div
check(not zero(bad), "curvature term required")
print("F02 ok")
