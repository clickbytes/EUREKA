import sympy as sp

onez, ds, do, L, lam, ws, tau = sp.symbols('Z d_s d_o L lam w_s tau', positive=True)
wo = ws / onez
dOm, dts = sp.symbols('dOmega dt_s', positive=True)
dN = L * dts * dOm / (4 * sp.pi * lam * ws)
F = dN * lam * wo / (ds**2 * dOm * dts * onez)
DL = sp.sqrt(L / (4 * sp.pi * F))
assert sp.simplify(DL - onez * ds) == 0
assert sp.simplify(DL.subs(ds, onez * do) - onez**2 * do) == 0

# classical route: A^2 dA constant, flux ~ A^2 w^2
A1, dA1, dAo = sp.symbols('A1 dA1 dAo', positive=True)
Ao2 = A1**2 * dA1 / dAo
assert sp.simplify((Ao2 * wo**2) / (A1**2 * ws**2) - dA1 / dAo / onez**2) == 0

# other dimensions
for m, expo in ((2, 2), (3, sp.Rational(5, 3))):
    d_o = sp.symbols('d', positive=True)
    DLm = (onez**2 * (onez * d_o)**m)**sp.Rational(1, m)
    assert sp.simplify(sp.powsimp(DLm / d_o, force=True) - onez**expo) == 0
    assert expo == 1 + sp.Rational(2, m)

# torsion: quantum momentum parallel transported
g = sp.diag(-1, 1, 1, 1)
H, E = sp.symbols('H E', positive=True)
k = sp.Matrix([1, 0, 0, 1])
V_up = sp.Matrix([H, 0, 0, 0])
V = g * V_up
assert (V.T * k)[0] == -H
kl = g * k
G = [[[g[b, c] * V[a] - g[a, b] * V[c] for c in range(4)] for b in range(4)] for a in range(4)]
assert all(sp.simplify(G[a][b][c] + G[c][b][a]) == 0 for a in range(4) for b in range(4) for c in range(4))
p = E * k
pdot = -(g.inv() * sp.Matrix([sum(G[a][b][c] * k[b] * p[c] for b in range(4) for c in range(4)) for a in range(4)]))
assert sp.simplify(pdot + H * p) == sp.zeros(4, 1)
r = sp.symbols('r', positive=True)
DLt = sp.sqrt(L / (4 * sp.pi * (L / (4 * sp.pi * r**2) * sp.exp(-H * r))))
assert sp.simplify(DLt - r * sp.exp(H * r / 2)) == 0
assert sp.simplify(DLt - sp.sqrt(sp.exp(H * r)) * r) == 0

# massive quanta in a(t)
P, m, ao, as_ = sp.symbols('P m a_o a_s', positive=True)
v = lambda a: (P / a) / sp.sqrt(m**2 + (P / a)**2)
gam = lambda a: sp.sqrt(m**2 + (P / a)**2) / m
rate = (ao / as_) * v(as_) / v(ao)
assert sp.simplify(rate - (ao / as_)**2 * gam(ao) / gam(as_)) == 0
Z = gam(as_) / gam(ao)
chi = sp.symbols('chi', positive=True)
d_s, d_o = ao * chi, as_ * chi
DL2 = d_s**2 * Z * rate
assert sp.simplify(DL2 - ((ao / as_)**2 * d_o)**2) == 0
num = {P: 1, m: 1, as_: 1, ao: 2}
assert abs(float((DL2 - (Z**2 * d_o)**2).subs(num).subs(chi, 1))) > 0.1
assert abs(float((rate - Z).subs(num))) > 0.1

# absorption
t = sp.symbols('tau', positive=True)
assert sp.simplify(sp.sqrt(onez**4 * do**2 * sp.exp(t)) - onez**2 * do * sp.exp(t / 2)) == 0
# mass only between two moving walls, massless at both ends
R = sp.Rational
assert 5**2 == 4**2 + 3**2
U = R(1, 5)
w_s, w_o, vg = 5, (5 - U * 4) / (1 - U), R(4, 5)
ts, t2 = sp.symbols('t_s t_2')
t2v = sp.solve(sp.Eq(1 + vg * (t2 - ts - 1), 2 + U * t2), t2)[0]
Lz = sp.symbols('L_z')
to = t2v + Lz - (2 + U * t2v)
rate_w, onez_w = sp.diff(to, ts), R(w_s) / w_o
assert (w_o, rate_w, onez_w) == (R(21, 4), R(16, 15), R(20, 21))
S = sp.symbols('S', positive=True)
dsw, dow = w_s * S, w_o * S
assert dsw / dow == onez_w
assert sp.simplify(dsw**2 * onez_w * rate_w - onez_w**4 * dow**2) != 0

# mass 4 only in a middle interval of length T (there a = 1), P = 3 p_s a(t_s), source a(t) = 1 + H t
H, T, ts, t1, t2, chi_, a_o, q = sp.symbols('H T t_s t_1 t_2 chi a_o q', positive=True)
def arrival(Hs):
    Pq = q * (1 + Hs * ts)                      # comoving momentum of the quantum emitted at t_s
    first = sp.log((1 + Hs * t1) / (1 + Hs * ts)) / Hs if Hs != 0 else t1 - ts
    middle = T * Pq / sp.sqrt(Pq**2 + 16)
    return t2 + a_o * (chi_ - first - middle)   # massless again, a = a_o
rate_H = sp.diff(arrival(H), ts).subs(ts, 0).subs(q, 3)
assert sp.simplify(rate_H - a_o * (1 - H * T * R(48, 125))) == 0
assert rate_H.subs({H: 1, T: 1}) == a_o * R(77, 125) != a_o      # the law fails for H_s != 0
assert sp.simplify(sp.diff(arrival(0), ts).subs(ts, 0) - a_o) == 0   # a constant at emission: it holds
# half-transparent screen at rest: z = 0, d_o = r, half of the quanta arrive
r_, L_ = sp.symbols('r L', positive=True)
F_screen = R(1, 2) * L_ / (4 * sp.pi * r_**2)
DL_screen = sp.sqrt(L_ / (4 * sp.pi * F_screen))
assert sp.simplify(DL_screen - sp.sqrt(2) * r_) == 0 and sp.simplify(DL_screen - r_) != 0
assert R(1, 2) + R(1, 2) == 1                 # transmitted + reflected: number conserved
print('PASS F02')
