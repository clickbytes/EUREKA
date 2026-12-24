"""R290/F01 exact checks: the exponential law."""
import sympy as sp

t, s, x = sp.symbols("t s x", nonnegative=True)
G = sp.symbols("G", positive=True)
S = lambda u: sp.exp(-G * u)
assert sp.simplify(S(t + s) - S(t) * S(s)) == 0
# Weibull breaks memorylessness
W = lambda u: sp.exp(-u**2)
assert sp.simplify(W(2) - W(1) * W(1)) != 0
# mixture of two rates breaks it
M = lambda u: (sp.exp(-u) + sp.exp(-2 * u)) / 2
assert sp.simplify(M(2) - M(1)**2) != 0
# two-way jumps: fixed kernel (semigroup), not exponential
K = lambda u: sp.Matrix([[1 + sp.exp(-2 * G * u), 1 - sp.exp(-2 * G * u)],
                         [1 - sp.exp(-2 * G * u), 1 + sp.exp(-2 * G * u)]]) / 2
assert (K(t) * K(s) - K(t + s)).applyfunc(sp.expand) == sp.zeros(2)
p = lambda u: K(u)[0, 0]
assert sp.simplify(p(t + s) - p(t) * p(s)) != 0
# shift model: overlap is exactly exp(-G t/2)
tp = sp.symbols("tp", positive=True)
a = sp.integrate(G * sp.exp(-G * x / 2) * sp.exp(-G * (x - tp) / 2), (x, tp, sp.oo))
assert sp.simplify(a - sp.exp(-G * tp / 2)) == 0
# Cauchy density: |E| times density has a divergent integral
E = sp.symbols("E", positive=True)
assert sp.limit(sp.integrate(E / (E**2 + sp.Rational(1, 4)), (E, 0, x)), x, sp.oo) == sp.oo
# two-state model does not factorise
assert sp.cos(sp.pi / 2) != sp.cos(sp.pi / 4)**2
print("PASS F01")
