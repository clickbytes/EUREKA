"""R232/F03 exact checks: contact laws with no additive invariant; identical pairs."""
import sympy as sp

s, c0, chi, tau = sp.symbols('s c0 chi tau', real=True)
bG = s/2*(c0**2 + 2*s**2)/(c0**2 + s**2)
bL = sp.atanh(sp.tanh(chi)/2)
for b, z in ((bG, s), (bL, chi)):
    assert b.subs(z, 0) == 0
    assert sp.simplify(b.diff(z).subs(z, 0)) == sp.Rational(1, 2)
    assert sp.simplify(b.diff(z, 2).subs(z, 0)) == 0
    assert sp.simplify(b.diff(z, 3).subs(z, 0)) != 0

# Polynomial f1,f2 up to degree 6 conserved by the Galilean law: constants only.
def invariants(b, deg=6):
    a = sp.symbols(f'a0:{deg+1}')
    d = sp.symbols(f'd0:{deg+1}')
    f = lambda c, z: sum(ci*z**i for i, ci in enumerate(c))
    eq = f(a, tau + s) + f(d, tau - s) - f(a, tau - s) - f(d, tau + b)
    num = sp.numer(sp.together(eq))
    sol = sp.solve(sp.Poly(sp.expand(num), tau, s, c0).coeffs(), a + d, dict=True)[0]
    return [sp.expand(f(c, tau).subs(sol)) for c in (a, d)]

f1, f2 = invariants(bG)
assert f1.diff(tau) == 0 and f2.diff(tau) == 0
# Negative control: a constant ratio b=s/2 keeps a re-weighted momentum.
g1, g2 = invariants(s/2)
assert g1.diff(tau) != 0 and sp.simplify(g1.diff(tau) - sp.Rational(3, 4)*g2.diff(tau)) == 0
# Lorentz law: no mass pair conserves momentum and energy at chi=atanh(3/5).
z = sp.atanh(sp.Rational(3, 5))
bz = sp.atanh(sp.Rational(3, 10))
m1, m2 = sp.symbols('m1 m2', positive=True)
dP = m1*(-sp.sinh(z)) + m2*sp.sinh(bz) - (m1*sp.sinh(z) - m2*sp.sinh(z))
dE = m2*(sp.cosh(bz) - sp.cosh(z))
assert sp.simplify(dE) != 0
ratio = sp.solve(dP, m1)[0]/m2
assert sp.N(ratio - sp.Rational(3, 4), 30) != 0

# Identical pair: odd F1 and exchange give F2=-F1, for a general odd cubic.
r, u = sp.symbols('r u')
c = sp.symbols('c0:6')
F1 = lambda r, u: c[0]*r + c[1]*u + c[2]*r**3 + c[3]*r*r*u + c[4]*r*u*u + c[5]*u**3
assert sp.expand(F1(-r, -u) + F1(r, u)) == 0
# Three identical bodies, non-pairwise force: sum does not vanish.
y = (2, -1, -1)
assert sum(y) == 0 and sum(abs(v)**2*v for v in y) == 6
# Pairwise odd force between three identical bodies does vanish.
x = sp.symbols('x0:3')
assert sp.expand(sum((x[i] - x[j])**3 for i in range(3) for j in range(3))) == 0
print('PASS R232 F03')
