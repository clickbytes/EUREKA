"""R301: exact checks for the cards D3-01 to D3-05. No physical claim is checked."""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
CARDS = {c["id"]: c for c in json.loads((ROOT / "translation/D3.json").read_text(encoding="utf-8"))["cards"]}

v, L, M, me, mp, al, a, t, w, x0, n, k, nu, Z1, Z2, r = sp.symbols("v L M m_e m_p alpha a t omega x0 n k nu Z1 Z2 r", positive=True)
fp, b = sp.symbols("fp b")


def resp(q):
    """(v, L, M) powers with d ln m_e = d ln v and d ln m_p = fp d ln v + (1 - fp) d ln L."""
    e = sp.diff(sp.log(q), me) * me
    p = sp.diff(sp.log(q), mp) * mp
    out = (e + fp * p, (1 - fp) * p, sp.Integer(0))
    return tuple(sp.simplify(x.subs(mp, me / b)) for x in out)


def same(card, of, q):
    row = next(x for x in CARDS[card]["responses"] if x["of"] == of)
    got = resp(q)
    want = [sp.sympify(row[s], locals={"b": b, "fp": fp}) for s in ("v", "L", "M")]
    assert all(sp.simplify(g - h) == 0 for g, h in zip(got, want)), (card, of, got, want)
    assert sp.simplify(sum(got) - sp.sympify(row["dim"])) == 0, (card, of, "sum rule")


a0 = 1 / (al * me)

# D3-01: SI form to natural units (q = Z e, e^2 = 4 pi eps0 alpha with hbar = c = 1)
eps0 = sp.symbols("eps0", positive=True)
e = sp.sqrt(4 * sp.pi * eps0 * al)
F = (Z1 * e) * (Z2 * e) / (4 * sp.pi * eps0 * r**2)
assert sp.simplify(F - Z1 * Z2 * al / r**2) == 0
same("D3-01", "F r^2/(Z1 Z2) = alpha", F * r**2 / (Z1 * Z2))
same("D3-01", "F at r = n a0", F.subs(r, n * a0))

# D3-02: the tick count of light over a rod
rod = n * a0
ry = al**2 * me / 2
same("D3-02", "c_em / c_lim", sp.Integer(1))
same("D3-02", "electronic-clock periods for light to cross a rod n a0", ry * rod / (2 * sp.pi))
same("D3-02", "crossing time of the rod n a0", rod)

# D3-03: Larmor, time average
assert sp.simplify(e**2 * a**2 / (6 * sp.pi * eps0) - sp.Rational(2, 3) * al * a**2) == 0
x = x0 * sp.cos(w * t)
power = sp.integrate(sp.Rational(2, 3) * al * sp.diff(x, t, 2)**2, (t, 0, 2 * sp.pi / w)) * w / (2 * sp.pi)
power = sp.simplify(power)
assert sp.simplify(power - al * w**4 * x0**2 / 3) == 0
quanta = sp.simplify(power * (2 * sp.pi / w) / w)
assert sp.simplify(quanta - sp.Rational(2, 3) * sp.pi * al * (w * x0)**2) == 0
atomic = {w: k * al**2 * me, x0: n * a0}
same("D3-03", "quanta per cycle <P> 2 pi/omega^2", quanta.subs(atomic))
same("D3-03", "acceleration amplitude", (w**2 * x0).subs(atomic))
same("D3-03", "mean power <P>", power.subs(atomic))

# D3-04: Thomson
sig = lambda m: sp.Rational(8, 3) * sp.pi * al**2 / m**2
assert sp.simplify(sp.Rational(8, 3) * sp.pi * (e**2 / (4 * sp.pi * eps0 * me))**2 - sig(me)) == 0
same("D3-04", "sigma m^2", sig(me) * me**2)
assert resp(sig(mp) * mp**2) == (0, 0, 0)
same("D3-04", "sigma_p / sigma_e", sig(mp) / sig(me))
same("D3-04", "sigma_e / a0^2", sig(me) / a0**2)
same("D3-04", "sigma_e", sig(me))
same("D3-04", "sigma_p", sig(mp))

