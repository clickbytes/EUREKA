"""R289/F01: the count for the 62 cases, the change from 50, and the range of readings."""
from common import (HERE, P, C, S, CLASSES, NEWCASES, USED, DROPPED, R272SUB, REVERSE, SUB, GRAPH, KEPT,
                    users, counts, ls, lawsym, check_graph, with_case_edges)

LOW_R272 = [
    ("SCL and NOF read as regime clauses", "SCL NOF"),
    ("material and sample clauses read as domain", " ".join(S.MATERIAL)),
    ("EQW read as a preparation", "EQW"),
    ("IEO read as a statement about the state", "IEO"),
    ("entries about one system or preparation read as domain (R272)",
     "INC ADV SPE SHR INR CSY SYM ONR XPO CPS AEQ ALU RVS"),
]
LOW_NEW = [
    ("new material laws read as domain", "NJS RTL EXE"),
    ("new entries about one system, mode or regime read as domain", "FLS SLS HE1 HE2 LCP LOW NTP ABL SMX POL"),
    ("MVL read as a definition of the velocity", "MVL"),
]
CONTESTED = {k for k, v in SUB.items() if v[1] in ("priced", "R231c")}
HIGH_CLASS = [("UNQ read as a group property", "UNQ"), ("CEL, KER, STR, REG read as laws", "CEL KER STR REG"),
              ("CBF and NIW read as laws", "CBF NIW")]


def ranges():
    low = set(KEPT)
    rows = [("listed", ls(low))]
    for name, keys in LOW_R272 + LOW_NEW:
        step = set(keys.split())
        assert step <= lawsym(low), (name, step - lawsym(low))
        low -= step
        rows.append((name, ls(low)))
    step = set(REVERSE) & low
    low -= step
    rows.append(("derivations that turn a case's result around, taken", ls(low)))
    assert not set(REVERSE) & low
    high = ls(USED - (set(SUB) - CONTESTED))
    rows.append(("priced and contested derivations refused", high))
    for name, keys in HIGH_CLASS:
        step = keys.split()
        assert all(k in KEPT and P[k]["class"] not in ("law", "symmetry") for k in step), name
        high += len(step)
        rows.append((name, high))
    return ls(KEPT), ls(low), high, rows


def main():
    # the snapshot: 62 reviewed cases, FR63 and FR64 left out
    assert len(C) == 62 and all(c["status"] == "reviewed" for c in C.values())
    assert "FR62" in C and "FR63" not in C and "FR64" not in C
    assert len(NEWCASES) == 12 and NEWCASES[0] == "FR51"
    assert (len(P), len(USED), counts(USED), ls(USED)) == (344, 327, (132, 26, 144, 25), 158)

    # R272 is reproduced first, on its own snapshot
    assert (len(S.USED), len(S.KEPT), ls(S.KEPT)) == (278, 240, 103)

    # the ten verdict changes of R273, and nothing else, among the 50 old cases
    changes = []
    for c, v in S.CASES.items():
        for k in set(v["verdicts"]) | set(C[c]["verdicts"]):
            a, b = v["verdicts"].get(k, [None])[0], C[c]["verdicts"].get(k, [None])[0]
            if a != b:
                changes.append((c, k, a, b))
    assert len(changes) == 10
    assert sorted(b for *_, b in changes).count("REDUNDANT") == 8
    assert all(P[k] == v for k, v in S.P.items()), "an old entry changed its text or class"
    assert DROPPED == ["CTV", "CTX", "FLB", "PRJ"]

    # the derived entries that the 12 new cases use
    again = {c: sorted(k for k in R272SUB if c in users(k)) for c in NEWCASES}
    assert set().union(*again.values()) == {"TRA", "GRP", "EAF", "CON", "ONE", "QKE", "MET", "DIV", "KRE",
                                            "SRE", "TOR", "XCL", "BOO"}, again

    # graph: no loop, also with the derivations made inside the cases; every parent is in use
    check_graph(GRAPH, KEPT)
    for k, parents in REVERSE.items():
        assert k in KEPT and set(parents.split()) <= KEPT, k
        try:
            S.acyclic(with_case_edges({**GRAPH, k: parents}))
        except ValueError:
            pass
        else:
            raise AssertionError("loop not caught: " + k)
    # one older derivation also meets a case verdict: GBO rests on GAL, and FR14 finds GAL contained in GBO.
    # GAL is a duplicate premise there, not a result of FR14. Refusing it is part of the high end.
    assert "GAL" in GRAPH["GBO"].split() and C["FR14"]["verdicts"]["GAL"][0] == "REDUNDANT"

    # counts
    assert (len(KEPT), counts(KEPT), ls(KEPT)) == (289, (109, 18, 141, 21), 127)
    assert len(USED) - len(KEPT) == 38
    rev = KEPT - set(REVERSE)
    assert (len(rev), ls(rev)) == (285, 123)

    # change from 50 to 62 cases
    added = USED - S.USED
    assert (len(added), counts(added)) == (53, (22, 5, 25, 1))
    assert added - set(S.P) == set(P) - set(S.P) and added & set(S.P) == {"TRS"}
    assert 103 + ls(added) - len(lawsym(DROPPED)) == 127
    assert lawsym(DROPPED) == {"CTX", "CTV", "PRJ"}
    assert 240 + len(added) - len(DROPPED) == 289
    first = {c: sorted(k for k in added if users(k)[0] == c) for c in NEWCASES}
    assert sum(len(v) for v in first.values()) == 53
    for c, v in first.items():
        print(c, "new entries", len(v), "laws and symmetries", ls(v), "|", " ".join(v))

    head, low, high, rows = ranges()
    for row in rows:
        print(row)
    assert (head, low, high) == (127, 86, 154), (head, low, high)

    # readings not taken
    low_set = set(KEPT)
    for _, keys in LOW_R272 + LOW_NEW:
        low_set -= set(keys.split())
    assert ls(low_set) == 89
    assert ls(low_set - {"ONF", "GDC", "QFD"}) == 89 - sum(
        P[k]["class"] in ("law", "symmetry") for k in ("ONF", "GDC", "QFD"))
    assert lawsym({"SFM", "LTN", "EFB"}) <= KEPT   # further derivations, each needs a clause with no row

    # how thinly the entries are held
    single = [k for k in lawsym(KEPT) if len(users(k)) == 1]
    print("law and symmetry entries used by one case only:", len(single), "of", ls(KEPT))
    top = sorted(lawsym(KEPT), key=lambda k: (-len(users(k)), k))[:8]
    print("most used:", [(k, len(users(k))) for k in top])
    for cl in CLASSES:
        keys = [p for p in P if p in KEPT and P[p]["class"] == cl]
        print(cl, len(keys), " ".join(keys))
    print("PASS F01")


if __name__ == "__main__":
    main()
