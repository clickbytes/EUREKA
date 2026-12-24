"""R257 shared data: the ledger snapshot, the substitution graph and the counting rules."""
import json
from collections import Counter
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]


def _no_dup(pairs):
    keys = [k for k, _ in pairs]
    assert len(keys) == len(set(keys)), "duplicate key in ledger"
    return dict(pairs)


# exact copy of reconstruction/premises.json at commit a83195a (36 cases)
DATA = json.loads((HERE / "ledger-snapshot.json").read_text(), object_pairs_hook=_no_dup)
P, LAWS = DATA["premises"], DATA["laws"]

# removed entry -> (parents, group). Parents must be used entries, kept or derived without a loop.
# group "R231": derivation of the first synthesis; "exact": the same statement or a special case;
# "priced": through another case with a stated price. Groups "R231c" and "priced" are refused at the high end.
# Corrected after review.md: DIM, REW, NRM, EQW, IEO, CAN, CWT, CSB are no longer derived.
# FRAME and FREE are the premises of the FR02 result, with its continuity rows CTX and CTV
FRAME = "REL ISO HOM UNQ FIN CTX CTV"
FREE = "REL ISO HOM UNQ GAL CTX CTV"
GRAV = "SRE DIV MTO ORD DIM LOC"
SUB = {
    "BOO": (FRAME, "R231"),
    "ONE": (FRAME, "R231c"),
    "WAV": ("PHA STR ACT HOM BOO FIN DGE2", "R231"),
    "LGT": ("ACT FIN BOO ONE HOM DIM LOC VEC SCL ANA BND", "R231"),
    "DIV": ("ACT NBG", "R231c"),
    "SRE": ("ACT MTO MET", "R231c"),
    "TOR": ("MTO MET", "R231c"),
    "PFF": ("MET RAT NOF", "R231"),
    "ALG": (GRAV + " MET FLT STA ZLA", "R231c"),
    "SRC": ("SRE FLX BOO CON LOC FLT STA ZLA", "R231c"),
    "MUL": ("", "R231"),
    "CON": ("ACT WHL LOC HOM SEP CLS STR BOO", "priced"),
    "EAF": ("ACT WHL HOM CLS LOC BOO", "priced"),
    "MET": ("BLK LNK", "priced"),
    "LKS": ("LNK", "priced"),
    "KRE": ("BOO FIN FST STR ACT WAV SHW BOR QNT SPC", "priced"),
    "EJO": ("LIN ACT HOM", "priced"),
    "QKE": ("WAV SHW BOR QNT SPC LNE KRE", "priced"),
    "DGE3": ("DIM", "exact"),
    "XCL": ("LBC PSN BND FIN FRF FNC SPN LAB DIM BOO HOM", "priced"),
    "CHS": ("GFL ANM LMT NRN", "priced"),
    "EIV": (GRAV, "exact"),
    "TEQ": ("SRE DIV", "exact"),
    "AMS": (GRAV, "exact"),
    "EBL": ("SRE DIV IEO", "exact"),
    "GSM": (GRAV, "priced"),
    "GRP": ("HOM", "exact"),
    "TRA": ("HOM", "exact"),
    "ROT": ("ISO", "exact"),
    "CNH": (FRAME, "R231c"),
    "GBO": (FREE, "priced"),
    "GIL": (FRAME + " CLS", "priced"),
    "DEN": ("BOR " + FREE, "priced"),
    "NOS": ("PIN SET POS", "priced"),
    "OMG": ("GVN", "exact"),
    "ADD": ("GVN MUL", "exact"),
    "MON": ("GVN", "exact"),
}
# DGE2 is kept so that WAV need not rest on DIM (FR16 concludes D = 3 and uses WAV through KRE).
# MES is kept: for the quantum engines of FR19 and FR30 it would need wave rows of another system.
REJECTED = "DIM REW NRM EQW IEO CAN CWT CSB MES DGE2".split()

CLASSES = ("law", "symmetry", "domain", "definition")
# laws that the R231 criterion may put in DOMAIN: a choice of material or sample makes them true or false
MATERIAL = "DFS FGR INS AGR LFE ONZ NBO".split()


def used_in(cases):
    return {p for c in cases for p, v in LAWS[c]["verdicts"].items() if v[0] != "REDUNDANT"}


USED = used_in(LAWS)


def acyclic(graph):
    """Raise on a circular derivation; graph maps entry -> parent string."""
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
    """The kept entries an entry rests on."""
    if entry not in graph:
        return {entry}
    out = set()
    for parent in graph[entry].split():
        out |= roots(parent, graph)
    return out


GRAPH = {k: v[0] for k, v in SUB.items()}


def counts(entries):
    c = Counter(P[p]["class"] for p in entries)
    return tuple(c[k] for k in CLASSES)


def laws_and_symmetries(entries):
    c = counts(entries)
    return c[0] + c[1]


KEPT = USED - set(SUB)
