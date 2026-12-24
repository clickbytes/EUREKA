"""R289 shared data and counting rules.

Note on reuse: the substitution graph, the refused steps, the low-end steps and the high-end classes are
imported from R272/subs.py and copied from R272/F01.py. R272/subs.py reads only its own frozen snapshot.
The R289 premise list is ledger-snapshot.json in this folder. No script reads the live premises.json.
"""
import json
import sys
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "R272"))
import subs as S  # noqa: E402  (R272 graph and classes)


def _no_dup(pairs):
    keys = [k for k, _ in pairs]
    assert len(keys) == len(set(keys)), "duplicate key in ledger"
    return dict(pairs)


DATA = json.loads((HERE / "ledger-snapshot.json").read_text(), object_pairs_hook=_no_dup)
P, C = DATA["premises"], DATA["laws"]
CLASSES = S.CLASSES
NEWCASES = [c for c in C if c not in S.CASES]          # FR51-FR62


def users(k, cases=None):
    return [c for c in (cases or C) if k in C[c]["verdicts"] and C[c]["verdicts"][k][0] != "REDUNDANT"]


USED = {p for c in C for p, v in C[c]["verdicts"].items() if v[0] != "REDUNDANT"}
DROPPED = sorted(S.USED - USED)                        # no case uses them any more (R273)

# R272 graph. A parent that every case now marks REDUNDANT is itself derived, so it is not listed.
R272SUB = {k: (" ".join(x for x in v[0].split() if x not in DROPPED), v[1]) for k, v in S.SUB.items()}
# Derivations that turn a case's own result around (F01 section B). Not counted; a reading inside the range.
REVERSE = {
    "FWK": "BND",                 # work from one state is at most its energy above the floor
    "ISV": "REL ISO HOM",         # isotropy in every inertial frame, about every event
    "ISE": "HOM ISO",             # isotropy at one point of a homogeneous space gives it at every point
    "LOW": "OSP BND QNT EGN",     # equal steps of energy with a floor have a lowest step
}
# The derivations that those cases make, as edges of the loop test: result of the case <- premises.
CASE_EDGES = {
    "HOM": ("FR51", "ISE ISV"),
    "BND": ("FR54", "FWK"),
    "OSP": ("FR57", "LOW NTP ABL"),
}
SUB = R272SUB
GRAPH = {k: v[0] for k, v in SUB.items()}
KEPT = USED - set(SUB)


def counts(entries):
    c = Counter(P[p]["class"] for p in entries)
    return tuple(c[k] for k in CLASSES)


def ls(entries):
    c = counts(entries)
    return c[0] + c[1]


def lawsym(entries):
    return {p for p in entries if P[p]["class"] in ("law", "symmetry")}


def with_case_edges(graph):
    """The counted graph together with the derivations made inside the cases."""
    assert not set(CASE_EDGES) & set(graph)
    for concl, (case, prem) in CASE_EDGES.items():
        assert C[case]["verdicts"][concl][0] == "REDUNDANT"
        assert all(C[case]["verdicts"][p][0] == "NEEDED" for p in prem.split())
    return {**graph, **{k: v[1] for k, v in CASE_EDGES.items()}}


def check_graph(graph, kept):
    S.acyclic(with_case_edges(graph))
    for k, parents in graph.items():
        if k in kept:
            continue
        for p in parents.split():
            assert p in USED, (k, p)
