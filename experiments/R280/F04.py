"""R280 F04: premise counts from the register at the pinned commit."""
import copy
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT/"tools"))
from premises import base  # noqa: E402

data = json.loads(subprocess.check_output(["git", "-C", str(ROOT), "show", "1394edc:reconstruction/premises.json"]))


def total(d):
    return set().union(*[base(d, case) for case in d["laws"]])


def users(key):
    return [case for case in data["laws"] if key in base(data, case)]


assert len(total(data)) == 275
assert users("OSP") == ["FR20"] and users("CWT") == ["FR20"] and users("EJO") == ["FR20"]
assert users("CSB") == ["FR29", "FR31", "FR42"]

# atom route for FR20
new = copy.deepcopy(data)
v = new["laws"]["FR20"]["verdicts"]
for key in ("CWT", "OSP", "EJO"):
    del v[key]
added = ["LCP", "GLD", "LOW", "NTP", "ABL", "RDB"]
for key in added:
    assert key not in data["premises"]
    new["premises"][key] = {"origin": "new", "class": "law", "text": key}
for key in added + ["CSB", "EGN", "AEQ"]:
    v[key] = ["NEEDED", "-"]
after = total(new)
assert total(data) - after == {"CWT", "OSP", "EJO"}
assert after - total(data) == set(added)
assert len(after) == 278
assert not {"JQM", "ISL", "SHL"} & set(data["premises"])
assert "LAM" not in data["premises"]
assert len(after | {"JQM", "ISL", "SHL", "LAM"}) == 282
assert "VEC" in total(data) and "VEC" not in data["laws"]["FR20"]["verdicts"]

# merge CWT into CSB
new = copy.deepcopy(data)
v = new["laws"]["FR20"]["verdicts"]
del v["CWT"]
v["CSB"] = ["NEEDED", "-"]
assert len(total(new)) == 274
assert len(total(data)) == 275  # control: the input is unchanged
print("PASS F04")
