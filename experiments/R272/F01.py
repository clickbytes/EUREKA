"""R272/F01: substitution, counts and range."""
import json
import sys
from pathlib import Path

import sympy as sp

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subs import (HERE, P, CASES, USED, KEPT, SUB, R257, NEW, GRAPH, MATERIAL, used_in, counts, ls,
                  acyclic, REFUSED_NEW)

LOW_STEPS = [
    ("SCL and NOF read as regime clauses", "SCL NOF"),
    ("material and sample clauses read as domain", " ".join(MATERIAL)),
    ("EQW read as a preparation", "EQW"),
    ("IEO read as a statement about the state", "IEO"),
    ("new entries about one system or preparation read as domain",
     "INC ADV SPE SHR INR CSY SYM ONR XPO CPS AEQ ALU RVS"),
]
HIGH_CLASS = [("UNQ read as a group property", "UNQ"), ("CEL, KER, STR, REG read as laws", "CEL KER STR REG"),
              ("CBF and NIW read as laws", "CBF NIW")]
CONTESTED = {k for k, v in SUB.items() if v[1] in ("priced", "R231c")}


def ranges(graph_keys):
    kept = USED - set(graph_keys)
    head = ls(kept)
    low = set(kept)
    rows = [("listed", head)]
    for name, keys in LOW_STEPS:
        step = set(keys.split())
        assert step <= low and all(P[k]["class"] in ("law", "symmetry") for k in step), name
        low -= step
        rows.append((name, ls(low)))
    high = ls(USED - (set(graph_keys) - CONTESTED))
    rows.append(("priced and contested substitutions refused", high))
    for name, keys in HIGH_CLASS:
        step = keys.split()
        assert all(k in USED - set(graph_keys) and P[k]["class"] not in ("law", "symmetry") for k in step), name
        high += len(step)
        rows.append((name, high))
    return head, ls(low), high, rows


def main():
    # the 36 cases of R257 are unchanged in this ledger, so its numbers must come back
    old = json.loads((HERE.parent / "R257/ledger-snapshot.json").read_text())
    for c, v in old["laws"].items():
        assert CASES[c]["verdicts"] == v["verdicts"], c
    assert all(P[k] == v for k, v in old["premises"].items())
    u36 = used_in(old["laws"])
    assert (len(u36), len(u36 - set(R257))) == (219, 182)
    assert len(CASES) == 50 and all(c["status"] == "reviewed" for c in CASES.values())
    assert (len(P), len(USED), counts(USED)) == (292, 278, (110, 24, 120, 24))
    # evidence: every verdict has one value, a case page exists
    for c, v in CASES.items():
        assert (HERE.parents[1] / v["page"]).exists(), c
        assert all(x[0] in ("NEEDED", "REDUNDANT", "UNRESOLVED") for x in v["verdicts"].values())

    acyclic(GRAPH)
    try:
        acyclic({**GRAPH, "FIN": "FSL"})
    except ValueError:
        pass
    else:
        raise AssertionError("loop not caught")
    for k, (parents, _) in SUB.items():
        assert k in USED and set(parents.split()) <= USED, k
    # R257 derivations only, then the corrected substitution
    assert (len(USED - set(R257)), counts(USED - set(R257)), ls(USED - set(R257))) == (241, (87, 16, 118, 20), 103)
    assert (len(KEPT), counts(KEPT), ls(KEPT)) == (240, (87, 16, 117, 20), 103)
    # second round: FR10, one of the 36, uses LGT, and VEC does not cover it either
    assert CASES["FR10"]["verdicts"]["LGT"][0] == CASES["FR10"]["verdicts"]["HGG"][0] == "NEEDED"
    same_rule = u36 - (set(R257) - {"LGT"})
    assert (len(same_rule), ls(same_rule)) == (183, 82)
    both = u36 - (set(R257) - {"LGT", "KRE", "QKE"})
    assert "FLO" not in u36 and P["FLO"]["class"] == "law" and (len(both), ls(both)) == (185, 84)
    r36 = set(R257) - {"LGT"}
    assert (len(USED - r36), ls(USED - r36)) == (242, 104)
    assert all("FLO" in GRAPH[k].split() for k in ("KRE", "QKE"))
    # derived entries of R257 that the new cases use, and therefore had to be covered again
    new_cases = [c for c in CASES if int(c[2:]) > 36]
    again = used_in(new_cases) & set(R257)
    assert again == {"WAV", "LGT"}, again
    # LGT and VEF: the parent VEC says no other field is present; FR50 has a charge and another field
    assert "VEC" in REFUSED_NEW["LGT"].split() and "no other field" in P["VEC"]["text"]
    assert CASES["FR50"]["verdicts"]["MCP"][0] == "NEEDED" and "VEC" not in CASES["FR50"]["verdicts"]
    assert "momentum" not in P["QNT"]["text"]

    head, low, high, rows = ranges(SUB)
    assert (head, low, high) == (103, 79, 130), (head, low, high, rows)
    # the other readings of the three refused steps
    for extra, expected in (({"LGT", "VEF", "FLO"}, (100, 76)), ({"LGT", "FLO"}, (101, 77)),
                            ({"LGT"}, (102, 78)), (set(), (103, 79))):
        k = USED - set(SUB) - extra
        low_set = set(k)
        for _, keys in LOW_STEPS:
            low_set -= set(keys.split())
        assert (ls(k), ls(low_set)) == expected, (extra, ls(k), ls(low_set))
    # readings named by R257 or the review and not taken
    low_set = set(KEPT)
    for _, keys in LOW_STEPS:
        low_set -= set(keys.split())
    assert ls(low_set - {"ONF", "GDC", "QFD"}) == 76
    assert all(p in USED and P[p]["class"] not in ("law", "symmetry") for p in ("NMM", "LIN", "GAL"))

    # ADV: Galilean invariance alone fixes the coefficient, but the FR41 fluid is driven from outside
    c, V, u, ux = sp.symbols("c V u u_x")
    ut = sp.symbols("u_t")
    boosted = (ut - V * ux) + c * (u + V) * ux
    assert sp.solve(sp.expand(boosted - (ut + c * u * ux)), c) == [1]
    assert "CLS" not in CASES["FR41"]["verdicts"]
    # FLO: FR05 lists QNT and not FLO; FR43 lists FLO and marks QNT redundant
    v5, v43 = CASES["FR05"]["verdicts"], CASES["FR43"]["verdicts"]
    assert v5["QNT"][0] == "NEEDED" and "FLO" not in v5
    assert v43["FLO"][0] == "NEEDED" and v43["QNT"][0] == "REDUNDANT"

    # candidates that would not shorten the list: their other clauses are not ledger keys
    for missing in ("OEN", "MSL", "HL2", "VTX", "FIRST"):
        assert missing not in P, missing
    assert {"EGN", "AEQ", "IRR", "CPS", "NZT", "ALU", "ICP", "ADC", "LGT", "VEF", "FLO"} <= KEPT
    assert {"CNT", "OSP", "CAN", "CWT", "CSB", "IDN", "GIT", "QNT"} <= KEPT

    for row in rows:
        print(row)
    for cl in ("law", "symmetry", "domain", "definition"):
        keys = [p for p in P if p in KEPT and P[p]["class"] == cl]
        print(cl, len(keys), " ".join(keys))
    print("PASS F01")


if __name__ == "__main__":
    main()