# D3-05: static polarizability of hydrogen from the first-order equation (atomic units of the relative motion)
rr, th = sp.symbols("r theta", positive=True)
psi0 = sp.exp(-rr) / sp.sqrt(sp.pi)


def residual(radial):
    """(H0 - E0) psi1 + z psi0 per unit field, for psi1 = -radial(r) cos(theta) psi0."""
    psi1 = -radial * sp.cos(th) * psi0
    lap = (sp.diff(rr**2 * sp.diff(psi1, rr), rr) / rr**2
           + sp.diff(sp.sin(th) * sp.diff(psi1, th), th) / (rr**2 * sp.sin(th)))
    return sp.simplify((-lap / 2 - psi1 / rr + psi1 / 2 + rr * sp.cos(th) * psi0) / psi0)


good = rr + rr**2 / 2
assert residual(good) == 0
assert residual(rr) != 0  # negative control: a wrong first-order wave function fails
# energy = -alpha_pol E^2 / 2 = E^2 <psi0|z|psi1>
second = sp.integrate(sp.integrate(psi0 * rr * sp.cos(th) * (-good * sp.cos(th) * psi0) * 2 * sp.pi * rr**2 * sp.sin(th),
                                   (th, 0, sp.pi)), (rr, 0, sp.oo))
assert sp.simplify(-2 * second - sp.Rational(9, 2)) == 0

mu = me * mp / (me + mp)
a_mu = 1 / (al * mu)
index = 2 * sp.pi * (nu / a0**3) * sp.Rational(9, 2) * a_mu**3
assert sp.simplify(index - 9 * sp.pi * nu * (1 + me / mp)**3) == 0
same("D3-05", "n - 1", index)
same("D3-05", "n - 1, heavy nucleus (b = 0)", index.subs(mp, sp.oo))

# Negative controls on the held-fixed list
per_reduced = 2 * sp.pi * (nu / a_mu**3) * sp.Rational(9, 2) * a_mu**3
assert resp(per_reduced) == (0, 0, 0)  # density per a_mu^3: no response
assert resp(index) != (0, 0, 0)
per_proton = 2 * sp.pi * (nu * mp**3) * sp.Rational(9, 2) * a_mu**3  # density per proton Compton volume
assert sp.simplify(resp(per_proton)[0]) != sp.simplify(resp(index)[0])

# Named premise, not in the cards: one-loop alpha(0) at fixed high-scale couplings.
# 1/alpha(0) = 1/alpha_h + sum_i b_i ln(mu0/m_i) / (2 pi); hadronic running is a sharp stop at Lambda.
R = sp.Rational
r_lambda = 3 * R(2, 27)  # c, b, t matching: d ln Lambda_3 / d ln v
charge = {"e": R(1), "mu": R(1), "tau": R(1), "u": 3 * R(4, 9), "c": 3 * R(4, 9), "t": 3 * R(4, 9),
          "d": 3 * R(1, 9), "s": 3 * R(1, 9), "b": 3 * R(1, 9)}
b_w = R(-7)
total = sum(R(4, 3) * q for q in charge.values()) + b_w
assert total == R(11, 3) == R(5, 3) * R(41, 10) - R(19, 6)

mu0, al_h = sp.symbols("mu0 alpha_h", positive=True)
lam = v**r_lambda * mu0**(1 - r_lambda)
stop = {f: (lam if f in ("u", "d", "s") else v) for f in charge}
inverse = 1 / al_h + (sum(R(4, 3) * q * sp.log(mu0 / stop[f]) for f, q in charge.items())
                      + b_w * sp.log(mu0 / v)) / (2 * sp.pi)
alpha0 = 1 / inverse
power_v = sp.simplify(sp.expand_log(sp.diff(sp.log(alpha0), v) * v, force=True) / alpha0)
assert r_lambda == R(2, 9)
assert sp.simplify(power_v - 43 / (54 * sp.pi)) == 0
assert abs(float(43 / (54 * sp.pi) / R(137036, 1000)) - 1.85e-3) < 1e-5
assert total - b_w != R(11, 3)  # negative control: without the W the high-scale coefficient is missed

print("PASS R301")
