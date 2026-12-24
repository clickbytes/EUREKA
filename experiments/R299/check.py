"""R299: exact checks for the D1 translation cards. Usage: python -B experiments/R299/check.py"""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
t = sp.symbols("t")
c, m0 = sp.symbols("c m0", positive=True)
X = [sp.Function(n)(t) for n in ("x", "y", "z")]
U = [sp.diff(q, t) for q in X]
q1, q2, q3 = Q = sp.symbols("q1:4")
m = sp.Function("m")(*Q, t)
on = dict(zip(Q, X))
g = 1 / sp.sqrt(1 - sum(u**2 for u in U) / c**2)
mx = m.subs(on, simultaneous=True)
L = -mx * c**2 / g
grad = [sp.diff(m, q).subs(on, simultaneous=True).doit() for q in Q]


def zero(e):
    assert sp.simplify(e.doit()) == 0, e


# D1-01: Euler-Lagrange equals dp/dt = -(m c^2/gamma) grad ln m
for i in range(3):
    p = g * mx * U[i]
    el = sp.diff(sp.diff(L, U[i]), t) - sp.diff(L, X[i])
    zero(el - (sp.diff(p, t) + c**2 * grad[i] / g))
    # negative control: without the 1/gamma the equation is not the Euler-Lagrange one
    assert sp.simplify((el - (sp.diff(p, t) + c**2 * grad[i])).doit()) != 0
# time part: dH/dt - u.(Euler-Lagrange) = c^2 (partial_t m)/gamma, with m(x(t), t) spelled out to first order
k0, k1, k2, k3, k4 = sp.symbols("k0:5")
mlin = k0 + k1 * X[0] + k2 * X[1] + k3 * X[2] + k4 * t
L1 = -mlin * c**2 / g
el1 = [sp.diff(sp.diff(L1, U[i]), t) - sp.diff(L1, X[i]) for i in range(3)]
H1 = sum(sp.diff(L1, U[i]) * U[i] for i in range(3)) - L1
zero(H1 - g * mlin * c**2)
zero(sp.diff(H1, t) - sum(U[i] * el1[i] for i in range(3)) - c**2 * k4 / g)
# projector term orthogonal to u (signature -+++, c = 1, 1+1 dimensions)
b, dt_, dx_ = sp.symbols("b d_t d_x", real=True)
gm = 1 / sp.sqrt(1 - b**2)
eta = sp.diag(-1, 1)
u = sp.Matrix([gm, gm * b])
d = sp.Matrix([dt_, dx_])
a = -(eta.inv() * d + u * (u.T * d)[0])
zero((u.T * eta * a)[0])
zero(a.subs(b, 0)[1] + dx_)  # at rest: a = -grad ln m (S3)

# D1-02: mass shell; D1-04: the action is minus the Compton phase
bb = sp.symbols("beta", positive=True)
gam = 1 / sp.sqrt(1 - bb**2)
E, pc = gam * m0, gam * m0 * bb
zero(E**2 - pc**2 - m0**2)
zero(-m0 * sp.sqrt(1 - bb**2) + m0 / gam)

# D1-03 and D1-05
th = sp.symbols("theta", real=True)
D = sp.sqrt(1 - bb**2) / (1 - bb * sp.cos(th))
assert sp.simplify(D.subs(th, 0) ** 2 - (1 + bb) / (1 - bb)) == 0
assert sp.simplify(D.subs(th, sp.pi / 2) - 1 / gam) == 0
# inverse from the wave four-vector: f_obs/f_src = 1/(gamma (1 - beta n_x))
zero(D - 1 / (gam * (1 - bb * sp.cos(th))))
# negative control: the classical moving-source factor misses the transverse shift
assert sp.simplify((1 / (1 - bb * sp.cos(th))).subs(th, sp.pi / 2) - D.subs(th, sp.pi / 2)) != 0

# responses, from the scalings of the masses and lines
v, Lm, fp, al = sp.symbols("v Lambda f_p alpha", positive=True)
me = v
mp = v**fp * Lm ** (1 - fp)


def resp(q):
    lq = sp.expand_log(sp.log(q), force=True)
    return tuple(sp.simplify(s * sp.diff(lq, s)) for s in (v, Lm))


ratio = (1 - fp, fp - 1)
inv = (fp - 1, 1 - fp)
expected = {
    "D1-01": [resp(mp / me), resp(me / mp), resp(mp)],
    "D1-02": [resp(gam), resp(me / mp), resp(mp)],
    "D1-03": [resp(sp.sqrt(1 - bb**2)), resp((me * al**2) / mp)],
    "D1-04": [resp(me / (me * al**2)), resp(mp / (me * al**2))],
    "D1-05": [resp(D.subs(th, 1)), resp((me**2 * al**2 / mp) / (me * al**2))],
}
assert resp(me / mp) == ratio and resp(mp / me) == inv
cards = json.loads((ROOT / "translation/D1.json").read_text())["cards"]
assert [c_["id"] for c_ in cards] == sorted(expected)


def check_row(row, want):
    got = [sp.sympify(row[k], locals={"fp": fp}) for k in ("v", "L", "M")]
    zero(got[0] - want[0]), zero(got[1] - want[1]), zero(got[2])
    zero(sum(got) - sp.sympify(row["dim"]))


for card in cards:
    rows = card["responses"]
    assert len(rows) == len(expected[card["id"]])
    for row, want in zip(rows, expected[card["id"]]):
        check_row(row, want)
# negative control: a wrong response vector is rejected
try:
    check_row({"v": "1-fp", "L": "1-fp", "M": "0", "dim": "0"}, ratio)
except AssertionError:
    pass
else:
    raise SystemExit("negative control did not fail")
print("PASS R299")
