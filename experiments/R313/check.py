"""R313 replay: recompute derived numbers and check the verdict table."""
import json, re
from math import log, sqrt
from pathlib import Path

here = Path(__file__).resolve().parent
root = here.parents[1]
notes = (here / "NOTES.md").read_text()

def near(a, b, tol):
    assert abs(a - b) <= tol, (a, b)

# Dent-Stern-Wetterich Table 1 (4He row) and Table 4
C = {"tau": 0.73, "me": -0.71, "Q": 1.55, "BD": 0.68, "mN": -0.07}
gf = 4 * C["tau"]
me = 1.52 * C["tau"] + C["me"]
dq = 1.59 * C["Q"] - 10.4 * C["tau"]
near(gf, 2.92, 1e-9); near(me, 0.40, 0.01); near(dq, -5.13, 0.01)
near(-4 * C["BD"] + 0.048 * C["mN"], -2.7, 0.03)   # Table 5 mhat row
near(0.048 * C["mN"], -0.003, 0.001)

S = lambda kd: 2.9 + 0.40 - 5.1 + C["BD"] * kd
near(S(-4), -4.52, 1e-9); near(S(-5), -5.20, 1e-9); near(S(-3), -3.84, 1e-9)
near(1.8 / C["BD"], 2.65, 0.01)

# BMW share in place of 1.59
near((1.66 - 1.59) * (C["Q"] - 10.4 / 1.59 * C["tau"]), -0.23, 0.01)

y, ey, t, et = 0.2458, 0.0013, 0.2467, 0.0002
dY, sY = log(y / t), sqrt(ey**2 + et**2) / y
near(dY, -0.0037, 5e-5); near(sY, 0.0054, 5e-5)
for kd, c, e, lim in [(-3, .95, 1.39, 3.7), (-4, .81, 1.18, 3.2), (-5, .70, 1.03, 2.8)]:
    cen, err = dY / S(kd), sY / abs(S(kd))
    near(cen * 1e3, c, .006); near(err * 1e3, e, .006); near((abs(cen) + 2 * err) * 1e3, lim, .06)
    assert abs(cen) + 2 * err < 4e-3

SD = 1.6 + 0.46 - 2.9 + 17
near(SD, 16.16, 1e-9)
dD = log(2.513 / 2.506); sD = sqrt(0.028**2 + 0.083**2) / 2.513
near((abs(dD) + 2 * sD) / SD * 1e3, 4.5, .1)

near(0.0007 / 0.0019, 0.37, 0.005)
near((5.0 + 2 * 9.6) * 1e-15, 2.4e-14, 0.05e-14)
near(1.9e-2 / 4e-3, 5, 0.3)

# negative control: moving G_F alone gives the wrong sign
assert gf > 0 > S(-4), "control"

ids = ["D2-01", "D2-03", "D2-04", "D7-01", "D7-02", "D7-03", "D7-04", "D7-05",
       "D8-01", "D8-03", "D8-04", "D8-05"]
cards = {c["id"] for k in (2, 7, 8)
         for c in json.loads((root / f"translation/D{k}.json").read_text())["cards"]}
table = notes.split("## Final table")[1]
rows = [[x.strip() for x in l.strip("|").split("|")] for l in table.splitlines() if re.match(r"\| D\d", l)]
assert sorted(r[0] for r in rows) == ids
for r in rows:
    assert r[0] in cards and len(r) == 6
    assert r[-1] in {"test", "imported law only", "no match"}, r
    assert (r[-1] == "no match") or r[-2] != "none", r
compared = {"D2-01": "F r^2", "D2-03": "theta", "D8-04": "Y"}   # accepted by review
text = {c["id"]: c for k in (2, 7, 8)
        for c in json.loads((root / f"translation/D{k}.json").read_text())["cards"]}
assert {r[0]: r[-1] for r in rows} == {i: ("imported law only" if i in compared else "no match") for i in ids}
for i, token in compared.items():   # the number bears on the card's own observable
    assert token in text[i]["formula"] + text[i]["objective"] + json.dumps(text[i]["responses"]), i
for i, token in {"D8-01": "N_\\nu", "D8-05": "Omega_K"}.items():   # context numbers are not card quantities
    assert token not in json.dumps(text[i]), i
for r in rows:
    if r[0] not in compared:
        assert r[2].startswith(("context:", "none")), r
print("PASS R313")
