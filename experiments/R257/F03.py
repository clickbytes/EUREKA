"""R257/F03: how many cases rest on each kept entry, before and after substitution."""
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subs import P, LAWS, USED, KEPT, GRAPH, used_in, roots

direct = {p: [c for c in LAWS if p in used_in([c])] for p in USED}
case = {c: set().union(*[roots(p, GRAPH) for p in used_in([c])]) for c in LAWS}
load = {p: [c for c in LAWS if p in case[c]] for p in KEPT}


def main():
    ls = [p for p in KEPT if P[p]["class"] in ("law", "symmetry")]
    assert max(direct, key=lambda p: len(direct[p])) == "FIN" and len(direct["FIN"]) == 8
    assert [len(direct[p]) for p in ("DIM", "LOC", "ISO", "ACT", "BOO", "HOM", "CON")] == [7, 6, 5, 5, 5, 4, 4]
    assert [len(load[p]) for p in ("HOM", "ISO", "ACT", "REL", "FIN", "CTX", "CTV", "LOC", "DIM")] == [
        17, 16, 16, 15, 15, 15, 15, 14, 11]
    assert len(load["BLK"]) == 7 and len(load["ATT"]) == 3
    single = Counter(P[p]["class"] for p in KEPT if len(load[p]) == 1)
    assert single == Counter(domain=66, law=37, definition=13, symmetry=4), single
    assert Counter(P[p]["class"] for p in USED if len(direct[p]) == 1) == Counter(
        domain=77, law=71, definition=20, symmetry=15)
    assert sum(len(load[p]) == 1 for p in ls) == 41
    print("direct", sorted(((len(v), p) for p, v in direct.items() if len(v) >= 4), reverse=True))
    print("after merging", sorted(((len(load[p]), p) for p in ls if len(load[p]) >= 5), reverse=True))
    print("one case only:", " ".join(p for p in P if p in ls and len(load[p]) == 1))
    print("PASS F03")


if __name__ == "__main__":
    main()
