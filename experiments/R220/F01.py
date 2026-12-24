"""R220 F01: exact checks of the quasi-invariant class."""
import sympy as sp

K = sp.symbols('K', positive=True)
A, B = sp.symbols('A B')
v = sp.Matrix(sp.symbols('v1:4'))
C = sp.Matrix(sp.symbols('C1:4'))
w = sp.sqrt(1 - K * v.dot(v))
L = -A * w + B + C.dot(v)
grad = sp.Matrix([sp.diff(L, x) for x in v])
lhs = grad - K * v * (v.dot(grad) - L)
# (*) holds with c = C and M = K B I
assert sp.simplify(lhs - C - K * B * v) == sp.zeros(3, 1)

# integrability: antisymmetric part for a general matrix M
M = sp.Matrix(3, 3, sp.symbols('M1:10'))
c = sp.Matrix(sp.symbols('c1:4'))
g = (c + M * v) / w + K * v * (v.dot(c) + v.dot(M * v)) / w**3
for i, j in ((0, 1), (0, 2), (1, 2)):
    curl = sp.diff(g[i], v[j]) - sp.diff(g[j], v[i])
    MTv = M.T * v
    claim = (M[i, j] - M[j, i]) * w**2 + K * (v[i] * MTv[j] - v[j] * MTv[i])
    assert sp.simplify(curl * w**3 - claim) == 0
# negative control: an anisotropic diagonal M fails integrability
bad = g.subs({c[0]: 0, c[1]: 0, c[2]: 0}).subs(
    {M[i, j]: (i + 1 if i == j else 0) for i in range(3) for j in range(3)})
assert sp.simplify(sp.diff(bad[0], v[1]) - sp.diff(bad[1], v[0])) != 0

# finite boost along x with exact rational Pythagorean data, K = 1
u = sp.Rational(3, 5); gam = sp.Rational(5, 4)
vx, vy, vz = v
den = 1 - u * vx
vp = sp.Matrix([(vx - u) / den, vy / (gam * den), vz / (gam * den)])
dtp = gam * den
sq = lambda a: sp.factor(1 - a.dot(a))
assert sp.simplify(sq(vp) * dtp**2 - sq(v)) == 0
# B and C terms change by B d(t'-t) + C.d(x'-x)
dxp = sp.Matrix([gam * (vx - u), vy, vz])
assert sp.simplify(vp * dtp - dxp) == sp.zeros(3, 1)
pt = {vx: sp.Rational(1, 7), vy: sp.Rational(2, 7), vz: sp.Rational(3, 7)}
Lk = L.subs(K, 1)
Delta = Lk.subs({vx: vp[0], vy: vp[1], vz: vp[2]}, simultaneous=True) * dtp - Lk
total = B * (dtp - 1) + C.dot(dxp - v)
assert sp.simplify((Delta - total).subs(pt)) == 0
# strict invariance fails when B != 0
assert sp.simplify(Delta.subs({B: 1, C[0]: 0, C[1]: 0, C[2]: 0}).subs(pt)) != 0

# K = 0: anisotropic tensor is quasi-invariant; a quartic term is not
S = sp.diag(1, 2, 3)
uu = sp.Matrix(sp.symbols('u1:4'))
L0 = lambda a: a.dot(S * a) / 2
d = sp.expand(L0(v - uu) - L0(v))
assert sp.Poly(d, *v).total_degree() == 1
q = lambda a: a.dot(a)**2
assert sp.Poly(sp.expand(q(v - uu) - q(v)), *v).total_degree() > 1
print('PASS R220 F01')
