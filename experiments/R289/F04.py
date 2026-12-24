"""R289/F04: the count for each choice the owner can make, and for all together."""
from common import S, P, C, USED, KEPT, GRAPH, users, counts, ls, check_graph

FLX_PARENTS = "SRE DIV MTO ORD DIM LOC FLT STA ZLA"     # R281/F04 (weak field for FR08, field equation for FR27)


def count(kept, moved=()):
    """(entries, law+symmetry, law, symmetry, domain, definition); 'moved' are read as definitions."""
    law, sym, dom, dfn = counts(kept)
    for k in moved:
        assert k in kept and P[k]["class"] == "law"
        law, dfn = law - 1, dfn + 1
    return (len(kept), law + sym, law, sym, dom, dfn)


def main():
    base = count(KEPT)
    assert base == (289, 127, 109, 18, 141, 21)

    # C1. restate FR34 (R281, FR58): FLX is derived for FR08 and FR27, SRM leaves with the old claim
    assert users("FLX") == ["FR08", "FR27", "FR34"] and users("SRM") == ["FR34"]
    assert set(FLX_PARENTS.split()) <= USED
    check_graph({**GRAPH, "FLX": FLX_PARENTS}, KEPT - {"FLX", "SRM"})
    c1 = KEPT - {"FLX", "SRM"}
    assert count(c1) == (287, 126, 108, 18, 140, 21)

    # C2. merge CWT into CSB
    assert users("CWT") == ["FR20"] and len(users("CSB")) == 4
    assert count(KEPT - {"CWT"}) == (288, 127, 109, 18, 140, 21)

    # C3. merge the two "energies add" rows, ADC into ADE
    assert users("ADC") == ["FR49"] and users("ADE") == ["FR18", "FR19", "FR55"]
    assert count(KEPT - {"ADC"}) == (288, 127, 109, 18, 140, 21)

    # C4. file MVL as a definition of the symbol u
    assert users("MVL") == ["FR62"]
    assert count(KEPT, ["MVL"]) == (289, 126, 108, 18, 141, 22)

    # C5. restate FR41: coefficient one from MVL and NWT, NWT read also for a piece of fluid (R286)
    assert users("ADV") == ["FR41"] and {"MVL", "NWT"} <= KEPT
    check_graph({**GRAPH, "ADV": "MVL NWT"}, KEPT - {"ADV"})
    assert count(KEPT - {"ADV"}) == (288, 126, 108, 18, 141, 21)

    # all five together
    five = KEPT - {"FLX", "SRM", "CWT", "ADC", "ADV"}
    check_graph({**GRAPH, "FLX": FLX_PARENTS, "ADV": "MVL NWT"}, five)
    assert count(five, ["MVL"]) == (284, 124, 106, 18, 138, 22)

    # needs an open question answered first (R278): the floor on the momentum constant as part of FR04
    assert users("FLO") == ["FR43"]
    graph = {**GRAPH, "FLO": "QNT SPC WAV"}
    check_graph(graph, KEPT - {"FLO"})
    flo = KEPT - {"FLO"}
    assert count(flo) == (288, 126, 108, 18, 141, 21)
    check_graph({**graph, "FLX": FLX_PARENTS, "ADV": "MVL NWT"}, five - {"FLO"})
    assert count(five - {"FLO"}, ["MVL"]) == (283, 123, 105, 18, 138, 22)

    # no gain: FR19, FR30, FR20 restated with the no-work premise (R270). CAN and CWT leave,
    # but CPS is worded for one state, so one clause for the baths and one for the mode pairs enter (R272)
    assert users("CAN") == ["FR19", "FR30"] and {"CPS", "NZT", "ALU", "ICP"} <= KEPT
    assert len(KEPT - {"CAN", "CWT"}) + 2 == len(KEPT)

    # no gain: the row of FR24 with or without the boost entry; BOO is derived, its parents are used elsewhere
    assert "BOO" not in C["FR24"]["verdicts"]
    for k in "REL ISO HOM UNQ FIN".split():
        assert [c for c in users(k) if c != "FR24"], k

    # in the count of the third synthesis (50 cases)
    assert ls(S.KEPT) == 103 and ls(S.KEPT - {"FLX", "SRM"}) == 102

    for name, k, m in (("listed", KEPT, ()), ("C1 FR34", c1, ()), ("C2 CWT=CSB", KEPT - {"CWT"}, ()),
                       ("C3 ADC=ADE", KEPT - {"ADC"}, ()), ("C4 MVL def", KEPT, ["MVL"]),
                       ("C5 FR41", KEPT - {"ADV"}, ()), ("C1-C5", five, ["MVL"]),
                       ("C1-C5, FLO", five - {"FLO"}, ["MVL"])):
        print(f"{name:12s} entries, law+sym, law, sym, domain, def =", count(k, m))
    print("PASS F04")


if __name__ == "__main__":
    main()
