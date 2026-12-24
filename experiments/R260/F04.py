"""R260 F04 exact checks: long range, gauge field, dimension, explicit breaking."""
import sys
from fractions import Fraction as Fr
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sympy as sp
from spins import heisenberg

k, rho, chi, q, lam, v, e = sp.symbols("k rho chi q lambda v e", positive=True)
w2 = lambda U: rho*k**2*(1/chi + U)
assert sp.limit(w2(4*sp.pi*q**2/k**2), k, 0) == 4*sp.pi*q**2*rho          # plasmon
assert sp.limit(w2(2*sp.pi*q**2/k)/k, k, 0) == 2*sp.pi*q**2*rho           # 2D: gapless
assert sp.limit(w2(sp.Integer(5))/k**2, k, 0) == rho*(1/chi + 5)          # short range

# abelian Higgs, temporal gauge: potential matrix in (A1,A2,A3,pi,sigma)
m = e*v
# potential (1/2) u^dagger H u in u = (A1, A2, A3, pi, sigma); |k pi + i m A3|^2 couples A3 and pi
H = sp.diag(k**2 + m**2, k**2 + m**2, m**2, k**2, k**2 + 2*lam*v**2)
H[2, 3], H[3, 2] = -sp.I*m*k, sp.I*m*k
z3, zp = sp.symbols("z3 zp")
u = sp.Matrix([z3, zp])
ubar = sp.Matrix([sp.Symbol("w3"), sp.Symbol("wp")])                       # conjugates
assert sp.expand((ubar.T*H[2:4, 2:4]*u)[0]
                 - (k*zp + sp.I*m*z3)*(k*ubar[1] - sp.I*m*ubar[0])) == 0
ev = H.eigenvals()
expect = {k**2 + m**2: 3, k**2 + 2*lam*v**2: 1, sp.Integer(0): 1}
x = sp.Symbol("x")
want = 1
for val, mult in expect.items():
    want *= (x - val)**mult
assert sp.expand(H.charpoly(x).as_expr() - want) == 0
assert H.subs(e, 0)[3, 3] == k**2                                          # angle mode returns
assert 2 + 2 == sum(expect.values()) - 1

# dimension: infrared integral of k^(D-1)/k^2 from d to 1
d = sp.Symbol("d", positive=True)
ints = {D: sp.integrate(k**(D - 3), (k, d, 1)) for D in (1, 2, 3)}
assert sp.limit(ints[1], d, 0) == sp.oo and sp.limit(ints[2], d, 0) == sp.oo
assert sp.limit(ints[3], d, 0) == 1                                        # no conclusion
# tanh x <= x
y = sp.Symbol("y")
assert sp.simplify((y - sp.tanh(y)).diff(y) - sp.tanh(y)**2) == 0

# ferromagnet in a field: magnon energy h + J(1-cos k) for S=1/2 on a ring
N, J, h = 4, 2, 3
bonds = [(i, (i + 1) % N, J) for i in range(N)]
up = (1,)*N
sz = lambda st: sum(Fr(1, 2) if b else Fr(-1, 2) for b in st)
e0 = heisenberg({up: 1}, bonds)[up] - h*sz(up)
flip = lambda i: tuple(0 if j == i else 1 for j in range(N))
for sign, cos in ((1, 1), (-1, -1)):                                       # k = 0, pi
    psi = {flip(i): sign**i for i in range(N)}
    out = heisenberg(psi, bonds)
    for st, a in psi.items():
        assert out.get(st, 0) - h*sz(st)*a - e0*a == (h + J*(1 - cos))*a
print("ok F04")
