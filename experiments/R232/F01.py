"""R232/F01 exact checks: symmetry without conservation."""
import sympy as sp

x1, x2, v1, v2, a, w, t, s = sp.symbols('x1 x2 v1 v2 a w t s', real=True)
k, lam, g, om, mu = sp.symbols('k lam gamma omega mu', positive=True)

# Law N: invariance under translations, boosts, inversion.
A = lambda X1, X2: (-k*(X1 - X2), lam*(X1 - X2)**3)
base = A(x1, x2)
for moved in (A(x1 + a, x2 + a), A(x1 + w*t, x2 + w*t)):
    assert all(sp.expand(p - q) == 0 for p, q in zip(moved, base))
assert all(sp.expand(p + q) == 0 for p, q in zip(A(-x1, -x2), base))
# Every polynomial E(v1,v2) up to degree 6 that is conserved is constant.
mons = [v1**i*v2**j for i in range(7) for j in range(7 - i)]
cs = sp.symbols(f'c0:{len(mons)}')
E = sum(c*m for c, m in zip(cs, mons))
dE = sp.diff(E, v1)*base[0] + sp.diff(E, v2)*base[1]
sol = sp.solve(sp.Poly(sp.expand(dE), x1, x2, v1, v2).coeffs(), cs, dict=True)[0]
assert sp.expand(E.subs(sol)).free_symbols <= {cs[0]}
# Negative control: with a constant force ratio a re-weighted momentum survives.
dE_lin = sp.diff(E, v1)*(-k*(x1 - x2)) + sp.diff(E, v2)*(lam*(x1 - x2))
sol = sp.solve(sp.Poly(sp.expand(dE_lin), x1, x2, v1, v2).coeffs(), cs, dict=True)[0]
assert sp.diff(E.subs(sol), v1) != 0

# One dimension: g = -(1/2) int_0^{T/2} r(t+s) ds obeys g' = r when r(t+T/2) = -r(t).
z = sp.symbols('z')
sig = lambda y: sp.cos(y) + a*sp.cos(3*y)
assert sp.simplify(sp.diff(-sp.integrate(sig(t + z), (z, 0, sp.pi))/2, t) - sig(t)) == 0
assert sp.simplify(sp.diff(-sp.integrate(sp.cos(2*(t + z)), (z, 0, sp.pi))/2, t) - sp.cos(2*t)) != 0

# Damped body: two actions.
x = sp.Function('x')(t)
v = x.diff(t)
def el(L):
    return sp.diff(sp.diff(L, v), t) - sp.diff(L, x)
L1 = sp.exp(g*t)*v**2/2
assert sp.simplify(el(L1) - sp.exp(g*t)*(v.diff(t) + g*v)) == 0
v0 = sp.symbols('v0', positive=True)
L2 = v*sp.log(v/v0) - g*x
assert sp.simplify(el(L2) - (v.diff(t)/v + g)) == 0
H2 = v*sp.diff(L2, v) - L2
assert sp.simplify(H2 - (v + g*x)) == 0

# Damped oscillator: conserved Q is time dependent.
Q = sp.exp(g*t)*(v**2 + g*x*v + om**2*x**2)/2
on = {v.diff(t): -g*v - om**2*x}
assert sp.simplify(Q.diff(t).subs(on)) == 0
H = v**2/2 + om**2*x**2/2
assert sp.simplify(H.diff(t).subs(on)) != 0
print('PASS R232 F01')
