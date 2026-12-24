"""R305: exact checks for cards D8-01..D8-05 and the STO H3 root condition. No simulation."""
import json
from pathlib import Path
import mpmath as mp
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
v, L, M = sp.symbols("v L M", positive=True)
fp, q, x, d, Y = sp.symbols("fp q x d Y")
eps = sp.symbols("eps")
BASE = (v, L, M)


def resp(expr):
    """log-derivatives with respect to v, L, M at the reference point v=L=M=1."""
    return tuple(sp.simplify((s * sp.diff(sp.log(expr), s)).subs({v: 1, L: 1, M: 1})) for s in BASE)


def same(a, b):
    return all(sp.simplify(i - sp.sympify(j)) == 0 for i, j in zip(a, b))


me = v
mpr = v**fp * L**(1 - fp)

# D8-01
n = me**3                                   # fixed nucleon number per Bohr volume
H = sp.sqrt(n * mpr) / M
assert same(resp(H / me), ((1 + fp) / 2, (1 - fp) / 2, -1))
Hr = sp.sqrt(me**4) / M                     # radiation, fixed T/me
assert same(resp(Hr / me), (1, 0, -1))
assert same(resp((n * mpr / M**2) / H**2), (0, 0, 0))
a, m, t = sp.Function("a")(sp.Symbol("t")), sp.Function("m")(sp.Symbol("t")), sp.Symbol("t")
W = sp.Function("W")(t)                     # Weyl factor: a->W a, dt->W dt, m->m/W
obj = lambda aa, mm, lapse: sp.diff(sp.log(aa * mm), t) / (mm * lapse)
assert sp.simplify(obj(W * a, m / W, W) - obj(a, m, 1)) == 0
naive = lambda aa, mm, lapse: sp.diff(sp.log(aa), t) / (mm * lapse)
assert sp.simplify(naive(W * a, m / W, W) - naive(a, m, 1)) != 0    # negative control

# D8-02 (held: a_o/a_e in Planck units, today's scales; v, L, M are the emission-era values)
w_el, w_rot, w_21 = me, me**2 / mpr, me**2 / mpr
assert same(resp(M / w_el), (-1, 0, 1))
assert same(resp(w_el / w_rot), (-(1 - fp), 1 - fp, 0))
kp = sp.symbols("kp")
assert same(resp(w_el / (w_21 * (v / L)**kp)), (-(1 - fp + kp), 1 - fp + kp, 0))
assert same(resp((me / w_el)), (0, 0, 0))

# D8-03 Saha: x^2/(1-x) = (me_r T/2pi)^{3/2} exp(-B/T) / (eta 2 zeta(3) T^3/pi^2)
al, eta, mr, T, y = sp.symbols("alpha eta m_r T y", positive=True)
B = al**2 * mr / 2
rhs = (mr * T / (2 * sp.pi))**sp.Rational(3, 2) * sp.exp(-B / T) / (eta * 2 * sp.zeta(3) * T**3 / sp.pi**2)
reduced = rhs.subs(T, B / y)
assert sp.simplify(sp.diff(reduced, mr)) == 0        # only y, alpha, eta remain
# negative control: at fixed baryon density (not fixed eta) the logarithm does respond
nb = sp.symbols("n_b", positive=True)
bad = ((mr * T / (2 * sp.pi))**sp.Rational(3, 2) * sp.exp(-B / T) / nb).subs(T, B / y)
assert sp.simplify(sp.diff(bad, mr)) != 0
delta = sp.symbols("delta")                          # me/(me+mp)
mu = me * mpr / (me + mpr)
r_mu = resp(mu.subs({v: v}))
assert same(r_mu, (1 - (1 - fp) / 2, (1 - fp) / 2, 0))   # at me=mp the share is 1/2
bm = sp.symbols("beta", positive=True)               # beta = me/mp at the point
mug = bm * me * mpr / (bm * me + mpr)
d_ = bm / (1 + bm)
assert same(resp(mug / M), (1 - d_ * (1 - fp), d_ * (1 - fp), -1))
assert same(resp(mug / me), (-d_ * (1 - fp), d_ * (1 - fp), 0))

