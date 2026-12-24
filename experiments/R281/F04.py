"""R281 F04: recount on the ledger at commit 1394edc with R272's substitution graph, and loop check."""
import copy, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "R272"))
import subs  # frozen copy of the ledger, graph and counting rules

ROOT = HERE.parents[1]
frozen = json.loads(subprocess.check_output(["git", "-C", str(ROOT), "show", "1394edc:reconstruction/premises.json"]))
assert subs.DATA == frozen
P, L = frozen["premises"], frozen["laws"]
used = lambda laws: {k for v in laws.values() for k, x in v["verdicts"].items() if x[0] != "REDUNDANT"}
assert sorted(c for c, l in L.items() if "FLX" in l["verdicts"]) == ["FR08", "FR27", "FR34"]
assert [c for c, l in L.items() if "SRM" in l["verdicts"]] == ["FR34"]
FR09 = {k for k, x in L["FR09"]["verdicts"].items() if x[0] != "REDUNDANT"}
assert FR09 == {"MTO", "NBG", "ORD", "LOC", "DIM", "DIV", "SRE", "MET", "TOR", "MIN"}

add = {"FR08": FR09 | {"FLT", "STA", "ZLA"}, "FR27": FR09 | {"ZLA"}, "FR34": FR09 | {"STA", "ZLA"}}
drop = {"FR08": {"FLX"}, "FR27": {"FLX"}, "FR34": {"FLX", "SRM"}}


def revise(cases):
    new = copy.deepcopy(L)
    for c in cases:
        for k in drop[c]:
            del new[c]["verdicts"][k]
        for k in add[c]:
            new[c]["verdicts"].setdefault(k, ["UNRESOLVED", ""])
    return new


graph = dict(subs.GRAPH, FLX="SRE DIV MTO ORD DIM LOC FLT STA ZLA")
subs.acyclic(graph)                                  # raises on a loop, SRC (uses FLX) included
assert "FLX" in graph["SRC"].split()
try:                                                 # negative control: gravity resting on the flux law
    subs.acyclic(dict(graph, MET="FLX"))
except ValueError:
    pass
else:
    raise AssertionError("loop not detected")

before = used(L) - set(subs.GRAPH)
assert subs.ls(before) == 103
after = used(revise(add)) - set(graph)
assert subs.ls(after) == 102
assert before - after == {"FLX", "SRM"} and not after - before
assert P["FLX"]["class"] == "law" and P["SRM"]["class"] == "domain"
# every entry a case gains rests only on entries that are still kept
for c in add:
    gained = add[c] - set(L[c]["verdicts"])
    roots = set().union(*(subs.roots(k, graph) for k in gained))
    assert roots <= after, (c, roots - after)
roots34 = set().union(*(subs.roots(k, graph) for k in add["FR34"] - set(L["FR34"]["verdicts"])))
assert roots34 == set("ACT BLK LNK LOC MIN MTO NBG ORD STA ZLA".split()), roots34
# this run: FR34 keeps its claim, so FLX stays
assert "FLX" in used(revise(["FR08", "FR27"]))
print("PASS F04: FLX stays; if all three cases are revised, 103 -> 102; no loop, no new key")
