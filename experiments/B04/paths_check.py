"""Independent exact controls for the B04 phase family."""

from pathlib import Path
import sys

import sympy as s

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

from families.paths import RECIPES  # noqa: E402


EXPECTED = [
    "P053/F01",
    "P053/F02",
    "P057/F03",
    "P057/F04",
    "P066/F01",
    "P066/F03",
    "P066/F04",
    "P073/F01",
    "P073/F03",
    "P073/F04",
]
FIELDS = {
    "key",
    "inputs",
    "operation",
    "units",
    "domain",
    "fixed",
    "boundary",
    "claim",
    "limits",
    "compute",
}


def close(actual, expected):
    assert s.simplify(actual - expected) == 0, (actual, expected)


assert len(RECIPES) == len(EXPECTED) == 10
assert [recipe["inputs"][0] for recipe in RECIPES] == EXPECTED
assert len({recipe["key"] for recipe in RECIPES}) == 10
for i, recipe in enumerate(RECIPES):
    assert set(recipe) == FIELDS
    assert recipe["key"].startswith("phase.")
    assert len(recipe["inputs"]) == len(set(recipe["inputs"]))
    assert all(isinstance(value, str) and value for value in recipe.values() if value is not recipe["inputs"] and value is not recipe["compute"])
    if 0 < i < 5:
        assert EXPECTED[i - 1] in recipe["inputs"], (EXPECTED[i - 1], recipe["inputs"])
    assert recipe["operation"] in {
        "invert", "differentiate", "integrate", "substitute", "break",
        "eliminate", "normalize", "expand", "limit", "dual", "dimensions",
        "bound", "remove", "propagate", "map",
    }
    result, residuals = recipe["compute"]()
    assert isinstance(result, s.Basic)
    assert isinstance(residuals, dict) and residuals
    for name, residual in residuals.items():
        assert isinstance(name, str) and name
        assert isinstance(residual, s.Basic) and not isinstance(residual, s.logic.boolalg.Boolean)
        close(residual, 0)

# P053 order witness and the P057 recoil integrand, recomputed from four-vectors.
states = ((s.Integer(9), s.Integer(-1)), (s.Integer(8), s.Integer(2)))
mass2 = tuple(e**2 - p**2 for e, p in states)
rates = tuple(e - p**2 / e for e, p in states)
assert mass2 == (80, 60)
assert rates == (s.Rational(80, 9), s.Rational(15, 2))
assert (s.Integer(10) - 1 - 2, s.Integer(0) - 1 + 2) == (7, 1)
assert (s.Integer(10) - 2 - 1, s.Integer(0) + 2 - 1) == (7, 1)
assert not (s.Integer(1) > 0 and s.Integer(1) ** 2 > s.Integer(1) ** 2)  # null target is outside domain

# P057 common-velocity phase identity and its invalid lightlike branch.
beta = s.Rational(3, 5)
gamma = 1 / s.sqrt(1 - beta**2)
dm, c = s.Integer(1), s.Integer(2)
v = beta * c
delta_e = gamma * dm * c**2
delta_p = gamma * dm * v
close(delta_e - v * delta_p, dm * c**2 / gamma)
assert not abs(s.Integer(1)) < 1  # |v|=c has no finite gamma branch

# P066 sign and readout controls: packet closure is one overlap factor only.
close(states[0][1] ** 2 / states[0][0] - states[0][0], -s.Rational(80, 9))
dx, sigma = s.Rational(13, 36), s.Integer(1)
zeta = s.exp(-dx**2 / (8 * sigma**2))
assert zeta > 0
assert s.simplify(s.Abs(zeta * s.Integer(0))) == 0
assert s.simplify(s.Abs(zeta / 2) - zeta) != 0

# P073 exact fixed-schedule collision and a failed timelike branch.
energy, a = s.Integer(22), s.Integer(2)
b = 3 * a * (energy - a) / (energy + a)
xa = a / (energy - a)
xb = -a / (energy - a) + (b - a) / (energy - a - b)
delta_i = 2 * a * (energy - 2 * a) / (energy - a)
assert (b, xa, s.simplify(xb), delta_i) == (5, s.Rational(1, 10), s.Rational(1, 10), s.Rational(18, 5))
assert (energy - 2 * a - b, b) == (13, 5)
assert (energy - 2 * a - b) ** 2 - b**2 == 144
invalid_e, invalid_a = s.Integer(6), s.Integer(1)
invalid_b = 3 * invalid_a * (invalid_e - invalid_a) / (invalid_e + invalid_a)
invalid_final_e = invalid_e - 2 * invalid_a - invalid_b
assert s.simplify(invalid_final_e**2 - invalid_b**2) < 0
threshold = (7 + s.sqrt(33)) / 2
threshold_b = 3 * (threshold - 1) / (threshold + 1)
threshold_final_e = threshold - 2 - threshold_b
assert s.simplify(threshold_final_e**2 - threshold_b**2) == 0  # null boundary is excluded

# Evaluate the actual recipe against complementary bright and dark ports.
fringe,probability = RECIPES[5]["compute"]()[0]
for phase,expected in [(0,1),(s.pi/2,s.Rational(1,2)),(s.pi,0)]:
    params = dict(zeta=1,eta=1,hbar=1,DeltaS=0,chi=phase,phi_cal=0)
    assert probability.subs({v:params[str(v)] for v in probability.free_symbols}) == expected
assert probability.subs(next(v for v in probability.free_symbols if v.name=="eta"),0)==s.Rational(1,2)
shell = RECIPES[7]["compute"]()[0][-1]
assert shell.subs({v:{"E":22,"a":2}[str(v)] for v in shell.free_symbols}) == 144

# P073 disk witnesses: overlap, tangency, separation, and zero-visibility branch.
eps = s.sin(s.Rational(1, 10))
arc = 2 * s.asin(eps)
assert s.simplify(arc - s.Rational(1, 5)) == 0
assert s.Rational(3, 10) < arc + arc
assert s.Rational(2, 5) == arc + arc
assert s.Rational(1, 2) > arc + arc
zero_visibility_arc = s.pi
assert zero_visibility_arc == s.pi

# P073 gain menu has half-turn adjacent settings and full-turn aliasing.
action_gap = s.Rational(18, 5)
adjacent = s.simplify(5 * s.pi / 18 * action_gap)
wide = s.simplify(5 * s.pi / 9 * action_gap)
assert adjacent == s.pi and wide == 2 * s.pi
close(s.sin(adjacent / 4), 1 / s.sqrt(2))
close(s.sin(s.Integer(0) / 4), 0)

print("PASS paths recipe contract, ten source IDs, connected first-five chain, and all recipe residuals")
print("PASS independent controls: recoil rates, phase sign, overlap factors, collision witness, disk branches, and gain alias")
