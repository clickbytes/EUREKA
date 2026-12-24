"""Independent exact checks for the R287 review. Imports no author code and reads no live register."""
import json
import pathlib
import subprocess

import sympy as sp

R = sp.Rational
root = pathlib.Path(__file__).resolve().parents[2]

# 1. Complementary minors: det(M^-1)_12 = (-1)^m det M_12 / det M, for m = 2 and m = 3
for M in (sp.Matrix([[2, 1, 0, 3], [1, 1, 4, 0], [0, 2, 1, 1], [5, 0, 1, 2]]),
          sp.Matrix(6, 6, lambda i, j: R((i * i + 3 * j + i * j) % 7, 1 + (i + j) % 3) + (5 if i == j else 0))):
    m = M.rows // 2
    assert M.det() != 0
    assert M.inv()[:m, m:].det() == (-1)**m * M[:m, m:].det() / M.det()

# 2. x'' = P x' + T x with constant coefficients: det M = exp(tr P * L)
a, b, c, d, L = sp.symbols('a b c d L')
P = sp.Matrix([[a, b], [c, d]])
gen = sp.Matrix(sp.BlockMatrix([[sp.zeros(2), sp.eye(2)], [sp.zeros(2), P]]))
assert gen.trace() == a + d          # Liouville: d ln det M = tr(generator)

# 3. Screen areas and k.xi: with k.xi != 0 the area depends on the observer
eta = sp.diag(-1, 1, 1, 1)
dot = lambda x, y: sp.simplify((x.T * eta * y)[0])
k = sp.Matrix([1, 0, 0, 1])

def screen_area2(u, x1, x2):
    """Squared area of the projection of x1, x2 on the plane orthogonal to u and k."""
    w = -dot(k, u)
    n = k / w - u                   # unit propagation direction seen by u
    proj = lambda x: x + dot(u, x) * u - dot(n, x) * n
    y1, y2 = proj(x1), proj(x2)
    return sp.simplify(sp.Matrix([[dot(y1, y1), dot(y1, y2)], [dot(y2, y1), dot(y2, y2)]]).det())

u0 = sp.Matrix([1, 0, 0, 0])
u1 = sp.Matrix([R(5, 4), R(3, 4), 0, 0])
assert dot(u1, u1) == -1
e1, e2 = sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0])
assert screen_area2(u0, e1, e2) == screen_area2(u1, e1, e2) == 1      # k.xi = 0
bad = e1 + sp.Matrix([R(1, 2), 0, 0, 0])
assert dot(k, bad) != 0
assert screen_area2(u0, bad, e2) != screen_area2(u1, bad, e2)         # k.xi != 0

# 4. The author's torsion rays x'' = x' are not geodesics of g (any reparametrisation),
#    so no null phase of g has them as rays.
s = sp.symbols('s')
X = sp.Matrix([s, sp.exp(s) - 1, 0, s])
v, acc = X.diff(s), X.diff(s, 2)
assert sp.Matrix.hstack(v, acc).rank() == 2

# 5. R287 massive-quanta model: mass only in a middle interval, massless at both ends.
#    chi = int_{ts}^{to} v(t)/a dt at fixed comoving momentum, so d(to)/a_o v_o = d(ts)/a_s v_s.
ao, as_, vo, vs = sp.symbols('a_o a_s v_o v_s', positive=True)
rate = (ao * vs) / (as_ * vo)                 # d tau_o / d tau_s
Z_end = ao / as_                              # massless at the ends: E = P / a
assert rate.subs({vs: 1, vo: 1}) == Z_end     # brightness law HOLDS despite dispersion on the way
assert sp.simplify(rate - Z_end) != 0         # the failure needs v_s != v_o: a failure at the ends

