"""R257 independent review check: own substitution graph and counts from the snapshot.

It does not import the author's code.
"""
import itertools
import json
from collections import Counter
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
D = json.loads((HERE / "ledger-snapshot.json").read_text())
P, L = D["premises"], D["laws"]


def used(cases):
    return {k for c in cases for k, v in L[c]["verdicts"].items() if v[0] != "REDUNDANT"}


U = used(L)


def tally(keys):
    c = Counter(P[k]["class"] for k in keys)
    return c["law"], c["symmetry"], c["domain"], c["definition"]


frame = "REL ISO HOM UNQ FIN"
grav = "SRE DIV MTO ORD DIM LOC"
# accepted by the reviewer (most are conditional; prices are in review.md)
ACC = {
    "BOO": frame + " CTX CTV", "ONE": frame, "WAV": "PHA STR ACT HOM BOO FIN DIM",
    "LGT": "ACT FIN BOO ONE HOM DIM LOC VEC SCL ANA BND", "MES": "ACT CLS LIN NRM",
    "DIV": "ACT NBG", "SRE": "ACT MTO MET", "TOR": "MTO MET", "PFF": "MET RAT NOF",
    "ALG": grav + " MET FLT STA ZLA", "SRC": "SRE FLX BOO CON LOC FLT STA ZLA", "MUL": "",
    "CON": "ACT WHL LOC HOM SEP CLS STR BOO", "EAF": "ACT WHL HOM CLS LOC BOO",
    "MET": "BLK LNK", "LKS": "LNK", "KRE": "BOO FIN FST STR ACT WAV QNT SPC",
    "EJO": "LIN ACT HOM", "QKE": "WAV SHW BOR QNT SPC LNE KRE", "DGE2": "DIM", "DGE3": "DIM",
    "XCL": "LBC PSN BND FIN FRF FNC SPN LAB DIM BOO HOM", "CHS": "GFL ANM LMT NRN",
    "EIV": grav, "TEQ": "SRE DIV", "AMS": grav, "GSM": grav, "EBL": "SRE DIV IEO",
    "GRP": "HOM", "TRA": "HOM", "ROT": "ISO", "CNH": frame,
    "GBO": frame.replace(" FIN", "") + " GAL", "GIL": frame + " CLS", "DEN": "BOR REL GAL",
    "NOS": "PIN SET POS", "OMG": "GVN", "ADD": "GVN MUL", "MON": "GVN",
}
REJECTED = "DIM REW NRM EQW IEO CAN CWT CSB".split()


def acyclic(g):
    state = {}

    def visit(k):
        if state.get(k) == 1:
            raise ValueError("cycle at " + k)
        if k not in g or state.get(k) == 2:
            return
        state[k] = 1
        for p in g[k].split():
            visit(p)
        state[k] = 2

    for k in g:
        visit(k)


def roots(k, g):
    if k not in g:
        return {k}
    return set().union(set(), *[roots(p, g) for p in g[k].split()])


def graph_and_counts():
    assert len(L) == 36 and len(U) == 219 and tally(U) == (91, 21, 86, 21)
    assert set(ACC) <= U and not set(ACC) & set(REJECTED)
    assert all(p in U for v in ACC.values() for p in v.split())
    acyclic(ACC)
    kept = U - set(ACC)
    assert all(roots(k, ACC) <= kept for k in ACC)
    assert len(kept) == 180 and tally(kept) == (67, 13, 83, 17), (len(kept), tally(kept))
    # the author's set differs from mine in exactly the eight rejected entries
    author = kept - set(REJECTED)
    assert len(author) == 172 and tally(author)[:2] == (63, 12)
    return kept


def dim_loop():
    """R236 uses KRE as the wave generator, so it needs WAV; WAV needs DIM."""
    g = dict(ACC, DIM="RSA PTC KRE FFX SSP ATT MTO ORD TEQ ZLA FLT ISO")
    try:
        acyclic(g)
    except ValueError:
        return
    raise AssertionError("DIM loop not found")


def cel_is_not_eqw():
    """CEL with energy shells as cells: uniform on a shell stays uniform, so SPR fails."""
    for f in itertools.permutations(range(4)):
        mu = [sp.Rational(1, 4)] * 4
        nu = [sum(mu[i] for i in range(4) if f[i] == j) for j in range(4)]
        assert nu == mu
    # with other cells (as FR11 needs) uniformity at one end is lost
    f = (0, 2, 1, 3)
    mu = [sp.Rational(1, 2), sp.Rational(1, 2), 0, 0]
    nu = [sum((mu[i] for i in range(4) if f[i] == j), sp.S(0)) for j in range(4)]
    assert nu[0] != nu[1]


