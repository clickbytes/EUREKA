"""R306: exact checks for the D9 cards. Symbolic only."""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
v, L, al, A, N = sp.symbols("v Lambda alpha A N", positive=True)
fp, kg, bi = sp.symbols("fp kg bi")

# Local power-law model: only the logarithmic derivatives are used.
me = v
mat = A * v**fp * L**(1 - fp)
a0 = 1 / (al * me)
nu_opt = al**2 * me
nu_cs = al**4 * me**2 / (v**fp * L**(1 - fp)) * (v / L)**kg

rho = mat / a0**3
C = al**2 * me / a0**3
cs = sp.sqrt(C / rho)
length = N * a0
f_res = cs / (2 * length)
f_cav = 1 / (2 * length)
gap = nu_opt * (me / mat)**bi
omD = cs / a0


def resp(q):
    return tuple(sp.expand(x * sp.diff(sp.log(q), x)) for x in (v, L))


def same(a, b):
    return all(sp.simplify(x - sp.sympify(y)) == 0 for x, y in zip(a, b))


cards = {c["id"]: {r["of"]: r for r in c["responses"]} for c in json.loads((ROOT / "translation/D9.json").read_text())["cards"]}


def card(i, of, q):
    row = cards[i][of]
    got = resp(q)
    assert same(got, (row["v"], row["L"])), (i, of, got)
    assert sp.simplify(sum(got) - sp.sympify(row["dim"])) == 0, (i, of)
    assert row["M"] == "0"


card("D9-01", "rho/m_e^4", rho / me**4)
card("D9-01", "density ratio of two solids (leading order)", rho / rho.subs(A, 2 * A))
card("D9-01", "rho (not observable alone)", rho)
card("D9-02", "c_s/c", cs)
card("D9-02", "quartz-type resonator frequency / optical clock frequency", f_res / nu_opt)
card("D9-02", "resonator frequency (not observable alone)", f_res)
assert sp.simplify(cs - al * sp.sqrt(me / mat)) == 0

# Josephson and von Klitzing, natural units: hbar = 1, e^2 = 4 pi alpha.
e, h = sp.sqrt(4 * sp.pi * al), 2 * sp.pi
KJ, RK = 2 * e / h, h / e**2
assert sp.simplify(RK - 1 / (2 * al)) == 0
assert sp.simplify(KJ**2 * RK - 4 / h) == 0
assert sp.simplify(KJ - e / sp.pi) == 0
# SI form: R_K c eps0 = 1/(2 alpha)
eS, hS, c, eps = sp.symbols("e h c eps0", positive=True)
alS = eS**2 / (4 * sp.pi * eps * (hS / (2 * sp.pi)) * c)
assert sp.simplify(hS / eS**2 * c * eps - 1 / (2 * alS)) == 0
# Kibble balance: m g u = U I, U = n1 f1/K_J, I = (n2 f2/K_J)/(R_K/p)
n1, n2, p, f1, f2, g, u = sp.symbols("n1 n2 p f1 f2 g u", positive=True)
KJs, RKs = 2 * eS / hS, hS / eS**2
m = (n1 * f1 / KJs) * (n2 * f2 / KJs / (RKs / p)) / (g * u)
assert sp.simplify(m - p * hS * n1 * n2 * f1 * f2 / (4 * g * u)) == 0

card("D9-03", "R_K c eps0", RK)
card("D9-03", "K_J in natural units", KJ)
card("D9-03", "artefact mass / (h nu_Cs/c^2): artefact read in SI kilograms", N * mat / nu_cs)
card("D9-03", "artefact mass / (h nu_opt/c^2), electronic optical clock", N * mat / nu_opt)
card("D9-03", "nu_Cs (not observable alone)", nu_cs)
card("D9-04", "C/m_e^4", C / me**4)
card("D9-04", "solid length x optical clock frequency / c", length * nu_opt)
card("D9-04", "cavity resonance / optical clock frequency", f_cav / nu_opt)
card("D9-04", "C (not observable alone)", C)
card("D9-04", "solid length (not observable alone)", length)
card("D9-05", "Delta / (alpha^2 m_e)", gap / nu_opt)
card("D9-05", "Delta / Debye frequency (coupling response, unknown)", gap / omD)
card("D9-05", "2 Delta / (k T_c), weak coupling", sp.Integer(2) * sp.pi * sp.exp(-sp.EulerGamma))
card("D9-05", "Delta (not observable alone)", gap)

# Simplest BCS (fixed coupling, gap ~ Debye frequency) is bi = 1/2.
assert sp.simplify(resp(gap / omD)[0].subs(bi, sp.Rational(1, 2))) == 0
# Numerical value of the artefact coefficient apart from kg, with fp = 0.048 (STO, DD eq. 64).
assert resp(N * mat / nu_cs)[0].subs({fp: sp.Rational(48, 1000), kg: 0}) == sp.Rational(-1904, 1000)

# Euler: nonlinear rates of degree one in (v, Lambda) obey S2's formula with f = dln R/dln v.
quartz, hyperfine = f_res, nu_cs.subs(kg, 0)
for R in (quartz, hyperfine, nu_opt):
    assert sp.simplify(sum(resp(R)) - 1) == 0
assert same(resp(quartz / hyperfine), [s * (resp(quartz)[0] - resp(hyperfine)[0]) for s in (1, -1)])
assert sp.simplify(resp(quartz)[0] - (3 - fp) / 2) == 0

# Negative controls: these wrong statements must fail.
assert not same(resp(cs), (1 - fp, fp - 1))                  # sound does not follow the full m_e/m_p
assert not same(resp(f_res / nu_opt), resp(f_cav / nu_opt))  # mechanical resonator is not a cavity
assert not same(resp(N * mat / nu_cs), resp(N * mat / nu_opt))  # caesium unit is not an electronic unit
assert not same(resp(rho / me**4), (0, 0))
print("PASS R306")
