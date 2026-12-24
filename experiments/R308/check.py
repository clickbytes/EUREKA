"""R308 · D4 heat cards: exact checks of formulas and responses. No physical claim is tested."""
import json
from pathlib import Path

import mpmath as mm
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
v, L, M, al, me_y, eta, th, x, s = sp.symbols("v Lambda M alpha y eta theta x s", positive=True)
fp, z = sp.symbols("fp z", positive=True)
CARDS = {c["id"]: c for c in json.loads((ROOT / "translation/D4.json").read_text(encoding="utf-8"))["cards"]}


def response(Q):
    return [sp.simplify(sp.expand_log(t * sp.diff(sp.log(Q), t), force=True)) for t in (v, L, M)]


def same(card, of, got, dim=None):
    row = next(r for r in CARDS[card]["responses"] if r["of"] == of)
    want = [sp.sympify(row[k], locals={"fp": fp, "x": x, "s": s}) for k in ("v", "L", "M")]
    assert all(sp.simplify(g - w) == 0 for g, w in zip(got, want)), (card, of, got)
    assert sp.simplify(sum(got) - sp.sympify(row["dim"])) == 0, (card, of, "sum rule")


# Scales, hbar = c = 1.
me, m = me_y * v, v**fp * L**(1 - fp)
aB, Ry = 1 / (al * me), al**2 * me / 2
kT, n = th * Ry, eta / aB**3

# F01
same("D4-01", "p/(n k T)", response(n * kT / (n * kT)))
same("D4-01", "p/(n m c^2) = kT/(m c^2)", response(n * kT / (n * m)))
same("D4-01", "p a_B^3/Rydberg (control)", response(n * kT * aB**3 / Ry))
same("D4-01", "1 - <1/gamma>, cold gas, first order", response(sp.Rational(3, 2) * kT / m))
same("D4-01", "pressure (not observable alone)", response(n * kT))

# Juttner: <1/gamma> = K1/K2. Weight e^{-z cosh t} sinh^2 t cosh t dt.
# Recurrence gives numerator K1/z and norm K2/z = -d/dz (K1/z).
assert sp.simplify((sp.diff(sp.besselk(1, z) / z, z) + sp.besselk(2, z) / z).rewrite(sp.besselk)) == 0 or \
    sp.simplify(sp.expand_func(sp.diff(sp.besselk(1, z) / z, z) + sp.besselk(2, z) / z)) == 0
for zz in (mm.mpf("0.3"), mm.mpf(2), mm.mpf(17)):
    w = lambda t: mm.exp(-zz * mm.cosh(t)) * mm.sinh(t)**2
    norm = mm.quad(lambda t: w(t) * mm.cosh(t), [0, 3, 8, 20])
    inv = mm.quad(w, [0, 3, 8, 20]) / norm
    gam = mm.quad(lambda t: w(t) * mm.cosh(t)**2, [0, 3, 8, 20]) / norm
    pres = mm.quad(lambda t: w(t) * mm.sinh(t)**2, [0, 3, 8, 20]) / norm / 3  # p/(n m)
    assert abs(inv - mm.besselk(1, zz) / mm.besselk(2, zz)) < 1e-10
    assert abs(gam - 3 * pres - inv) < 1e-10   # (rho - 3p)/(n m)
    assert abs(pres - 1 / zz) < 1e-10          # p = n kT

# Large z, from the standard asymptotic series of K_nu (source not opened).
e = sp.symbols("e")  # e = 1/z
def asym(nu, order=3):
    mu, term, tot = 4 * nu**2, sp.Integer(1), sp.Integer(1)
    for k in range(1, order + 1):
        term *= (mu - (2 * k - 1)**2) * e / (8 * k)
        tot += term
    return tot
inv = sp.series(asym(1) / asym(2), e, 0, 3).removeO()
assert sp.expand(inv - (1 - sp.Rational(3, 2) * e + sp.Rational(15, 8) * e**2)) == 0
gam = inv + 3 * e
recip = sp.series(1 / gam, e, 0, 3).removeO()
assert recip.coeff(e, 1) == inv.coeff(e, 1)
assert recip.coeff(e, 2) != inv.coeff(e, 2)  # negative control: 1/<gamma> is not <1/gamma>
# Small z: K1/K2 -> z/2.
assert abs(mm.besselk(1, mm.mpf("1e-6")) / mm.besselk(2, mm.mpf("1e-6")) / mm.mpf("5e-7") - 1) < 1e-5

# F02
same("D4-02", "P_i g_j exp(x)/(P_j g_i)", response(sp.exp(-x) * sp.exp(x)))
I = m * aB**2
xrot, xvib, xel = (1 / I) / kT, (al**2 * me * sp.sqrt(me / m)) / kT, Ry / kT
same("D4-02", "x for rotational levels", response(xrot))
same("D4-02", "x for vibrational levels", response(xvib))
same("D4-02", "x for electronic levels (control)", response(xel))
got = [sp.simplify(-x * r) for r in response(xrot)]  # d ln exp(-x) = -x dln x
same("D4-02", "population ratio g exp(-x), rotational, divided by g", got)

# F03
u = sp.pi**2 / 15 * kT**4
same("D4-03", "u (hbar c)^3/(kT)^4", response(u / kT**4))
same("D4-03", "p/u", response((u / 3) / u))
same("D4-03", "u a_B^3/Rydberg", response(u * aB**3 / Ry))
same("D4-03", "u/(n m c^2), radiation against matter at n a_B^3 fixed (not part of the law)", response(u / (n * m)))
same("D4-03", "u (not observable alone)", response(u))
# u = integral of the Planck spectrum: integral x^3/(e^x-1) = pi^4/15.
assert abs(mm.quad(lambda t: t**3 / mm.expm1(t), [0, 1, 10, mm.inf]) - mm.pi**4 / 15) < 1e-10

# F04
Th, Tc = 2 * kT, kT
same("D4-04", "1 - T_c/T_h", response(1 - Tc / Th))
same("D4-04", "W/Q_h", response(1 - Tc / Th))
# negative control: a cold bath tied to a vibrational energy would move the ratio
assert response(xvib * kT / Th)[0] != 0

# F05
lam = sp.sqrt(2 * sp.pi / (m * kT))
S = sp.log(1 / (n * lam**3)) + sp.Rational(5, 2)
claim = sp.Rational(3, 2) * sp.log(th * m / (4 * sp.pi * me)) - sp.log(eta) + sp.Rational(5, 2)
assert sp.simplify(sp.expand_log(S - claim, force=True)) == 0
same("D4-05", "exp(S/(Nk)) n lambda^3 e^(-5/2)", response(sp.exp(S) * n * lam**3 * sp.exp(-sp.Rational(5, 2))))
same("D4-05", "exp(S/(Nk)), states per atom", response(sp.exp(S)))
dS = [sp.simplify(sp.expand_log(t * sp.diff(S, t), force=True)) for t in (v, L, M)]
same("D4-05", "S/(Nk), with s its value", [d / s for d in dS])
# adiabatic control: theta proportional to m_e/m keeps S fixed
assert response(sp.exp(S.subs(th, th * me / m))) == [0, 0, 0]

print("PASS R308")