def cos_does_not_give_ieo():
    """A flow that is isotropic on average over a period but not about each comoving observer."""
    x, H, a, k = sp.symbols("x H a k", positive=True)
    vx = H * x + a * sp.sin(k * x)
    grad = sp.diag(sp.diff(vx, x), H, H)
    mean = grad.applyfunc(lambda e: sp.integrate(e, (x, 0, 2 * sp.pi / k)) * k / (2 * sp.pi))
    assert sp.simplify(mean - H * sp.eye(3)) == sp.zeros(3)
    assert sp.simplify(grad[0, 0].subs(x, 0) - grad[1, 1]) == a * k


def eleven():
    cases = [f"FR{i:02d}" for i in range(1, 12)]
    u = used(cases)
    out = u & set("BOO GLO ONE WAV LGT MES DIV SRE TOR PFF FLX ALG SRC MUL DGE2".split())
    after = (u - out) | {"ZLA"}
    assert (len(u), len(after), sum(tally(after)[:2])) == (79, 67, 31)
    assert "CUR" in after and "MIN" in after  # a further exact step not taken by either count


def bounds(kept):
    ls = lambda s: sum(tally(s)[:2])
    low_keys = set("FLX BOR TRV WHL SCL NOF DFS FGR INS AGR LFE ONZ NBO".split())
    author_kept = kept - set(REJECTED)
    assert ls(author_kept - low_keys) == 62
    # without the two folds of one sentence into another (TRV, WHL)
    assert ls(author_kept - (low_keys - {"TRV", "WHL"})) == 64
    contested = set("ONE MES DIV SRE TOR ALG SRC CNH".split())
    priced = set("CON EAF MET LKS KRE EJO QKE XCL CHS GSM GBO GIL DEN NOS".split())
    high = U - (set(ACC) - contested - priced)
    assert ls(high) + 1 == 102, ls(high) + 1


def second_round(kept):
    """Second round: the corrected parent lists, both ends of the range, and two open points."""
    free = "REL ISO HOM UNQ GAL"
    g = dict(ACC, KRE="BOO FIN FST STR ACT WAV SHW BOR QNT SPC", GBO=free, DEN="BOR " + free,
             GIL=frame + " CLS")
    acyclic(g)
    assert set(U) - set(g) == kept and all(roots(k, g) <= kept for k in g)
    ls = lambda s: sum(tally(s)[:2])

    # range, over the readings the run names
    low_moves = "SCL NOF DFS FGR INS AGR LFE ONZ NBO EQW IEO".split()
    high_moves = "CEL KER STR REG".split()
    assert all(P[k]["class"] in ("law", "symmetry") for k in low_moves)
    assert all(P[k]["class"] in ("domain", "definition") for k in high_moves)
    refused = set("ONE MES DIV SRE TOR ALG SRC CNH CON EAF MET LKS KRE EJO QKE XCL CHS GSM GBO "
                  "GIL DEN NOS".split())
    low = ls(kept - set(low_moves))
    high = ls(U - (set(g) - refused)) + 1 + len(high_moves)  # +1: UNQ as a group property
    assert (ls(kept), low, high) == (80, 69, 106), (ls(kept), low, high)
    # readings of the same kind that neither end names (reviewer's judgement)
    assert [P[k]["class"] for k in "GDC ONF QFD".split()] == ["law"] * 3
    assert [P[k]["class"] for k in "NMM LIN GAL".split()] == ["domain"] * 3
    assert (low - 3, high + 3) == (66, 109)

    # FR16 concludes D = 3, but its KRE is now derived from WAV, which assumes DIM
    fr16 = set().union(*[roots(k, g) for k in used(["FR16"])])
    assert "DIM" not in used(["FR16"]) and "DIM" in fr16
    fixed = dict(g, WAV=g["WAV"].replace("DIM", "DGE2"))
    del fixed["DGE2"]
    acyclic(fixed)
    assert "DIM" not in set().union(*[roots(k, fixed) for k in used(["FR16"])])
    assert (len(U - set(fixed)), ls(U - set(fixed))) == (181, 80)

    # MES for quantum models carries LIN and NRM of the free wave to engines
    assert "LIN" not in used(["FR19"]) | used(["FR30"])
    assert ls(kept | {"MES"}) == 81


