"""Independent exact checks for the R292 review. No author code, no live register."""
from sympy import (Function, Matrix, Rational as R, cos, diff, integrate, pi,
                   simplify, sin, solve, sqrt, symbols, zeros)

x, t = symbols('x t')
c, w, k, a, n, ng, E, lam = symbols('c omega k a n n_g E lambda', positive=True)

# 1. K/W = k/omega and S/W = group speed, two internal oscillators, general D
g1, g2, O1, O2 = symbols('g1 g2 O1 O2', positive=True)
chi = g1**2/(O1**2 - w**2) + g2**2/(O2**2 - w**2)
D = w**2*(1 + chi) - c**2*k**2
Lbar = D*a**2/4
W = w*diff(Lbar, w) - Lbar
S = -w*diff(Lbar, k)
K = k*diff(Lbar, w)
on = {k: w*sqrt(1 + chi)/c}
assert simplify((K/W).subs(on) - (k/w).subs(on)) == 0
kw = w*sqrt(1 + chi)/c
pt = {c: 2, g1: 1, g2: 2, O1: 3, O2: 4, w: 1}
assert simplify((S/W).subs(on).subs(pt) - (1/diff(kw, w)).subs(pt)) == 0
# direct period average of the fields agrees with the averaged action
ph = k*x - w*t
U = a*sin(ph)
Q = [g*w*a*cos(ph)/(w**2 - O**2) for g, O in ((g1, O1), (g2, O2))]
en = (diff(U, t)**2 + c**2*diff(U, x)**2)/2 + sum(
    (diff(q, t)**2 + O**2*q**2)/2 for q, O in zip(Q, (O1, O2)))
avg = lambda f: integrate(f.subs(x, 0).expand(), (t, 0, 2*pi/w))*w/(2*pi)
assert simplify((avg(en) - W).subs(on).subs(pt)) == 0

# 2. F01 graded-index countermodel. As written (n fixed in x) total momentum is
#    NOT conserved. With n(X) and a dynamical label field it is.
u = Function('u')(x, t)
X = Function('X')(x, t)
nf = Function('n')


def euler(L, f):
    return (diff(L.diff(diff(f, t)), t) + diff(L.diff(diff(f, x)), x) - L.diff(f))


Lw = nf(x)**2*diff(u, t)**2/2 - diff(u, x)**2/2
dens = -Lw.diff(diff(u, t))*diff(u, x)
flux = Lw - Lw.diff(diff(u, x))*diff(u, x)
res = simplify((diff(dens, t) + diff(flux, x) + euler(Lw, u)*diff(u, x)).doit())
assert simplify(res - nf(x)*diff(nf(x), x)*diff(u, t)**2) == 0 and res != 0

Lr = (nf(X)**2*diff(u, t)**2/2 - diff(u, x)**2/2
      + diff(X, t)**2/2 - (diff(X, x) - 1)**2/2)
dens = -sum(Lr.diff(diff(f, t))*diff(f, x) for f in (u, X))
flux = Lr - sum(Lr.diff(diff(f, x))*diff(f, x) for f in (u, X))
res = diff(dens, t) + diff(flux, x) + sum(euler(Lr, f)*diff(f, x) for f in (u, X))
assert simplify(res.doit()) == 0

# 3. Mirror force by the momentum flux at a node
uu = 2*a*sin(k*x)*cos(w*t)
F = avg(c**2*diff(uu, x)**2/2)
Sinc = c**2*a**2*w*k/2
assert simplify(F - 2*k*Sinc/w) == 0

# 4. A step born INSIDE a free medium: light plus medium do not hold E/c
body = -n*E/c                      # recoil, phase index
total = 0                          # everything was at rest
light_and_medium = total - body
assert simplify(light_and_medium - n*E/c) == 0
assert light_and_medium.subs({n: R(3, 2), E: 1, c: 1}) != 1
pm = symbols('pm')
sol = solve(E*(c/ng)/c**2 + body + pm, pm)[0]     # centre at rest
assert simplify(sol - (E/c)*(n - 1/ng)) == 0

# 5. Classical ratio on average in every state is equivalent to KGN + CRL
d = 5
N = Matrix.diag(*range(d))
m = symbols('m0:25')
M = Matrix(d, d, lambda i, j: m[d*min(i, j) + max(i, j)])
H = lam*w*N
diffop = M - (k/w)*H
# expectation zero on basis states and on pairwise sums with phases 1 and i
eqs = [diffop[i, i] for i in range(d)]
eqs += [diffop[i, j] for i in range(d) for j in range(i + 1, d)]
fix = solve(eqs, list(set(M.free_symbols) & set(m)), dict=True)[0]
assert (M.subs(fix) - lam*k*N).applyfunc(simplify) == zeros(d, d)

# 6. Table I of Garrison and Chiao (quant-ph/0406222v2), typed from the preprint:
#    seven liquids: (ratio, sigma, n, 1/n_g)
rows = {
    'methanol': ('1.3281', '0.0018', '1.3275', '0.7453'),
    'acetone': ('1.3553', '0.0018', '1.3563', '0.7262'),
    'ethanol': ('1.3594', '0.0022', '1.3606', '0.7259'),
    'isopropanol': ('1.3762', '0.0020', '1.3756', '0.7175'),
    'CCl4': ('1.4614', '0.0021', '1.4581', '0.6732'),
    'toluene': ('1.4898', '0.0018', '1.4921', '0.6525'),
    'benzene': ('1.4970', '0.0021', '1.4974', '0.6475'),
}
assert len(rows) == 7
for name, v in rows.items():
    r, s, nn, inv = map(R, v)
    assert abs(r - nn) < R(17, 10)*s, name
    assert (r - inv)/s > 100, name
r, s, nn, inv = map(R, rows['benzene'])
assert 404 < (r - inv)/s < 405

# 7. Scale of the atom experiment: 4 n^2 omega_rec/2pi for Rb-87 at 780 nm
h, mass, wl = R('6.626e-34'), R('86.909')*R('1.6605e-27'), R('780e-9')
four_rec = 4*h/(2*mass*wl**2)          # Hz
assert 15000 < four_rec < 15200
assert R(156268)/four_rec > 10         # quoted caption value is ten times larger

# 8. Second round: resonant absorber beyond first order in f (w=1, f=2 gamma^2)
from sympy import I, N as num, re
wv = symbols('wv', real=True)
gam = R(1, 1000)
nfull = sqrt(1 + 2*gam**2/(1 - wv**2 - I*gam*wv))
ng_full = num(re(diff(wv*nfull, wv).subs(wv, 1)), 30)
assert abs(ng_full + 1) < R(1, 100)          # group index near -1
assert num(re(nfull.subs(wv, 1)), 30) > 0    # forward energy flux

# 9. Second round: tied body. With the material undisturbed (xi = 0, at rest)
#    the pseudomomentum has no rate, while the tie pushes the body.
xi = Function('xi')(t)
pxi = Function('p')(t)
slope = Function('s')(t)                     # d xi/dx at the tied point
Kdot = diff(-pxi*slope, t)
assert Kdot.subs({diff(slope, t): 0, slope: 0}).doit() == 0
kap, Rb, y = symbols('kappa R y')
assert (-diff(kap*(Rb - y)**2/2, Rb)).subs({Rb: 1, y: 0, kap: 1}) != 0

# 10. Second round: emitted inside, all three parts add to zero
atom, light, medium = -n*E/c, E/(c*ng), (E/c)*(n - 1/ng)
assert simplify(atom + light + medium) == 0

print('PASS R292 independent review')
