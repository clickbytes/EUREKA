"""R304: exact checks for the D7 translation cards. Usage: python -B experiments/R304/check.py"""
import json
import re
from pathlib import Path

import sympy as sp
from sympy.parsing.sympy_parser import implicit_multiplication, parse_expr, standard_transformations

ROOT = Path(__file__).resolve().parents[2]
v, Lm, M, fp, kn, kh, kc, al, N, Q0, R = sp.symbols("v Lambda M fp kn kh kc alpha N Q0 R", positive=True)
me = v
mp = v**fp * Lm ** (1 - fp)
G = M**-2
sT = 8 * sp.pi * al**2 / (3 * me**2)


def zero(e):
    assert sp.simplify(sp.powsimp(sp.expand_power_base(e, force=True), force=True)) == 0, e


def resp(q):
    lq = sp.expand_log(sp.log(sp.expand_power_base(q, force=True)), force=True)
    return tuple(sp.expand(sp.simplify(s * sp.diff(lq, s))) for s in (v, Lm, M))


# D7-01: electrons turn relativistic at N/R^3 ~ me^3; limit N ~ (M/mp)^3
Nst = (M / mp) ** 3
Mst = Nst * mp
Rst = Nst ** sp.Rational(1, 3) / me
a0 = 1 / (al * me)
zero(G * Mst / Rst - me / mp)

# D7-02: exponents of L from P = G Ms^2/R^4, P = (N/R^3) T, L = R T^4/(n sigma), solved line by line
Ms = N * mp
P = G * Ms**2 / R**4
T = P / (N / R**3)
zero(T - G * Ms * mp / R)


def lum(sigma):
    return R**2 * (1 / ((N / R**3) * sigma)) * T**4 / R


L = lum(sT)
assert sp.simplify(sp.diff(L, R)) == 0
zero(L - G**4 * mp**5 * Ms**3 / sT)
# negative control: with a Kramers-like opacity (sigma ~ n T^-7/2) the radius does not cancel
assert sp.simplify(sp.diff(lum((N / R**3) * T ** sp.Rational(-7, 2)), R)) != 0

# D7-04
LE = 4 * sp.pi * G * Ms * mp / sT
tE = Ms / LE
zero(tE - sT / (4 * sp.pi * G * mp))
zero(LE / me**2 - sp.Rational(3, 2) / al**2 * N * (mp / M) ** 2)
zero(tE * me - sp.Rational(2, 3) * al**2 * M**2 / (me * mp))
# L/L_E ~ (Ms/Mst)^2: algebraic consequence of D7-01, 02, 04 up to pure numbers
zero(L / LE - (Ms / Mst) ** 2 / (4 * sp.pi))

# D7-03
Mh, g = sp.symbols("M_h g", positive=True)
TH = M**2 / (8 * sp.pi * Mh)
S = 4 * sp.pi * (Mh / M) ** 2
zero(S * (TH / M) ** 2 - 1 / (16 * sp.pi))
own = sp.integrate(Mh * (Mh**2 / (g * M**4)), (Mh, 0, N * mp))  # ticks M_h dt, dM/dt = -g M^4/M_h^2
zero(own - (N * mp / M) ** 4 / (4 * g))
zero(own - S.subs(Mh, N * mp) ** 2 / (64 * sp.pi**2 * g))
tau = sp.integrate(Mh**2 / (g * M**4), (Mh, 0, N * mp))

# D7-02 lifetime, unknown nuclear response kn of the energy per nucleon
Q = Q0 * v**kn * Lm ** (1 - kn)
t = N * Q / L
# D7-05, general form and premise A
Mmax = M**3 * Lm ** (-2 - kh) * v**kh
zero(Mmax.subs(kh, -2 * fp) - M**3 / mp**2)

