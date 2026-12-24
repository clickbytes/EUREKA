"""R274 F04: price. Audit the ledger rows used in the table (read only)."""
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))
import premises as P  # noqa: E402

data = json.loads(subprocess.check_output(['git', '-C', str(ROOT), 'show', 'dd8d213:reconstruction/premises.json']))  # the ledger that this run used
laws, keys = data["laws"], ("REL", "ISO", "HOM", "BOO")
direct = {c for c, l in laws.items() if set(l["verdicts"]) & set(keys) and c != "FR51"}
base = {c for c in laws if P.base(data, c) & set(keys) and c != "FR51"}
page = (ROOT / "reconstruction" / "FR51.md").read_text()
note = (Path(__file__).parent / "F04.md").read_text()
for case in sorted(direct | base):
    assert case in note, case
for case, key, verdict in (("FR06", "HOM", "NEEDED"), ("FR12", "HOM", "NEEDED"), ("FR24", "HOM", "NEEDED"),
                           ("FR08", "ISO", "NEEDED"), ("FR27", "HOM", "REDUNDANT"), ("FR39", "HOM", "REDUNDANT"),
                           ("FR40", "HOM", "UNRESOLVED"), ("FR02", "HOM", "NEEDED")):
    assert laws[case]["verdicts"][key][0] == verdict
def traded(case):
    """Base set after the case's direct HOM is replaced by ISE and FLT."""
    out = set()
    for key, (verdict, _) in laws[case]["verdicts"].items():
        if verdict == "REDUNDANT" or key == "HOM":
            continue
        source = data["premises"][key].get("from")
        out |= P.base(data, source) if source else {key}
    return out | {"ISE", "FLT"}


count = {c: (len(P.base(data, c)), len(traded(c))) for c in ("FR06", "FR12", "FR24")}
assert count == {"FR06": (14, 16), "FR12": (6, 7), "FR24": (12, 13)}
assert "HOM" in traded("FR06") and "ISO" in traded("FR06")  # inherited through BOO
assert "HOM" not in traded("FR12") and "HOM" not in traded("FR24")
# FR24's note R239/F01 also uses BOO; with it counted, HOM returns through FR02.
boo = P.base(data, "FR02")
assert (len(P.base(data, "FR24") | boo), len(traded("FR24") | boo)) == (17, 19)
assert "BOO" not in laws["FR24"]["verdicts"]
assert not {"ISE", "ISV", "CNX", "FLS"} & set(data["premises"])
assert page
print("PASS R274 F04")
