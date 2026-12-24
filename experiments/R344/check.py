"""R344 F01: quotations of P186 match pinned STO; identities and arithmetic of the text."""
import re
import subprocess
from pathlib import Path

import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
STO = ROOT / "related" / "SPECIAL-THEORY-OF-OBJECTIVITY"
COMMIT = "27f8d868ed16cc121bd908dd641cb5859611d6a4"
theory = subprocess.run(["git", "-C", str(STO), "show", f"{COMMIT}:docs/theory.md"],
                        check=True, capture_output=True, text=True).stdout.split("\n")
tex = (ROOT / "papers" / "P186" / "paper.tex").read_text()


def matches(line, quote):
    return len(quote) > 20 and quote.replace("$", "") in theory[line - 1].replace("**", "")


quotes = re.findall(r"\\stoq\{(\d+)\}\{(.+?)\}(?=[ .;,\n]|$)", tex)
assert len(quotes) == tex.count("\\stoq{") >= 6  # every quotation is checked
for line, text in quotes:
    assert matches(int(line), text), (line, text)
# negative control: right words at the wrong line, and one changed word, must fail
assert not matches(13, quotes[1][1]) and not matches(int(quotes[1][0]), quotes[1][1].replace("same", "like"))

# trace of a point particle: T^mn = m u^m u^n / u^0 delta, signature -+++
v, m = sp.symbols("v m", positive=True)
g = 1 / sp.sqrt(1 - v**2)
u = sp.Matrix([g, g * v, 0, 0])
eta = sp.diag(-1, 1, 1, 1)
trace = sp.simplify(m * (u.T * eta * u)[0] / g)
assert sp.simplify(-trace - m * sp.sqrt(1 - v**2)) == 0  # m dtau/dt

# two-origin model and common change
aA, aB, bA, bB = sp.symbols("aA aB bA bB", positive=True)
s, t = sp.symbols("s t")  # s = ln Lambda, t = ln v
mA, mB = aA * sp.exp(s) + bA * sp.exp(t), aB * sp.exp(s) + bB * sp.exp(t)
r = sp.log(mA) - sp.log(mB)
fA, fB = bA * sp.exp(t) / mA, bB * sp.exp(t) / mB
assert sp.simplify(sp.diff(r, t) - (fA - fB)) == 0
assert sp.simplify(sp.diff(r, s) + sp.diff(r, t)) == 0
assert sp.simplify((sp.diff(sp.log(mA * mB), s) + sp.diff(sp.log(mA * mB), t)) - 2) == 0

# closure identity
x, k = sp.symbols("x k")
a = sp.Function("a")(x)
R = 6 * (a.diff(x, 2) / a + a.diff(x)**2 / a**2 + k / a**2)
rhs = 6 * sp.diff(a**2 * a.diff(x), x) + 6 * a * (k - a.diff(x)**2)
assert sp.simplify(a**3 * R - rhs) == 0
flat = sp.sin(x)  # starts expanding, ends contracting, k = 0
val = sp.integrate(sp.simplify((a**3 * R).subs(k, 0).subs(a, flat).doit()), (x, 0, sp.pi))
assert val == -4  # = -6 int sin cos^2
# control: a flat history that only expands has a positive integral, so the ends matter
grow = sp.integrate(sp.simplify((a**3 * R).subs(k, 0).subs(a, sp.exp(x)).doit()), (x, 0, 1))
assert grow.evalf() > 0

# moving point particle, any 3-velocity: trace = -m dtau/dt (signature -+++)
vx, vy, vz, tt = sp.symbols("vx vy vz tt", real=True)
gm = 1 / sp.sqrt(1 - vx**2 - vy**2 - vz**2)
U = gm * sp.Matrix([1, vx, vy, vz])
T = m * U * U.T / U[0]  # coefficient of the spatial delta function
tr = sum(sp.diag(-1, 1, 1, 1)[i, i] * T[i, i] for i in range(4))
assert sp.simplify(tr + m * sp.sqrt(1 - vx**2 - vy**2 - vz**2)) == 0
assert sp.simplify(tr.subs({vx: sp.Rational(3, 5), vy: 0, vz: 0}) + 4 * m / 5) == 0

# drift formula with time-dependent Lambda and v
L, V = sp.Function("L")(tt), sp.Function("V")(tt)
MA, MB = aA * L + bA * V, aB * L + bB * V
assert sp.simplify(sp.diff(sp.log(MA) - sp.log(MB), tt)
                   - (bA * V / MA - bB * V / MB) * sp.diff(sp.log(V / L), tt)) == 0

# k = -1 on the history a = sin t: -4 from the flat part, 6 k int sin = -12
neg = sp.integrate(sp.simplify((a**3 * R).subs(k, -1).subs(a, flat).doit()), (x, 0, sp.pi))
assert neg == -16

# arithmetic of the two bounds today (inputs as recorded, not rederived)
assert abs((3.1 + 2 * 3.4) / 0.954 * 1e-17 - 1.04e-16) < 5e-19
assert abs(7.0e-15 / 2.8e-3 - 2.5e-12) < 1e-20

# arithmetic of the two bounds (P185 constants, not rederived)
Om, eps = sp.Rational(29, 100), sp.Rational(31, 10000)
size = sp.Rational(5159, 10000) * Om / eps
hubble_gyr = 977.79 / 67.4
life = float(sp.Rational(912, 1000) * Om / eps**sp.Rational(3, 2)) * hubble_gyr
assert 48 < size < 49 and 22000 < life < 23000
print(f"{len(quotes)} quotations match; size >= {float(size):.1f}, life >= {life:.0f} Gyr")
print("PASS R344")
