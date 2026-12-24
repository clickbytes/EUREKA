"""R312: arithmetic of the quoted numbers and verdict bookkeeping. Replay: .venv/bin/python -B experiments/R312/check.py"""
import json, re
from math import sqrt, hypot
from pathlib import Path
here = Path(__file__).resolve().parent
root = here.parents[1]
def near(a, b, tol=0.03): assert abs(a - b) <= tol * abs(b), (a, b)

# D1-01 MICROSCOPE
s = hypot(2.3e-15, 1.5e-15)
near(1.5e-15 + 2 * s, 7.0e-15)
# D1-02 Rainville: consistent with zero; "at least 0.00004 %"
assert abs(-1.4e-7) < 4.4e-7
near(4.4e-7, 0.00004 / 100, 0.11)
# D1-04 Parker (related determination only, no verdict rests on it)
near(0.88 / 0.36, 2.44)
# D1-03, D1-05 Botermann
beta = 0.338
assert abs(1.5e-9) < 2.3e-9
near(2.3e-9 / beta**2, 2.0e-8, 0.02)
near(1 / sqrt(1 - beta**2), 1.0625, 0.001)
# D3-01 exponent consistent with zero (reviewer's abstract reading)
assert abs(2.7e-16) < 3.1e-16
# D3-01 photon mass -> length
near(197.327e-9 / 1e-14, 2e7, 0.02)          # hbar c in eV m, standard value, source not opened
# D3-02 interval contains zero
assert -5.8e-12 < 0 < 1.2e-11
# D3-04 Thomson ratios: hydrogen compatible with 1
assert abs(0.94 - 1) < 0.16
# D3-05 helium (related check only)
d = 0.5172544 - 0.51725408
assert hypot(1.0e-6, 5e-8) > 3 * abs(d)
near(d / 0.5172544, 0.62e-6)

# negative control: the series gamma = 1 + beta^2/2 must be rejected by the D1-03 number
bad = (1 + beta**2 / 2) * sqrt(1 - beta**2) - 1
assert abs(bad - 1.5e-9) > 5 * 2.3e-9

# every card exists and has exactly one verdict
cards = [c["id"] for f in ("D1", "D3") for c in json.loads((root / "translation" / f"{f}.json").read_text())["cards"]]
table = (here / "NOTES.md").read_text().split("## Final table")[1].split("Count:")[0]
rows = [[x.strip() for x in l.strip("|").split("|")] for l in table.splitlines() if re.match(r"\| D\d-\d\d ", l)]
assert sorted(r[0] for r in rows) == sorted(cards) and len(rows) == 10
allowed = ("test", "imported law only", "no match")
assert all(r[-1] in allowed for r in rows)
assert [sum(r[-1] == v for r in rows) for v in allowed] == [1, 6, 3]
print("PASS R312")
