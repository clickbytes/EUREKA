"""R289/F05: the figures behind the answer, and the group of premises that replaces the most entries."""
from common import S, P, GRAPH, KEPT, USED, users, lawsym, ls

GRAVITY_OUT = "DIV SRE TOR EIV TEQ AMS EBL GSM ALG SRC"


def main():
    assert ls(KEPT) == 127 and ls(USED) == 158
    one = [k for k in lawsym(KEPT) if len(users(k)) == 1]
    assert len(one) == 89 and ls(KEPT) - len(one) == 38
    # one sentence that replaces two entries
    assert sorted(k for k, v in GRAPH.items() if v == "HOM") == ["GRP", "TRA"]
    # ten derived law entries, and the kept entries they rest on
    out = GRAVITY_OUT.split()
    assert all(P[k]["class"] == "law" and k in GRAPH for k in out)
    roots = set().union(*(S.roots(k, GRAPH) for k in out))
    assert roots <= KEPT and len(roots) > len(out)          # more sentences go in than come out
    cases = sorted({c for k in out for c in users(k)})
    assert cases == ["FR08", "FR09", "FR16", "FR26", "FR27", "FR58"], cases
    print("replaced:", out)
    print("rest on", len(roots), "kept entries:", " ".join(sorted(roots)))
    for k in "ACT HOM ISO REL MCP CON BND EGN FIN LOC DIM".split():
        print(k, len(users(k)), users(k))
    for k in "DFS FGR INS AGR MCP GLD CSB CPS ALU EQW EAF SLL TRN FLD PHN RAY SCL NOF ONF".split():
        print(k, users(k))
    print("PASS F05")


if __name__ == "__main__":
    main()
