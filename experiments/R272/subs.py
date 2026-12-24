"""R272 shared data: the ledger snapshot (commit 1394edc), the substitution graph and the counting rules.

The counting rules, the accepted derivations and the classes are those of R257/subs.py.
"""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent


def _no_dup(pairs):
    keys = [k for k, _ in pairs]
    assert len(keys) == len(set(keys)), "duplicate key in ledger"
    return dict(pairs)


DATA = json.loads((HERE / "ledger-snapshot.json").read_text(), object_pairs_hook=_no_dup)
P, CASES = DATA["premises"], DATA["laws"]
CLASSES = ("law", "symmetry", "domain", "definition")

# ---- R257 graph, unchanged ----
FRAME = "REL ISO HOM UNQ FIN CTX CTV"
FREE = "REL ISO HOM UNQ GAL CTX CTV"
GRAV = "SRE DIV MTO ORD DIM LOC"
R257 = {
    "BOO": (FRAME, "R231"), "ONE": (FRAME, "R231c"),
    "WAV": ("PHA STR ACT HOM BOO FIN DGE2", "R231"),
    "LGT": ("ACT FIN BOO ONE HOM DIM LOC VEC SCL ANA BND", "R231"),
    "DIV": ("ACT NBG", "R231c"), "SRE": ("ACT MTO MET", "R231c"), "TOR": ("MTO MET", "R231c"),
    "PFF": ("MET RAT NOF", "R231"), "ALG": (GRAV + " MET FLT STA ZLA", "R231c"),
    "SRC": ("SRE FLX BOO CON LOC FLT STA ZLA", "R231c"), "MUL": ("", "R231"),
    "CON": ("ACT WHL LOC HOM SEP CLS STR BOO", "priced"), "EAF": ("ACT WHL HOM CLS LOC BOO", "priced"),
    "MET": ("BLK LNK", "priced"), "LKS": ("LNK", "priced"),
    "KRE": ("BOO FIN FST STR ACT WAV SHW BOR QNT SPC", "priced"), "EJO": ("LIN ACT HOM", "priced"),
    "QKE": ("WAV SHW BOR QNT SPC LNE KRE", "priced"), "DGE3": ("DIM", "exact"),
    "XCL": ("LBC PSN BND FIN FRF FNC SPN LAB DIM BOO HOM", "priced"), "CHS": ("GFL ANM LMT NRN", "priced"),
    "EIV": (GRAV, "exact"), "TEQ": ("SRE DIV", "exact"), "AMS": (GRAV, "exact"),
    "EBL": ("SRE DIV IEO", "exact"), "GSM": (GRAV, "priced"),
    "GRP": ("HOM", "exact"), "TRA": ("HOM", "exact"), "ROT": ("ISO", "exact"), "CNH": (FRAME, "R231c"),
    "GBO": (FREE, "priced"), "GIL": (FRAME + " CLS", "priced"), "DEN": ("BOR " + FREE, "priced"),
    "NOS": ("PIN SET POS", "priced"),
    "OMG": ("GVN", "exact"), "ADD": ("GVN MUL", "exact"), "MON": ("GVN", "exact"),
}
# ---- R272, after review.md ----
NEW = {
    "OFL": ("VEC", "exact"),              # the second clause of VEC, for free light (FR48)
    "FSL": ("LGT FIN", "exact"),          # light moves on the shared cone, whose speed is finite
}
# Refused for the same reason: the derivation does not cover the case, or needs a clause with no row.
# LGT (R257) runs through VEC, "no other field present"; FR50 has a charge and allows another field.
# VEF from VEC fails in FR50 likewise. FLO from QNT needs "the step is the momentum constant".
REFUSED_NEW = {"LGT": R257["LGT"][0], "VEF": "VEC", "FLO": "QNT SPC WAV"}
SUB = {**{k: v for k, v in R257.items() if k != "LGT"}, **NEW}
# KRE and QKE use a momentum step with a floor. Since FLO is a counted entry, it is listed as their parent.
for _k in ("KRE", "QKE"):
    SUB[_k] = (SUB[_k][0] + " FLO", SUB[_k][1])
GRAPH = {k: v[0] for k, v in SUB.items()}

# laws that the R231 criterion may put in DOMAIN (R257 list)
MATERIAL = "DFS FGR INS AGR LFE ONZ NBO".split()


def used_in(cases):
    return {p for c in cases for p, v in CASES[c]["verdicts"].items() if v[0] != "REDUNDANT"}


USED = used_in(CASES)
KEPT = USED - set(SUB)


def acyclic(graph):
    state = {}

    def visit(k):
        if state.get(k) == 1:
            raise ValueError("circular derivation at " + k)
        if state.get(k) == 2 or k not in graph:
            return
        state[k] = 1
        for parent in graph[k].split():
            visit(parent)
        state[k] = 2

    for k in graph:
        visit(k)


def roots(entry, graph):
    if entry not in graph:
        return {entry}
    out = set()
    for parent in graph[entry].split():
        out |= roots(parent, graph)
    return out


def counts(entries):
    c = Counter(P[p]["class"] for p in entries)
    return tuple(c[k] for k in CLASSES)


def ls(entries):
    c = counts(entries)
    return c[0] + c[1]


LAWSYM = [p for p in P if p in USED and P[p]["class"] in ("law", "symmetry")]
