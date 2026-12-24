"""R234/F03: exact checks for K>0."""
import sympy as sp

k, kap, x, t, v = sp.symbols("k kappa x t v", real=True)
mu, K, c = sp.symbols("mu K c", positive=True)
g = c * sp.sqrt(k**2 + kap**2)
assert sp.simplify(g * sp.diff(g, k) - c**2 * k) == 0
# negative control: k^4-type dispersion is not boost closed
h = c * (k**2 + 1)
assert sp.simplify(h * sp.diff(h, k) - c**2 * k) != 0
# covector law K g g' = k: K=0 impossible, K<0 not positive for all k
Ks, C = sp.symbols("Ks C", real=True)
sq = k**2 / Ks + C
assert sp.simplify(Ks * sp.diff(sq, k) / 2 - k) == 0
assert (Ks * h * sp.diff(h, k)).subs(Ks, 0) - k == -k
assert sq.subs({Ks: -1, C: 4, k: 3}) < 0
# trace of positive shell frequencies with distinct masses is not polynomial
s = sp.symbols("s", real=True)
tr = sp.sqrt(s**2 + 1) + sp.sqrt(s**2 + 4)
assert sp.limit(tr / s, s, sp.oo) == 2 and sp.limit(tr / s, s, -sp.oo) == -2
# invariant norm in 1+1: amplitude transforms so that int 2w|f|^2 dk is kept
m = sp.symbols("m", positive=True)
w = sp.sqrt(k**2 + m**2)
gam_ = 1 / sp.sqrt(1 - v**2)
kp = gam_ * (k - v * w)
jac, wp = sp.diff(kp, k), gam_ * (w - v * k)
pt = {v: sp.Rational(3, 5), k: 2, m: 1}
assert sp.simplify((jac - wp / w).subs(pt)) == 0
assert sp.simplify((wp / jac / w - 1).subs(pt)) == 0
assert sp.simplify((w / wp / jac - 1).subs(pt)) != 0
# no polynomial square root
a, b = sp.symbols("a b")
assert sp.solve([a**2 - 1, a * b, b**2 - 1], [a, b], dict=True) == []
# K -> 0 expansion with kappa = mu sqrt(K)
gK = sp.sqrt((k**2 + mu**2 / K) / K)
e0 = sp.symbols("e0", positive=True)
rest = sp.limit((gK - mu / K).subs(K, e0**2), e0, 0)
assert sp.simplify(rest - k**2 / (2 * mu)) == 0
# Lorentz point map leaves the Galilean phase
e = sp.symbols("e", positive=True)
gam = 1 / sp.sqrt(1 - e**2 * v**2)
phase = -(mu / e**2) * (gam * (t - e**2 * v * x) - t)
assert sp.simplify(sp.limit(phase, e, 0) - mu * (v * x - v**2 * t / 2)) == 0
# Dirac matrices: local, both signs
k1, k2, k3 = sp.symbols("k1 k2 k3", real=True)
sx = sp.Matrix([[0, 1], [1, 0]]); sy = sp.Matrix([[0, -sp.I], [sp.I, 0]]); sz = sp.diag(1, -1)
S = k1 * sx + k2 * sy + k3 * sz
H = sp.Matrix(sp.BlockMatrix([[kap * sp.eye(2), S], [S, -kap * sp.eye(2)]]))
assert sp.expand(H * H - (k1**2 + k2**2 + k3**2 + kap**2) * sp.eye(4)) == sp.zeros(4)
assert H.trace() == 0
# negative Klein-Gordon density with positive frequencies
psi = sp.exp(-sp.I * t) + sp.exp(sp.I * (sp.sqrt(8) * x - 3 * t)) / 2
assert sp.simplify(sp.diff(psi, t, 2) - sp.diff(psi, x, 2) + psi) == 0
conj = psi.subs(sp.I, -sp.I)
rho = sp.I * (conj * sp.diff(psi, t) - psi * sp.diff(conj, t))
assert sp.simplify(rho.subs({t: 0, x: sp.pi / sp.sqrt(8)})) == -sp.Rational(1, 2)
assert sp.simplify(rho.subs({t: 0, x: 0})) > 0
print("PASS F03")
