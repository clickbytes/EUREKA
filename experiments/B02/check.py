"""B02 offline regression. No scientific evidence is created by these checks."""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tools"))

import batch
import normal_forms as nf
import research
from passports import WEIGHTS, ancestry, premise_diff, priorities, ranked, score


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def invalid(function, *args):
    try:
        function(*args)
    except ValueError:
        return
    raise AssertionError(f"Expected rejection from {function.__name__}")


nodes = batch.catalog()
pins = json.loads((ROOT / "docs/pins.json").read_text())
data = priorities(nodes, pins)
for key, item in nodes.items():
    if "expression" in item:
        reached = batch.closure(nodes, [key])
        expected = {key for key, node in reached.items() if "premise" in node}
        graph = ancestry(nodes, key)
        require(set(graph["premises"]) == expected, key)
        require(set(graph["edges"]) == {(p, k) for k, row in reached.items()
                                        for p in row.get("parents", [])}, key)
diff = premise_diff(nodes, nf.ROOT, nf.NORMAL_ROOT)
require(set(diff["common"]) == {"P001/A01"}, "shared assumption")
require(set(diff["left_only"]) == {"P001/A03"}, "invariant")
require(set(diff["right_only"]) == {"P001/A06"}, "norm")
print("PASS declared ancestry and premise differences")

for key in nf.SNAPSHOTS:
    card = nf.describe(key, nodes[key])
    require(card["numerical_check"]["passed"], key)
    require(set(card["limits"].values()) == {"1"}, key)
invalid(nf.dimension, nf.U + nf.c)
invalid(nf.dimension, nf.sp.log(nf.U))
require(nf.compare(nf.ROOT, nf.NORMAL_ROOT, nodes)["status"] == "incompatible", "units")
require(nf.compare(nf.ROOT, nf.NORMAL_ROOT, nodes, normalize=True)["status"] == "equivalent", "scale")
require(nf.compare(nf.SHARE, nf.NORMAL_ROOT, nodes, zero_share=True)["status"] == "equivalent", "share")
require(nf.compare(nf.NORMAL_ROOT, nf.SHARE, nodes)["grid"]["2"] > 0.4, "share witness")
witness = nf.compare(nf.COMPETING, nf.ROOT, nodes)
require(witness["status"] == "witness" and "1/24" in witness["certificate"], "series")
require(nf.compare("P050/F02", nf.ROOT, nodes)["status"] == "unknown", "no translation")
for field in ("expression", "domain"):
    altered = nodes.copy()
    altered[nf.ROOT] = dict(nodes[nf.ROOT], **{field: "untrusted()"})
    require(nf.compare(nf.ROOT, nf.ROOT, altered)["status"] == "unknown", "source drift")
print("PASS dimensions, guarded equivalence, limits, numerical checks and witnesses")

base = dict.fromkeys(WEIGHTS, 0)
require(score(dict(base, I=1, C=0.5)) == 0.35, "weights")
for value in [-1, 1.1, True, float("nan")]:
    invalid(score, dict(base, T=value))
require(ranked({"B": {"priority": 1}, "A": {"priority": 1}}) == ["A", "B"], "tie")
require((ROOT / "docs/NEXT-FIVE.md").read_text() == research.board(data) + "\n", "stale board")
print("PASS scoring, validation and generated board")

with tempfile.TemporaryDirectory() as folder:
    db = batch.connect(Path(folder) / "queue.sqlite")
    seeds = ranked(data)[:5]
    batch.create(db, "b02", "B02", seeds, False)
    frozen = batch.load(db, "b02")
    for key in seeds:
        job = batch.claim(db, "b02", "fixture", 60)
        packet = batch.packet(job, frozen)
        require(packet["formula"] == key and packet["advisory_context"] == data[key], key)
        require(set(packet["premise_ids"]) == set(ancestry(nodes, key)["premises"]), key)
    db.close()
print("PASS five frozen advisory packets")
for key in research.ANCHORS:
    item = research.upstream(key, pins)
    print(key, item["status"], item["pin"], item["path"], item.get("line"))