# 6. Replacement model: massive region between walls, flat space, massless at both ends.
#    Wall 1 at rest at z = 1, wall 2 at z = 2 + t/5. E - U p is conserved at a wall.
m, p2, E2 = 3, 4, 5
assert E2**2 == p2**2 + m**2
U1, U2 = sp.Integer(0), R(1, 5)
w1 = (E2 - U1 * p2) / (1 - U1)
w3 = (E2 - U2 * p2) / (1 - U2)
vg = R(p2, E2)
ts, t2, Lz = sp.symbols('t_s t_2 L')
t1 = ts + 1
t2v = sp.solve(sp.Eq(1 + vg * (t2 - t1), 2 + U2 * t2), t2)[0]
to = t2v + (Lz - (2 + U2 * t2v))
rate = sp.diff(to, ts)                        # d t_o / d t_s
onez = w1 / w3
assert (w1, w3, rate, onez) == (5, R(21, 4), R(16, 15), R(20, 21))
assert rate != onez
# transverse, paraxial: p_perp conserved, so X = p_perp * sum(t_i / w_i); d_end = w_end * that sum
S = sp.symbols('S', positive=True)
ds, do = w1 * S, w3 * S
assert ds / do == onez                        # reciprocity holds
DL2 = ds**2 * onez * rate
assert sp.simplify(DL2 - (onez**2 * do)**2) != 0   # brightness law fails

# 7. Exponent in m screen dimensions
for m_ in (2, 3, 4):
    Z = sp.symbols('Z', positive=True)
    d_o = sp.symbols('d_o', positive=True)
    DL = (Z**2 * (Z * d_o)**m_)**R(1, m_)
    assert sp.simplify(sp.powsimp(DL / d_o, force=True) - Z**(1 + R(2, m_))) == 0

# 8. Price, from the register pinned at b12abec
reg = json.loads(subprocess.run(['git', '-C', str(root), 'show', 'b12abec:reconstruction/premises.json'],
                                check=True, capture_output=True, text=True).stdout)
union = {key for law in reg['laws'].values() for key, v in law['verdicts'].items() if v[0] != 'REDUNDANT'}
assert len(union) == 309 and not {'EIK', 'FRE'} & set(reg['premises'])
assert len(union | {'EIK', 'FRE'}) == 311           # third round: FRE added to the brightness law
assert reg['laws']['FR10']['verdicts']['COS'][0] == 'NEEDED'
# 9. Second round: a source of FIXED local frequency in expanding space.
#    Comoving momentum P = p_s a(t_s) then changes from quantum to quantum: dP/dt_s = P H_s.
#    chi = F(t1) - F(t_s) + M(P) + F(t_o) - F(t2), with F' = 1/a and massless ends.
ts, to = sp.symbols('t_s t_o')
F, a, Pf, M = sp.Function('F'), sp.Function('a'), sp.Function('P'), sp.Function('M')
chi_ = M(Pf(ts)) - F(ts) + F(to)
H, a_s, a_o, D = sp.symbols('H_s a_s a_o Delta')
P = sp.symbols('P', positive=True)
Mm = P * D / sp.sqrt(P**2 + 9)                 # middle stretch: m = 3, a = 1, duration Delta
PdM = sp.simplify((P * Mm.diff(P)).subs(P, 4))
assert PdM == R(36, 125) * D
rate_mid = a_o * (1 / a_s - PdM * H)           # from d(chi)/dt_s = 0
assert rate_mid.subs(H, 0) == a_o / a_s        # law holds only if expansion pauses at emission
assert rate_mid.subs({a_s: 1, H: R(1, 10), D: 5}) == a_o * R(107, 125)
assert rate_mid.subs({a_s: 1, H: R(1, 10), D: 5}) != a_o
# negative control: massless all the way, the term is absent
assert sp.limit(P * sp.diff(P * D / sp.sqrt(P**2 + sp.Symbol('m')**2), P).subs(sp.Symbol('m'), 0), P, 4) == 0

# 10. Moving walls, smooth version: quanta are identical in a static background, so E2, p2, w3 do not
#     depend on the emission time; d_s/d_o = w_s/w_o because both are w_end times the same integral dt/E.
I = sp.symbols('I', positive=True)
assert (5 * I) / (R(21, 4) * I) == R(20, 21)

# 11. Third round: half-transparent screen at rest. Frequencies, rays and arrival rate unchanged,
#     half of the quanta reach the observer: d_o = r, D_L = sqrt(2) r.
r, L_ = sp.symbols('r L', positive=True)
DL = sp.sqrt(L_ / (4 * sp.pi * (R(1, 2) * L_ / (4 * sp.pi * r**2))))
assert sp.simplify(DL - sp.sqrt(2) * r) == 0 and DL != r

print('PASS R287 review')
