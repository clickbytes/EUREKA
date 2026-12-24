"""R314: card/verdict bookkeeping and arithmetic. Replay: .venv/bin/python -B experiments/R314/check.py"""
import json, re
from fractions import Fraction as F
from pathlib import Path
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
def near(a, b, tol=0.03): assert abs(float(a) - b) <= tol * abs(b), (float(a), b)

# Cards and verdicts: each planned card exists and has exactly one verdict row
planned = ([f"D4-0{i}" for i in range(1, 6)] + [f"D5-0{i}" for i in (1, 2, 3)]
           + [f"D6-0{i}" for i in (2, 3, 4, 5)] + [f"D9-0{i}" for i in (1, 2, 3, 4, 5)])
cards = {c["id"] for k in (4, 5, 6, 9) for c in json.loads((ROOT / f"translation/D{k}.json").read_text())["cards"]}
assert set(planned) <= cards
table = (HERE / "NOTES.md").read_text().split("## Final table")[1].split("## Observations")[0]
VERDICTS = {"test", "imported law only", "no match"}
def verdicts(text):
    out = {}
    for line in text.splitlines():
        if re.match(r"\| D\d-\d\d \|", line):
            cells = [c.strip() for c in re.split(r"(?<!\\)\|", line)[1:-1]]
            assert cells[0] not in out, "two verdicts"
            assert cells[-1] in VERDICTS, cells
            out[cells[0]] = cells[-1]
    return out
v = verdicts(table)
assert sorted(v) == sorted(planned)
assert list(v.values()).count("test") == 0
assert list(v.values()).count("imported law only") == 7 and list(v.values()).count("no match") == 10
assert [k for k in sorted(v) if v[k] == "imported law only"] == ["D4-03", "D4-05", "D5-01", "D5-03", "D6-05", "D9-01", "D9-03"]

# Numbers (inputs: see sources.md)
near(abs(1.3806497 - 1.38064852) / (0.0000037**2 + 0.00000079**2)**0.5, 0.31)
near((670999566.90e3 - 670994334606) / 670994334606, 7.8e-6)
near((1.51 - 1.29333205) / (0.16**2 + 0.23**2)**0.5, 0.77)
h_si, u_si, h_w, u_w = 6.62607009, 0.00000020, 6.62606891, 0.00000024
near((h_si - h_w) / h_w, 1.8e-7)
near((h_si - h_w) / (u_si**2 + u_w**2)**0.5, 3.8)
near(5.7 / 2.4, 2.4, 0.02)
# D5-03 hydrogen 2P splitting, kHz
assert abs(9911200 + 1057845.0 - 10969041.571) < (12**2 + 9**2)**0.5
near((12**2 + 9**2)**0.5, 15)
near((9911200 + 1057845.0 - 10969041.571) / 10969041.571 * 1e6, 0.31, 0.05)   # central difference, ppm
near(15 / 10969041.571 * 1e6, 1.4)
lead = 3.289841960e15 * 7.2973525664e-3**2 / 16 / (1 + 1 / 1836.15267) / 1e3   # standard constants
near(1 - lead / 10969041.571, 0.0023)
yr = 3.15576e7
near(1.4e-20 * yr, 4.4e-13)
drift = 1.4e-20 * yr / (1 - 0.048)        # alpha fixed, kg dropped
near(drift, 4.6e-13)
near(drift / 8.4e-17, 5500)

# Scalings of Campbell et al. eqs. 9-11: exponents of (m_e, alpha, m_e/m_p)
Q, CSO, HM, OPT = (1, 2, F(1, 2)), (1, 1, 0), (1, 4, 1), (1, 2, 0)
sub = lambda a, b: tuple(x - y for x, y in zip(a, b))
assert sub(Q, CSO) == (0, 1, F(1, 2))          # c_s/c
assert sub(Q, CSO)[2] == sub(Q, OPT)[2]        # same v/Lambda response as quartz/optical
assert sub(CSO, OPT)[2] == 0                   # cavity/optical: blind to the mass ratio
assert sub(HM, CSO)[2] != 0                    # maser/cavity: not blind

# Negative control: a second verdict for one card, or an unknown verdict, must be rejected
for bad in (table + "\n| D4-01 | x | no match |", "| D4-01 | x | supports STO |"):
    try:
        verdicts(bad)
    except AssertionError:
        pass
    else:
        raise SystemExit("negative control not rejected")
print("PASS R314")
