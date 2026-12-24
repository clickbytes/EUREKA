"""F05: price against the ledger at commit 1394edc and the coherence checks."""
import json
import subprocess
from pathlib import Path

from common import *

ROOT = Path(__file__).resolve().parents[2]
raw = subprocess.run(["git", "-C", str(ROOT), "show", "1394edc:reconstruction/premises.json"],
                     check=True, capture_output=True, text=True).stdout
data = json.loads(raw)
keys, laws = data["premises"], data["laws"]
for k in ("CSB", "MES", "RUN", "TRS", "CPS", "NZT", "ALU", "ICP", "EQW", "SHE", "ADE", "IBS", "SLP", "KER"):
    assert k in keys
for k in ("WTR", "NFB", "FUL", "KTH", "WSW", "TPO"):
    assert k not in keys
assert "FR61" not in laws


def uses(case, key):
    return case in laws and key in laws[case]["verdicts"] and laws[case]["verdicts"][key][0] != "REDUNDANT"


assert [c for c in laws if uses(c, "CSB")] == ["FR29", "FR31", "FR42"]
assert [c for c in laws if uses(c, "MES")] == ["FR11", "FR19", "FR30"]

# FR18: a finite bath gives a bent weight (1 - E/Et); then some permutation breaks the equality
w = [1 - R(e, 10) for e in (0, 1, 2)]
p = [x / sum(w) for x in w]
q = R(9, 10)  # beta fitted to the first two levels
assert p[1] / p[0] == q and p[2] / p[1] != q
assert mean_exp(q, p, trans([perm((0, 2, 1))]), [0, 1, 2], [0, 1, 2]) != 1

# published numbers (An et al., table I, tau = 5 us): -ln<exp(-Wd/kT)> and <Wd/kT>
jar = [(-0.032, 0.037), (-0.033, 0.035), (-0.034, 0.034)]
mean = [(2.573, 0.313), (2.033, 0.245), (1.598, 0.190)]
assert all(abs(v) <= s for v, s in jar) and all(v > 8 * s for v, s in mean)
print("F05 PASS")
