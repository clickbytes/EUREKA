"""R302: exact checks of the five D5 cards (responses, two atomic identities). No simulation."""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
v, L, ye, cp, cd, G, Ga, Gb, al, ae = sp.symbols("v L ye cp cd G Ga Gb al ae", positive=True)
fp, kg, kga, kgb, mup, mud, me_, mp_, Eb_ = sp.symbols("fp kg kga kgb mup mud me mp Eb")

# Local model: only the logarithmic derivatives at one point are used.
me = ye * v
mp = cp * v**fp * L**(1 - fp)
md = cd * v**fp * L**(1 - fp)          # deuteron share taken as fp; binding response ignored
gp = G * (v / L)**kg
gA, gB = Ga * (v / L)**kga, Gb * (v / L)**kgb
mr = me * mp / (me + mp)
mrD = me * md / (me + md)
Eb = al**2 * mr / 2                     # ground-state binding of H
a = 1 / (al * mr)
efs = al**4 * mr / 32                   # leading order; scales with mr
ehf = sp.Rational(4, 3) * gp * al**4 * me**2 / mp * (mr / me)**3 * (1 + ae)
mH = mp + me - Eb
R = mrD / mr
Q = {
    "Rydberg energy of H": Eb,
    "nu_D/nu_H, same line": R,
    "nu_D/nu_H - 1": R - 1,
    "Bohr radius of H": a,
    "a_H m_p": a * mp,
    "a_H m_e": a * me,
    "fine-structure splitting of H": efs,
    "splitting / Rydberg energy": efs / Eb,
    "hyperfine energy of H": ehf,
    "hyperfine / Rydberg energy": ehf / Eb,
    "hyperfine A / hyperfine B, two atoms, leading": (gA * me**2 / mp) / (gB * me**2 / mp),
    "electron Compton frequency": me,
    "electron reduced Compton wavelength": 1 / me,
    "H atom Compton frequency": mH,
    "m_e/m_p": me / mp,
    "optical frequency / heavy-atom Compton frequency, leading": (al**2 * me / 2) / mp,
}
sub = {mup: me / (me + mp), mud: me / (me + md), me_: me, mp_: mp, Eb_: Eb}


def dln(q, x):
    return x * sp.diff(q, x) / q


def matches(q, x, claim):
    d = dln(q, x) - sp.sympify(claim, locals={"me": me_, "mp": mp_, "Eb": Eb_}).subs(sub)
    d = d.subs({v: 1, L: 1, ye: 5, cp: 7, cd: 13, al: sp.Rational(1, 11)})   # point taken after differentiating
    # exact in fp and kg
    return sp.simplify(d) == 0


seen = 0
for card in json.loads((ROOT / "translation/D5.json").read_text(encoding="utf-8"))["cards"]:
    for row in card["responses"]:
        q = Q[row["of"]]
        assert matches(q, v, row["v"]), (row["of"], "v")
        assert matches(q, L, row["L"]), (row["of"], "L")
        total = sum(sp.sympify(row[k]) for k in ("v", "L", "M"))
        assert sp.simplify(total - sp.sympify(row["dim"])) == 0, row["of"]
        seen += 1
assert seen == len(Q)

# Fine structure from the Dirac-Sommerfeld levels, n = 2: j = 3/2 minus j = 1/2.
x = sp.symbols("x", positive=True)     # x = Z alpha
def dirac(n, k):
    return 1 / sp.sqrt(1 + (x / (n - k + sp.sqrt(k**2 - x**2)))**2)
split = sp.series(dirac(2, 2) - dirac(2, 1), x, 0, 6).removeO()
assert sp.simplify(split - x**4 / 32) == 0

# Fermi splitting from the form (16/3) alpha^2 R (mu_p/mu_B) (1+me/mp)^-3.
m_e, m_p, g = sp.symbols("m_e m_p g", positive=True)
assert sp.simplify(sp.Rational(16, 3) * al**2 * (al**2 * m_e / 2) * (g / 2 * m_e / m_p)
                   - sp.Rational(4, 3) * g * al**4 * m_e**2 / m_p) == 0

# The excess of the isotope ratio over 1 is (x_p - x_d)/(1 + x_d), x = m_e/m_nucleus.
xp, xd = m_e / m_p, m_e / sp.Symbol("m_d", positive=True)
assert sp.simplify((1 + xp) / (1 + xd) - 1 - (xp - xd) / (1 + xd)) == 0

# Negative controls.
assert not matches(ehf / Eb, v, "0")                    # hyperfine/optical is not a pure number
assert not matches(ehf / Eb, v, "1-fp-2*(1-fp)*mup")    # dropping the g-factor response is wrong
assert not matches(R, v, "0")                           # the reduced mass cannot be ignored in H/D
assert not matches(a * mp, v, "-1")                     # a*m_p is not a pure rod response

# N5 drift bound recombined. mu inputs: STO proofs/core_numbers.py. Others: as quoted in review.md.
def bound(centre, err, coeff):
    return (abs(centre) + 2 * err) / coeff


r_ = sp.Rational
sto = bound(-8, 36, 1 - r_(48, 1000))                                  # units 1e-18 per year
assert r_(839, 10) < sto < r_(841, 10)
coeff = 1 - r_(48, 1000) + r_(2, 1000)
k_alpha = r_(-595, 100) - r_(283, 100)
nu, nu_err = r_(-31, 10), r_(34, 10)                                    # units 1e-17 per year
a_c, a_e = k_alpha * r_(10, 100), k_alpha * r_(11, 100)                 # d ln alpha = 1.0(1.1)e-18
rest, rest_err = nu - a_c, sp.sqrt(nu_err**2 + a_e**2)
fixed, removed = bound(nu, nu_err, coeff), bound(rest, rest_err, coeff)
assert r_(1035, 100) < fixed < r_(1045, 100)                            # 1.04e-16
assert r_(970, 100) < removed < r_(978, 100)                            # 9.7e-17
assert r_(115, 100) < 10 * removed / sto < 10 * fixed / sto < r_(125, 100)
# Consistency: removing the quoted quark part 1.4(0.9) returns Lange's mu drift 8(36)e-18 in size.
assert abs(abs(rest + r_(14, 10)) - r_(8, 10)) < r_(5, 100)
assert abs(sp.sqrt(rest_err**2 + r_(9, 10)**2) - r_(36, 10)) < r_(5, 100)
assert abs(bound(nu, nu_err, 1 - r_(48, 1000) + r_(9, 1000)) / fixed - 1) < r_(1, 100)

print("PASS R302")