THN = TH.subs(Mh, N * mp)
expected = {
    "D7-01": [resp(Mst), resp(Nst), resp(Rst / a0), resp(G * Mst / Rst)],
    "D7-02": [resp(L), resp(L / me**2), resp(L / LE), resp(t * me), resp((t / tE).subs(N, sp.Symbol("x", positive=True) * Nst))],
    "D7-03": [resp(THN), resp(THN / me), resp(S.subs(Mh, N * mp)), resp(own), resp(tau * me)],
    "D7-04": [resp(LE), resp(LE / me**2), resp(tE), resp(tE * me)],
    "D7-05": [resp(Mmax), resp(Mmax / mp), resp(Mmax / Mst), resp((v / Lm) ** kc)],
}
cards = json.loads((ROOT / "translation/D7.json").read_text(encoding="utf-8"))["cards"]
assert [c["id"] for c in cards] == sorted(expected)
names = {"fp": fp, "kn": kn, "kh": kh, "kc": kc}
for card in cards:
    assert len(card["responses"]) == len(expected[card["id"]])
    for row, want in zip(card["responses"], expected[card["id"]]):
        got = [sp.sympify(row[k], locals=names) for k in ("v", "L", "M")]
        for a, b in zip(got, want):
            zero(a - b)
        zero(sum(got) - sp.sympify(row["dim"]))
# objective strings: parse the monomials written in the cards and compare with the derived quantities
f, mue, C0, Ns = sp.symbols("f mu_e C N_s", positive=True)
words = {"al": al, "me": me, "mp": mp, "M": M, "N": N, "Q": Q, "f": f, "mue": mue, "C": C0, "Mh": Mh, "g": g, "pi": sp.pi}


def mono(tex):
    tex = tex.replace(r"\,", " ")
    tex = re.sub(r"/(\d+)(\\pi|g\b|\\alpha\^2)", r"/(\1 \2)", tex)  # LaTeX /16\pi, /4g, /2\alpha^2 mean one denominator
    for old, new in ((r"\alpha", " al "), (r"\mu_e", " mue "), (r"\pi", " pi "), ("m_p", " mp "), ("m_e", " me "), ("M_h", " Mh ")):
        tex = tex.replace(old, new)
    tex = re.sub(r"\^\{([^}]*)\}", r"**(\1)", tex).replace("^", "**")
    return parse_expr(tex, local_dict=words, transformations=standard_transformations + (implicit_multiplication,))


card = {c["id"]: c for c in cards}


def written(i, pattern):
    found = re.search(pattern, card[i]["objective"])
    assert found, (i, pattern)
    return mono(found.group(1))


zero(written("D7-01", r"N_\\star=M_\\star/m_p=(.*?)\$") - C0 / mue**2 * (M / mp) ** 3)


def pure(q):  # equal up to a pure number
    assert not sp.powsimp(sp.expand_power_base(q, force=True), force=True).free_symbols, q


pure(written("D7-02", r"L/m_e\^2\\propto(.*?)\$") / (L / me**2))
life = f * N * Q / L * me
pure(written("D7-02", r"m_e t\\propto (.*?)\$ up to pure numbers") / life)
old = mono(r"\alpha^2 f (Q/m_e) (m_e/m_p)^2 N^{-2}(M/m_p)^8")  # negative control: the string that was wrong
assert sp.powsimp(sp.expand_power_base(old / life, force=True), force=True).free_symbols
zero(written("D7-03", r"S=(4\\pi \(M_h/M\)\^2)\$") - S)
zero(written("D7-03", r"\^2=(1/16\\pi)\$") - S * (TH / M) ** 2)
zero(written("D7-03", r"k_BT/m_ec\^2=(.*?)\$") - THN / me)
zero(written("D7-03", r"own ticks \$(.*?)\$") - own)
zero(written("D7-04", r"L_E/m_e\^2=(.*?)\$") - LE / me**2)
zero(written("D7-04", r"m_et_E=(.*?)\$") - tE * me)
zero(written("D7-05", r"M_\{\\max\}/m_p=(.*?)\$") - (M / mp) ** 3)
zero(Mmax.subs(kh, -2 * fp) / mp - (M / mp) ** 3)
assert card["D7-03"]["status"] == "REWRITTEN" and all(c["reviewed"] == {} for c in cards)
# negative control: letting the nucleon follow v entirely is not the card's vector
assert resp(Nst) != resp(Nst.subs(fp, 1))
print("PASS R304")
