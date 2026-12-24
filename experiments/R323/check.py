"""R323: card/verdict bookkeeping and arithmetic. Replay: .venv/bin/python -B experiments/R323/check.py"""
import json, re
from math import pi, exp, sqrt
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
def near(a, b, tol=0.03): assert abs(a - b) <= tol * abs(b), (a, b)

planned = ("D1-04 D3-03 D3-05 D2-04 D7-01 D7-02 D7-03 D7-04 D7-05 D4-01 D4-02 D4-04 D5-02 "
           "D6-02 D6-03 D6-04 D8-01 D8-03 D8-05 D9-02 D9-04 D9-05").split()
cards = {c["id"] for p in (ROOT / "translation").glob("D*.json") for c in json.loads(p.read_text())["cards"]}
assert len(planned) == 22 and set(planned) <= cards
table = (HERE / "NOTES.md").read_text().split("## Final table")[1].split("## Observations")[0]
v = {}
for line in table.splitlines():
    if re.match(r"\| D\d-\d\d \|", line):
        c = [x.strip() for x in line.split("|")[1:-1]]
        assert len(c) == 7 and c[0] not in v and c[-1] in {"test", "imported law only", "no match"}, c
        v[c[0]] = c[-1]
assert sorted(v) == sorted(planned)
assert [k for k in sorted(v) if v[k] == "imported law only"] == ["D3-05", "D4-01", "D4-02", "D6-02", "D9-05"]
assert list(v.values()).count("no match") == 17 and "test" not in v.values()

# D4-01
dev = 1.3806482 / 1.3806497 - 1
u = sqrt(1.9e-6**2 + 2.7e-6**2)
near(dev, -1.09e-6); near(u, 3.3e-6)
assert abs(dev) < u
near(abs(dev) / u, 0.33)
# D4-02
near(sqrt(0.024**2 + 0.03**2), 0.038, 0.02)
assert abs(296.000 - 296.00) <= sqrt(0.024**2 + 0.03**2)
near(0.024 / 296, 82e-6)
# D9-02 (rejected row, arithmetic kept): velocity change at equal elastic constants and lattice spacing
x = 0.99
dc = sqrt(12 / (12 + x * 1.00335)) - 1
near(dc, -0.039)
assert 0.035 < -dc < 0.05
# negative control: a velocity independent of mass, or going as 1/M, does not give 3.9 %
assert not 0.035 < 0.0 < 0.05
assert not 0.035 < 1 - 12 / (12 + x * 1.00335) < 0.05
# D9-05
gamma = 0.5772156649015329
bcs = 2 * pi * exp(-gamma)
near(bcs, 3.528, 1e-3)
assert all(abs(m - bcs) < 0.04 for m in (3.53, 3.55))
assert abs(4.3 - bcs) > 0.04       # control: a strong-coupling ratio would fail
# D3-05
near((4.66 - 4.61) / sqrt(0.07**2 + 0.01**2), 0.71)
near((4.66 - 4.61) / 4.66, 0.011)
near((4.61 - 4.50) / 0.07, 1.6)
assert abs(4.61 - 4.66) < 2 * 0.07 and abs(4.61 - 9.0) > 2 * 0.07   # control: twice 9/2 fails
# D6-02: bound, not a central value
assert 0.94 <= 1
# D7-02 (rejected row, arithmetic kept)
near((3 - 2.865) / 0.155, 0.87)
assert abs(5.743 - 3) > 2 * 0.413       # control: the low-mass band does not give 3
searched = "D2-04 D3-03 D7-01 D7-03 D7-04 D7-05 D8-03 D9-04".split()
unsearched = "D1-04 D4-04 D5-02 D6-03 D6-04 D8-01 D8-05".split()
rejected = "D7-02 D9-02".split()
assert sorted(searched + unsearched + rejected) == sorted(k for k in v if v[k] == "no match")
print("PASS R323")
