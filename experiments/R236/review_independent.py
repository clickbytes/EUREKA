"""R236 independent reviewer checks (derived before reading the author's notes)."""
from sympy import (Matrix, Rational, cos, diag, diff, expand, factor, log,
                   simplify, solve, sqrt, symbols, Function, limit, oo)

# (a) 2+1: L = -F^2/4 - V(X), V = lam X^3, X = A^2 = a.a - phi^2
phi, a1, a2, lam, rho = symbols("phi a1 a2 lam rho", real=True)
X = a1**2 + a2**2 - phi**2
V = lam*X**3
# E-L for phi: div E - dV/dphi = 0 ; H density on shell = V - phi dV/dphi
assert expand(V - phi*diff(V, phi) - lam*X**2*(a1**2 + a2**2 + 5*phi**2)) == 0
# the constraint is not monotone in phi: several phi solve it for one (a, div E)
c = diff(V, phi).subs({a1: 1, a2: 0, lam: 1})          # -6 phi (1-phi^2)^2
from sympy import Poly
assert len(Poly(c + Rational(1, 2), phi).real_roots()) == 3
# second-class bracket d^2V/dphi^2 vanishes on X = 0 and on a^2 = 5 phi^2
assert factor(diff(V, phi, 2) - 6*lam*X*(5*phi**2 - a1**2 - a2**2)) == 0
# characteristic cone about a constant background: det(-k^2 + k k_low - M)
w, q = symbols("omega q", real=True)
eta = diag(-1, 1, 1)


def roots_w(A_up):
    A_low = eta*A_up
    x = (A_low.T*A_up)[0]
    M = 2*3*lam*x**2*eta**0 + 4*6*lam*x*A_up*A_low.T
    k_up = Matrix([w, q, 0])
    k_low = eta*k_up
    k2 = (k_low.T*k_up)[0]
    K = -k2*eta**0 + k_up*k_low.T - M
    return solve(factor(K.det()), w)


def speed2(A_up):
    out = set()
    for s in roots_w(A_up):
        out.add(simplify(limit((s/q)**2, q, oo)))
    return out


space = speed2(Matrix([0, 1, 0]))
time = speed2(Matrix([1, 0, 0]))
assert 5 in {simplify(v) for v in space}                 # superluminal, v^2 = 5
assert Rational(1, 5) in {simplify(v) for v in time}     # subluminal, v^2 = 1/5

# scale-free analytic terms A^p d^s in d spacetime dimensions: p(d-2)/2 + s = d


def terms(d):
    out = []
    for s in range(0, d + 1):
        num = 2*(d - s)
        if num % (d - 2) == 0 and num//(d - 2) >= 2:
            out.append((num//(d - 2), s))
    return out


assert (6, 0) in terms(3) and (4, 0) in terms(4)
assert terms(5) == [(2, 2)]
assert set(terms(6)) == {(3, 0), (2, 2)}   # no Lorentz scalar A^3 for one vector
assert all(terms(d) == [(2, 2)] for d in range(7, 40))
# negative control: d=3 allows non-quadratic terms
assert len(terms(3)) > 1

# (b) circle stability for force r^(1-D): 3V'/r + V'' = (4-D) r^-D
r = symbols("r", positive=True)
for D in range(1, 9):
    dV = r**(1 - D)
    assert simplify(3*dV/r + diff(dV, r) - (4 - D)*r**(-D)) == 0

# (c) D=4 radial s-wave: -u'' + (3/4 - Z)/r^2 u ; limit point iff 3/4 - Z >= 3/4
Z = symbols("Z", real=True)
assert solve(Rational(3, 4) - Z - Rational(3, 4), Z) == [0]

# (e) Newtonian limit of Einstein gravity: R_00 = kappa rho (n-3)/(n-2)
n = symbols("n")
coeff = 1 - 1/(n - 2)
assert simplify(coeff - (n - 3)/(n - 2)) == 0 and coeff.subs(n, 3) == 0
# Brans-Dicke in 2+1: linear wave psi(t-x) gives R_ab = d_a d_b psi / phi0
t, x, y = symbols("t x y")
psi = Function("psi")(t - x)
box = -diff(psi, t, 2) + diff(psi, x, 2) + diff(psi, y, 2)
assert simplify(box) == 0
assert simplify(diff(psi, t, 2)) != 0      # R_tt is not zero: curvature wave
print("PASS R236 independent review")

# ---------------- second round (2026-12-24) ----------------
from sympy import atan, besselk, cosh, exp, pi, series, sinh, tanh, N

# pair, lower half: 1+1 metric-only scalar equation R = k T gives attraction.
# g00 = -(1+2 Phi), g11 = 1; Ricci scalar computed from the metric.
tt, xx, k, rho = symbols("t x kappa rho", real=True)
Phi = Function("Phi")(xx)
coords = [tt, xx]
g = diag(-(1 + 2*Phi), 1)
gi = g.inv()
G = [[[sum(gi[a, d]*(diff(g[d, b], coords[c]) + diff(g[d, c], coords[b])
       - diff(g[b, c], coords[d])) for d in range(2))/2 for c in range(2)]
       for b in range(2)] for a in range(2)]
Ric = Matrix(2, 2, lambda b, c: sum(
    diff(G[a][b][c], coords[a]) - diff(G[a][b][a], coords[c])
    + sum(G[a][a][d]*G[d][b][c] - G[a][c][d]*G[d][b][a] for d in range(2))
    for a in range(2)))
scalar = simplify(sum(gi[i, j]*Ric[i, j] for i in range(2) for j in range(2)))
eps = symbols("epsilon")
lin = diff(scalar.subs(Phi, eps*Phi).doit(), eps).subs(eps, 0)
assert simplify(lin + 2*diff(Phi, xx, 2)) == 0      # R = -2 Phi''
# dust: T = -rho, so Phi'' = k rho/2 > 0: constant pull towards a mass, grows with mass
sol = solve(lin - k*(-rho), diff(Phi, xx, 2))[0]
assert simplify(sol - k*rho/2) == 0

# side claim: R^3 x S^1, point charge. Near the charge U -> -2 Z R/rho^2 for every R>0.
Z, R0, r, y, h = symbols("Z R r y h", positive=True)
U = -Z/(h*r)*sinh(h*r/R0)/(cosh(h*r/R0) - cos(h*y/R0))
assert simplify((U*h**2).series(h, 0, 2).removeO().subs(h, 0) + 2*Z*R0/(r**2 + y**2)) == 0
# matter confined to y=0 while the field fills the circle: still ~ 1/r^2 at short range
U0 = -Z/r/tanh(r/(2*R0))
assert limit(r**2*U0, r, 0) == -2*Z*R0

# D=1 counterexample to theorem 2: L = f(X) E^2/2, f = 1 - c tanh X, X = a^2 - phi^2
c, a, ph, E = symbols("c a phi E", real=True)
f = 1 - c*tanh(a**2 - ph**2)
dL_dphi = diff(f, ph)*E**2/2                 # constraint: d_x(f E) = -dL/dphi
H = f*E**2/2 + ph*dL_dphi                    # after parts: f E^2/2 - phi d_x(f E)
want = E**2*((1 - c*tanh(a**2 - ph**2))/2 + c*ph**2/cosh(a**2 - ph**2)**2)
assert simplify((H - want).rewrite(exp)) == 0

# scale-free counting for the FR06 sentence: nothing beyond quadratic for n>=7, n=5
assert all(terms(d) == [(2, 2)] for d in [5] + list(range(7, 60)))
print("PASS R236 independent review, second round")
