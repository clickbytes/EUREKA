"""Independent exact checks for the R227 review. Written by the reviewer."""
import sympy as sp

r, l, G, M, a, x = sp.symbols('r ell G M a x', positive=True)
al = sp.symbols('alpha', real=True)
lap = lambda f: sp.diff(r**2*sp.diff(f, r), r)/r**2

# 1. Conserved local flux J = g - l^2 grad(div g), force not inverse square.
phi = -G*M*(1 + al*sp.exp(-r/l))/r
g = -sp.diff(phi, r)                       # radial component, inward is negative
divg = sp.diff(r**2*g, r)/r**2
J = g - l**2*sp.diff(divg, r)
assert sp.simplify(J + G*M/r**2) == 0      # Newtonian flux vector
assert sp.simplify(sp.diff(r**2*J, r)) == 0
assert sp.simplify(sp.diff(r**2*g, r).subs(al, -1)) != 0   # g itself is not conserved
# alpha = -1 is attractive: -g ~ 1 - (1+x) e^-x > 0, increasing from 0
h = 1 - (1 + x)*sp.exp(-x)
assert h.subs(x, 0) == 0 and sp.simplify(sp.diff(h, x) - x*sp.exp(-x)) == 0
assert sp.simplify(-g.subs(al, -1) - G*M*h.subs(x, r/l)/r**2) == 0
# product of masses, linear in M
assert sp.simplify(g.subs(M, 2*M) - 2*g) == 0

# 2. A three-body potential m1 m2 m3 W keeps both pair premises and breaks superposition.
P = [sp.Matrix(sp.symbols(f'x{i} y{i} z{i}', real=True)) for i in (1, 2, 3)]
m = sp.symbols('m1 m2 m3', positive=True)
d2 = lambda i, j: (P[i]-P[j]).dot(P[i]-P[j])
W = d2(0, 1)*d2(0, 2)*d2(1, 2)*sp.exp(-(d2(0, 1)+d2(0, 2)+d2(1, 2)))
U = m[0]*m[1]*m[2]*W
F = [-sp.Matrix([sp.diff(U, c) for c in P[i]]) for i in range(3)]
for k in range(3):
    assert sp.simplify(F[0][k]+F[1][k]+F[2][k]) == 0      # momentum
    assert sp.simplify(sp.diff(F[2][k]/m[2], m[2])) == 0   # free fall of body 3
same = {P[1][k]: P[0][k] for k in range(3)}              # bodies 1,2 coincide
assert all(sp.simplify(F[2][k].subs(same)) == 0 for k in range(3))
pt = dict(zip([c for p in P for c in p], [0, 0, 0, 1, 0, 0, 0, 1, 0]))
assert F[2][1].subs(pt) != 0                              # not a sum of pairs

# 3. Shell classification: residual of the exterior identity, D = 3.
k = sp.symbols('k', positive=True)
beta = sp.symbols('beta')
for V, lam in ((sp.exp(-k*r)/r - beta/k**2, sp.sinh(k*a)/(k*a)),
               (sp.cos(k*r)/r + beta/k**2, sp.sin(k*a)/(k*a))):
    sgn = 1 if V.has(sp.exp) else -1
    assert sp.simplify(lap(V) - sgn*k**2*V - beta) == 0
    W1 = sp.expand(V*r)
    prim = sp.integrate(W1, r)
    mean = (prim.subs(r, r+a) - prim.subs(r, r-a))/(2*a*r)
    rest = sp.expand((mean - lam*V).rewrite(sp.exp))
    assert sp.simplify(sp.diff(rest, r)) == 0             # differs by a constant only
# interior null for one radius only is not selective: w = r V with w(a+x)+w(a-x) = const
w = lambda t: (t - 1)**3
assert sp.simplify(sp.integrate(w(x), (x, 1-a, 1+a))) == 0
assert sp.simplify(lap(w(r)/r)) != 0

# 4. D = 4, J = |g|^(1/2) g.
q = sp.symbols('Q', positive=True)
gg = (q/r**3)**sp.Rational(2, 3)
assert sp.simplify(gg - q**sp.Rational(2, 3)/r**2) == 0
assert sp.simplify(sp.diff(r**3*gg**sp.Rational(3, 2), r)) == 0
assert sp.simplify(gg.subs(q, 2*q) - 2*gg) != 0           # not linear in the source

# 5. Milgrom eq. 23.
m1, m2 = sp.symbols('m1 m2', positive=True)
FM = sp.Rational(2, 3)*((m1+m2)**sp.Rational(3, 2) - m1**sp.Rational(3, 2) - m2**sp.Rational(3, 2))/r
assert sp.limit(FM.subs(m1, 1)/m2, m2, 0) == 1/r
assert sp.simplify(FM.subs({m1: 1, m2: 1}) - FM.subs({m1: 1, m2: 3})/3) != 0

# 6. Conversions.
delta = sp.symbols('delta')
adv = 2*sp.pi/sp.sqrt(1-delta) - 2*sp.pi                 # perigee advance per radial period
assert sp.series(adv/(2*sp.pi), delta, 0, 2).removeO() == delta/2
assert 2*sp.Rational(16, 10**12) == sp.Rational(32, 10**12)

# 7. Static signs from H.
S = sp.symbols('S', positive=True)                        # S = int |grad u|^2
assert S/2 - S == -S/2                                    # spin 0 on shell
assert -(S/2 - S) == S/2                                  # spin 1 on shell
print('PASS R227 independent review checks')
