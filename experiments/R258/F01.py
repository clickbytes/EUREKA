"""Exact checks for F01."""
import sympy as sp
from common import x, zero, defects

t = sp.symbols("t", positive=True)
s, v = sp.symbols("s v", positive=True)

# decaying causal kernel: relations hold
chi = sp.integrate(sp.exp(-t) * sp.exp(-s * t), (t, 0, sp.oo)).subs(s, -sp.I * x)
assert zero(chi - 1 / (1 - sp.I * x))
assert all(zero(d) for d in defects(chi))

# no CAU: two-sided kernel, pole at i, relations fail
ac = 1 / (1 + x**2)
assert zero(sp.integrate(sp.exp(-t) * sp.cos(x * t), (t, 0, sp.oo), conds="none") - ac)
assert sp.denom(ac).subs(x, sp.I) == 0
assert not zero(defects(ac)[0])

# no DEC: inverted oscillator, transform only for Im w > 1, same function up to sign
L = sp.integrate(sp.expand(sp.sinh(t).rewrite(sp.exp) * sp.exp(-(1 + v) * t)), (t, 0, sp.oo))
assert zero(L - 1 / ((1 + v) ** 2 - 1))
assert zero(L - (-1 / ((sp.I * (1 + v)) ** 2 + 1)))
assert not zero(defects(-ac)[0])

# analytic but advanced: e^{-iw tau} factor grows like e^{tau Im w}
tau = sp.symbols("tau", positive=True)
assert sp.limit(sp.Abs(sp.exp(-sp.I * (sp.I * v) * tau) / (1 + v)), v, sp.oo) == sp.oo

# short-time expansion: free charge with damping g
wp, g, y = sp.symbols("wp g y", positive=True)
K = wp**2 / g * (1 - sp.exp(-g * t))
assert K.subs(t, 0) == 0 and sp.diff(K, t).subs(t, 0) == wp**2
chiD = -wp**2 / ((sp.I * y) ** 2 + sp.I * g * sp.I * y)
assert sp.limit(y**2 * chiD, y, sp.oo) == wp**2

# passivity identity: Re[-i w chi] = Im[w chi]
u, a, b = sp.symbols("u a b", real=True)
om, ch = u + sp.I * v, a + sp.I * b
assert sp.expand(sp.re(sp.expand(-sp.I * om * ch)) - sp.im(sp.expand(om * ch))) == 0

# linear-in-lambda term forbids W >= 0 unless it vanishes
lam = sp.symbols("lam", real=True)
B, C = sp.Rational(1, 7), sp.Integer(3)
assert (lam * B + lam**2 * C).subs(lam, -B / (2 * C)) < 0

# nonlinear passive acausal gain: W = a f(T)^2/2
f = sp.Function("f")
aa = sp.symbols("aa", positive=True)
assert sp.diff(aa * f(t) ** 2 / 2, t) == f(t) * sp.diff(aa * f(t), t)
print("F01 ok")