# D8-04
GF = 1 / (sp.sqrt(2) * v**2)
cw, cH = sp.symbols("c_w c_H", positive=True)
Tsym = sp.symbols("T_f", positive=True)
Tf = sp.solve(sp.Eq(cw * GF**2 * Tsym**3, cH / M), Tsym)
Tf = [s for s in Tf if s.is_real is not False][0]
assert same(resp(Tf), (sp.Rational(4, 3), 0, -sp.Rational(1, 3)))
Qq, Qe = sp.symbols("Q_q Q_e")
Q = Qq * v + Qe * L
rQ = resp(Q)
assert same(rQ, (Qq / (Qq + Qe), Qe / (Qq + Qe), 0))
Qm = v**q * L**(1 - q)                               # same log-derivatives, q = Q_q/Q
X = Qm / Tf
assert same(resp(X), (q - sp.Rational(4, 3), 1 - q, sp.Rational(1, 3)))
rx = resp(X)
r = sp.exp(-x * X / X.subs({v: 1, L: 1, M: 1}))
assert same(resp(r), tuple(-x * i for i in rx))
rr = sp.symbols("r", positive=True)
Yf = 2 * rr / (1 + rr)
assert sp.simplify(rr * sp.diff(sp.log(Yf), rr) - (1 - Yf / 2)) == 0

# D8-05
kap = 8 * sp.pi / M**2
Lam = kap * n * mpr / 4
assert same(resp(Lam / me**2), (1 + fp, 1 - fp, -2))
assert same(resp(Lam), (3 + fp, 1 - fp, -2))

# H3 closed form: k=1, a_max=1, Lambda=-3u
s, u = sp.symbols("a u", positive=True)
R = -u * s**4 - s**2 + (1 + u) * s
assert sp.expand(s * (1 - s) * (u * s**2 + u * s + 1 + u) - R) == 0
assert sp.expand((1 + u) / s - 1 - u * s**2 - R / s**2) == 0          # adot^2 = R/a^2
# identity d(a y) = (-3u a^4 - 2a^2 + 3(1+u)a/2) da/y
assert sp.expand(R + s * sp.diff(R, s) / 2 - (-3 * u * s**4 - 2 * s**2 + sp.Rational(3, 2) * (1 + u) * s)) == 0
J1, J2 = sp.symbols("J1 J2")
J4 = (sp.Rational(3, 2) * (1 + u) * J1 - 2 * J2) / (3 * u)
assert sp.simplify(4 * u * J4 - (1 + u) * J1 - ((1 + u) * J1 - sp.Rational(8, 3) * J2)) == 0

# Legendre reduction of 1/w^2, w = 1 + nn c
c, nn, mm = sp.symbols("c nn mm")
D2 = 1 - mm + mm * c**2
num = c * D2 * (1 + nn * c) - mm * (1 - c**2) * c * (1 + nn * c) + nn * (1 - c**2) * D2
# negative control of the derivative identity is implicit: the numeric test below would fail
w = sp.symbols("w")
poly = sp.Poly(sp.expand(sp.together(num.subs(c, (w - 1) / nn))), w)
al_ = [poly.coeff_monomial(w**i) for i in range(5)]


def closed(uv):
    uv = mp.mpf(uv)
    A, Bq = mp.sqrt(3 + 1 / uv), mp.sqrt(1 + 1 / uv)
    n_, m_ = (A - Bq) / (A + Bq), (1 - (A - Bq)**2) / (4 * A * Bq)
    g = 1 / mp.sqrt(uv * A * Bq)
    K, E = mp.ellipk(m_), mp.ellipe(m_)
    P = mp.ellippi(-n_**2 / (1 - n_**2), m_)
    I0, C2 = 2 * K, 2 * (E - (1 - m_) * K) / m_
    Wm1 = 2 * P / (1 - n_**2)
    W0 = I0
    W1 = I0
    W2w = I0 + n_**2 * C2
    coef = [mp.mpf(str(sp.N(e.subs({nn: sp.Float(str(n_), 40), mm: sp.Float(str(m_), 40)}), 40))) for e in al_]
    Wm2 = -(coef[1] * Wm1 + coef[2] * W0 + coef[3] * W1 + coef[4] * W2w) / coef[0]
    h = (1 - n_) / 2
    j1 = g * h * (-I0 / n_ + (1 + 1 / n_) * Wm1)
    j2 = g * h**2 * (I0 - 2 * (1 + n_) * Wm1 + (1 + n_)**2 * Wm2) / n_**2
    return j1, j2


def quad(uv, k):
    uv = mp.mpf(uv)                    # a = sin^2(th): da/sqrt(a(1-a)) = 2 dth
    return mp.quad(lambda th: 2 * mp.sin(th)**(2 * k) / mp.sqrt(uv * mp.sin(th)**4 + uv * mp.sin(th)**2 + 1 + uv),
                   [0, mp.pi / 2])