def third_round():
    """Third check, 2026-12-24: the combined graph. This is the current result.

    graph_and_counts (first round) and second_round keep the dated earlier versions.
    """
    fr, free = frame + " CTX CTV", "REL ISO HOM UNQ GAL CTX CTV"
    g = dict(ACC, BOO=fr, ONE=fr, CNH=fr, GBO=free, DEN="BOR " + free, GIL=fr + " CLS",
             KRE="BOO FIN FST STR ACT WAV SHW BOR QNT SPC",
             WAV="PHA STR ACT HOM BOO FIN DGE2")
    del g["MES"], g["DGE2"]
    acyclic(g)
    kept = U - set(g)
    assert all(p in U for v in g.values() for p in v.split())
    assert all(roots(k, g) <= kept for k in g) and len(g) == 37
    assert len(kept) == 182 and tally(kept) == (68, 13, 84, 17), (len(kept), tally(kept))
    ls = lambda s: sum(tally(s)[:2])
    low = ls(kept - set("SCL NOF DFS FGR INS AGR LFE ONZ NBO EQW IEO".split()))
    refused = set("ONE DIV SRE TOR ALG SRC CNH CON EAF MET LKS KRE EJO QKE XCL CHS GSM GBO "
                  "GIL DEN NOS".split())
    high = ls(U - (set(g) - refused)) + 1 + 4  # UNQ; CEL KER STR REG
    assert (ls(kept), low, high) == (81, 70, 106), (ls(kept), low, high)
    assert (low - 3, high + 3) == (67, 109) and ls(kept - {"OIN"}) == 80
    # "not counted" at the low end: TRV, WHL, BOR, FLX
    assert low - 4 == 66

    case = {c: set().union(set(), *[roots(k, g) for k in used([c])]) for c in L}
    assert "DIM" not in case["FR16"]  # FR16 concludes D = 3 and no longer assumes it
    load = {k: sum(k in v for v in case.values()) for k in kept
            if P[k]["class"] in ("law", "symmetry")}
    want = dict(HOM=17, ISO=16, ACT=16, REL=15, FIN=15, CTX=15, CTV=15, LOC=14, DIM=11)
    assert {k: load[k] for k in want} == want
    assert max(v for k, v in load.items() if k not in want) < 11
    assert sum(v == 1 for v in load.values()) == 41
    clusters = ["4 5 14 15 21 22 25", "11 18 19 20 29 30 31", "1 2 3 7 8 9 10 16 17 26 27",
                "6 12 13 23 24", "28 32 33 34 35 36"]
    sets = [set().union(*[case[f"FR{int(i):02d}"] for i in c.split()]) for c in clusters]
    print("current: kept", len(kept), tally(kept), "headline", ls(kept), "range", low, high)
    print("current load", sorted(((v, k) for k, v in load.items() if v >= 5), reverse=True))
    print("current shared by all five", sorted(set.intersection(*sets)))
    print("current cluster sizes", [(len(s), len(s - set().union(*[t for t in sets if t is not s])))
                                     for s in sets])


def report(kept):
    everyone = {c: set().union(set(), *[roots(k, ACC) for k in used([c])]) for c in L}
    load = {k: sum(k in s for s in everyone.values()) for k in kept
            if P[k]["class"] in ("law", "symmetry")}
    print("headline", sum(tally(kept)[:2]), "kept", len(kept), tally(kept))
    print("load", sorted(((v, k) for k, v in load.items() if v >= 6), reverse=True))
    print("one case only", sum(v == 1 for v in load.values()))
    clusters = ["4 5 14 15 21 22 25", "11 18 19 20 29 30 31", "1 2 3 7 8 9 10 16 17 26 27",
                "6 12 13 23 24", "28 32 33 34 35 36"]
    sets = [set().union(*[everyone[f"FR{int(i):02d}"] for i in c.split()]) for c in clusters]
    print("shared by all five", sorted(set.intersection(*sets)))


if __name__ == "__main__":
    kept = graph_and_counts()
    dim_loop()
    cel_is_not_eqw()
    cos_does_not_give_ieo()
    eleven()
    bounds(kept)
    second_round(kept)
    print("first round (earlier version):")
    report(kept)
    third_round()
    print("PASS R257 review")
