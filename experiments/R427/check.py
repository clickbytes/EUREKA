"""R427: arithmetic of the changed STO numbers from stated inputs (no STO tree needed)."""
import json
import math
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent


def near(x, printed, tol=0.03):
    assert abs(x / printed - 1) < tol, (x, printed)


# N5: E3/Cs ratio -3.1(3.4)e-17 per year, Higgs fraction 0.048, Cs quark term 0.002
n5 = (3.1 + 2 * 3.4) * 1e-17 / (1 - 0.048 + 0.002)
near(n5, 1.04e-16)
# N4: MICROSCOPE |eta| bound over |charge difference Ti-Pt| is D = 2.5e-12 (rounded STO output)
D = (1.5 + 2 * math.hypot(2.3, 1.5)) * 1e-15
q = lambda A, Z: (0.093 - 0.036 * A ** (-1 / 3) - 1.4e-4 * Z * (Z - 1) / A ** (4 / 3)
                  - 0.020 * (A - 2 * Z) ** 2 / A ** 2 + 0.0017 * (A - 2 * Z) / A + 5.5e-4 * Z / A)
D /= abs(q(47.9, 22) - q(195.1, 78))
near(D, 2.5e-12)
dq = math.sqrt(2) * 0.02
near(D / dq, 8.7e-11)
near(D / dq / (0.093 * dq), 3.3e-8)
# N6: ratio precision 5e-12/4.707072615078, K_q 1.19e4 (superseded), alpha drift 1.0(1.1)e-18
eps, kq = 5e-12 / 4.707072615078, 1.19e4
near(2 * math.sqrt(2) * eps / kq / n5, 2.4)
floor = 0.82e4 * (1.0 + 2 * 1.1) * 1e-18 / kq
near(floor, 2.2e-18)
near(n5 / floor, 47)
for sem, months, b in ((1.4e-13, 4, 2.4e-16), (1.1e-13, 7, 1.1e-16)):
    near(2 * math.sqrt(12) * sem / (months / 12) / kq, b)
for old, new in ((8, 6.95), (15, 13.0)):  # fixed cadence: slope error ~ span^-1.5
    near(old * (8.4e-17 / n5) ** (2 / 3), new)
assert 8 * 8.4e-17 / n5 < 6.6  # control: linear scaling would not give "7 to 13"
# N7, N8
h0, om, orad, z = 67.4 / 977.8e9, 0.315, 9.1e-5, 1100
hrec = h0 * math.sqrt(om * (1 + z) ** 3 + orad * (1 + z) ** 4)
near(n5 / hrec * ((1 + z) ** 1.5 + 1), 2.3e-6)
near(n5 / (h0 * math.sqrt(om)), 2.7e-6)
near(math.log(1e-2 * h0 / n5) / math.log(1 + z), 1.26, 0.005)
near(n5 * (1 + z) ** 0.75 / (0.75 * math.sqrt(8 / 3 - 1) * h0), 3.0e-4)
# N10
share = om * (1 + z) ** 3 / (om * (1 + z) ** 3 + orad * (1 + z) ** 4) * (om - 0.0493) / om
d = 1e-2 / math.sqrt(6 * share * 0.038)
near(d, 0.026)
near(d * math.sqrt(2), 0.037)
near(D / (math.sqrt(2) * d) / (0.093 * math.sqrt(2) * d), 2e-8, 0.05)
# N12 printed values against each other
near(5.08e-29 / 7.4e-30, 6.9)
near(math.log10(5.08e-29 / 7.4e-30), 0.84)

# the two edit lists are well formed; P186 edits each occur once unless already applied
for name in ("sto-edits.json", "p186-edits.json"):
    edits = json.loads((HERE / name).read_text())
    assert edits and all(set(e) == {"file", "old", "new"} and e["old"] != e["new"] for e in edits)
    assert len({(e["file"], e["old"]) for e in edits}) == len(edits)
# P186 as committed in this round; later revisions may change the wording again
tex = subprocess.run(["git", "show", "9ee28a62ed9663f458a2bbb9dc10258d6dd3c076:papers/P186/paper.tex"], cwd=ROOT, capture_output=True, text=True, check=True).stdout
p = json.loads((HERE / "p186-edits.json").read_text())
# second-round edits (review-edits.json, round2.py) rewrote parts of the first-round text
second = [e for e in json.loads((HERE / "review-edits.json").read_text()) if e["file"].startswith("papers/")]
def current(s):
    for e in second:
        s = s.replace(e["old"], "\0")
    return [x for x in s.split("\0") if x.strip()]
for e in p:
    assert all(x in tex for x in current(e["new"])), e["new"][:80]
assert all(e["old"] not in tex or e["old"] in e["new"] for e in second)
print("PASS R427")