mp.mp.dps = 30
for uu in ("0.3", "0.938", "5"):
    j1, j2 = closed(uu)
    assert abs(j1 - quad(uu, 1)) < mp.mpf("1e-20") and abs(j2 - quad(uu, 2)) < mp.mpf("1e-20")


def F(uu):
    j1, j2 = closed(uu)
    return 3 * (1 + uu) * j1 - 8 * j2


ustar = mp.findroot(F, mp.mpf("0.9"))
assert abs(ustar - mp.mpf("0.938")) < mp.mpf("0.001")
assert F(mp.mpf("0.01")) < 0 < F(mp.mpf(10))
assert abs(F(mp.mpf(2))) > mp.mpf("0.1")              # negative control: u=2 (flat-space value of x) is no root
print("u* =", mp.nstr(ustar, 12))

# uniqueness (R305 review, finding 2): g = 4 t <a^3> rises strictly from 0 to 2
tt, h0 = sp.symbols("t h0", positive=True)
assert sp.simplify((1 + u) * (1 + u / (1 + u) * s * (s + 1)) - (u * s**2 + u * s + 1 + u)) == 0
hh = h0 / (1 + tt * h0)
assert sp.simplify(sp.diff(sp.log((1 + tt * h0)**sp.Rational(-1, 2)), tt) + hh / 2) == 0
assert sp.simplify(1 / tt - hh - 1 / (tt * (1 + tt * h0))) == 0          # h < 1/t


def mom(tv, k3):                     # integral of a^k3 w da with a = sin^2(th)
    return mp.quad(lambda th: 2 * mp.sin(th)**(2 * k3 + 2) / mp.sqrt(1 + tv * mp.sin(th)**2 * (mp.sin(th)**2 + 1)),
                   [0, mp.pi / 2])


def g(tv):
    return 4 * tv * mom(tv, 3) / mom(tv, 0)


assert abs(mom(1, 0) - mp.pi / 3) < mp.mpf("1e-20") and abs(mom(1, 3) - mp.pi / 6) < mp.mpf("1e-20")
assert abs(g(1) - 2) < mp.mpf("1e-20") and abs(g(ustar / (1 + ustar)) - 1) < mp.mpf("1e-20")
for tv in (mp.mpf(i) / 20 for i in range(1, 20)):                       # spot check of the bound
    assert mp.diff(lambda z: mp.log(g(z)), tv) >= 1 / (2 * tv)

# cards: every row equals the vector computed above, and obeys the sum rule
cards = json.loads((ROOT / "translation/D8.json").read_text())["cards"]
assert [c_["id"] for c_ in cards] == [f"D8-0{i}" for i in range(1, 6)]
d_s = sp.symbols("d")
z0, z4 = (0, 0, 0), tuple(x_ * 1 for x_ in (q - sp.Rational(4, 3), 1 - q, sp.Rational(1, 3)))
np_ = tuple(-x * i for i in z4)
EXPECT = {
    "D8-01": [resp(H / me), resp(Hr / me), z0, resp(H)],
    "D8-02": [z0, resp(M / w_el), resp(w_el / w_rot), resp(w_el / (w_21 * (v / L)**kp))],
    "D8-03": [z0, resp(mug / M), resp(mug / me), resp(mug)],
    "D8-04": [z4, np_, tuple((1 - Y / 2) * i for i in np_), resp(Tf), (q, 1 - q, 0)],
    "D8-05": [resp(Lam / me**2), z0, resp(Lam)],
}
EXPECT["D8-03"] = [tuple(sp.sympify(e_).subs(bm, d_s / (1 - d_s)) for e_ in row) for row in EXPECT["D8-03"]]
for card in cards:
    assert len(card["responses"]) == len(EXPECT[card["id"]])
    for row, vec in zip(card["responses"], EXPECT[card["id"]]):
        got = [sp.sympify(row[k]) for k in ("v", "L", "M")]
        assert same(got, vec), (card["id"], row["of"], got, vec)
        assert sp.simplify(sum(got) - sp.sympify(row["dim"])) == 0, (card["id"], row["of"])
    assert any(row["dim"] == "0" for row in card["responses"])
assert [c_["status"] for c_ in cards] == ["RESPONDS", "REWRITTEN", "SILENT", "RESPONDS", "RESPONDS"]
assert not same(resp(M / w_el), z0)                  # negative control: the extra row is not the formula's own
print("PASS R305")
