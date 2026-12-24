"""R303: exact checks for the D6 translation cards. Usage: python -B experiments/R303/check.py"""
import json
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
v, L, yq, ym, ye, al = sp.symbols("v Lambda y_q y_mu y_e alpha", positive=True)
fp, kd, kg, q, e = sp.symbols("fp kd kg q e")


def zero(x):
    assert sp.simplify(x) == 0, x


def resp(x):
    """(d ln x / d ln v, d ln x / d ln Lambda)."""
    return tuple(sp.simplify(s * sp.diff(x, s) / x) for s in (v, L))


def times(*pairs):  # response of a product of (response, power)
    return tuple(sp.simplify(sum(p * r[i] for r, p in pairs)) for i in (0, 1))


# F01: homogeneity of degree one, m_p = L F(v/L)
F = sp.Function("F")
mp_gen = L * F(v / L)
zero(v * sp.diff(mp_gen, v) + L * sp.diff(mp_gen, L) - mp_gen)
mp = v**fp * L ** (1 - fp)  # local power law with the same derivatives
me = ye * v / sp.sqrt(2)
# the linear form: share b v/(a L + b v)
a, b = sp.symbols("a b", positive=True)
zero(resp(a * L + b * v)[0] - b * v / (a * L + b * v))

# F02: GMOR with <qq> = -B L^3, f_pi = c L
B, c = sp.symbols("B c", positive=True)
mpi = sp.sqrt(yq * v * B * L**3 / (c * L) ** 2)
assert resp(mpi) == (sp.Rational(1, 2), sp.Rational(1, 2))
# negative control: the pion mass is not linear in v
assert sp.diff(mpi, v, 2) != 0

# F03
Bd = v**kd * L ** (1 - kd)

# F04: Fermi theory
GF = 1 / (sp.sqrt(2) * v**2)
mmu = ym * v / sp.sqrt(2)
tau = 192 * sp.pi**3 / (GF**2 * mmu**5)
zero(mmu * tau - 1536 * sp.pi**3 / ym**4)
assert resp(tau) == (-1, 0)
Rinf = me * al**2 / 2
nu_opt = Rinf
g = (v / L) ** kg
nu_cs = g * al**2 * (me / mp) * Rinf
# negative control: a muon decay rate with m_mu^4 (wrong dimension) would not be blind
assert resp(mmu / (GF**2 * mmu**4)) != (0, 0)

# F05
dm = q - e
# parts: q scales as v, e as Lambda, evaluated at v = L = 1
dm_v = q * v - e * L
five_dm = tuple(x.subs({v: 1, L: 1}) for x in resp(dm_v))
zero(five_dm[0] - q / dm), zero(five_dm[1] + e / dm)
qn = sp.Rational("0.76") + sp.Rational("1.29333251")
assert abs(float(qn / (qn - sp.Rational("0.76"))) - 1.588) < 0.001
assert abs(float(sp.Rational("0.76") / sp.Rational("1.29333251")) - 0.588) < 0.001

expected = {
    "D6-01": [resp(mp), resp(me / mp), resp(mp)],  # third: M_Planck only adds -1 in M
    "D6-02": [resp(mpi), times((resp(mpi), 1), (resp(c * L), -1)), times((resp(mpi), 1), (resp(mp), -1)), times((resp(mmu), 1), (resp(mpi), -1))],
    "D6-03": [resp(Bd), times((resp(Bd), 1), (resp(mp), -1)), times((resp(Bd), 1), (resp(me), -1))],
    "D6-04": [resp(tau), times((resp(nu_cs), 1), (resp(tau), 1)), times((resp(nu_opt), 1), (resp(tau), 1)),
              times((resp(mmu), 1), (resp(tau), 1)), times((resp(mp), 1), (resp(tau), 1))],
    "D6-05": [five_dm, times((five_dm, 1), (resp(mp), -1)), times((five_dm, 1), (resp(me), -1))],
}
loc = {"fp": fp, "kd": kd, "kg": kg, "q": q, "e": e}
cards = json.loads((ROOT / "translation/D6.json").read_text(encoding="utf-8"))["cards"]
assert [card["id"] for card in cards] == sorted(expected)
for card in cards:
    rows = card["responses"]
    assert len(rows) == len(expected[card["id"]])
    for row, want in zip(rows, expected[card["id"]]):
        got = [sp.sympify(row[k], locals=loc) for k in ("v", "L", "M", "dim")]
        zero(got[0] - want[0]), zero(got[1] - want[1])
        zero(got[2] - (-1 if row["of"] == "m_p/M_Planck" else 0))
        zero(sum(got[:3]) - got[3])

# status: SILENT only for the card whose own quantity is blind (D6-04, m_mu tau_mu)
status = {card["id"]: card["status"] for card in cards}
assert status == {i: ("SILENT" if i == "D6-04" else "RESPONDS") for i in expected}
assert times((resp(mmu), 1), (resp(tau), 1)) == (0, 0)

# strange quark: fp = (sigma_piN + sigma_s)/m_p with FLAG 2024 eqs. 444-447, CODATA 2022 m_p (our arithmetic)
MP = 938.27208943
for (pin, dpin), (ss, dss), want in (((42.2, 2.4), (44.9, 6.4), (0.093, 0.007, 0.907, 1.049)),
                                     ((60.9, 6.5), (41.0, 8.8), (0.109, 0.012, 0.891, 1.068))):
    share, err = (pin + ss) / MP, (dpin**2 + dss**2) ** 0.5 / MP
    for got, exp in zip((share, err, 1 - share, 0.952 / (1 - share)), want):
        assert abs(got - exp) < 0.0006, (got, exp)
assert abs(45 / MP - 0.048) < 0.001  # 0.048 is the u, d term alone
# BMW 2015: (QCD)/(QED) = -2.49(23)(29), so e/(q-e) = 1/(2.49 - 1)
ratio, dr = 2.49, (0.23**2 + 0.29**2) ** 0.5
assert abs(1 / (ratio - 1) - 0.67) < 0.005
assert abs(1 + 1 / (ratio + dr - 1) - 1.54) < 0.005 and abs(1 + 1 / (ratio - dr - 1) - 1.89) < 0.005

# held-fixed alternative (R298 F02): high-scale coupling fixed, a_A = 2/9 + 7/9 f_A
hs = lambda f: sp.Rational(2, 9) + sp.Rational(7, 9) * f
zero((hs(1) - hs(fp)) - sp.Rational(7, 9) * (1 - fp))  # ratios rescale by 7/9
zero(hs(1) - 1)  # v-made masses unchanged
assert hs(fp) != fp  # negative control: the two held-fixed lists differ
print("PASS R303")
