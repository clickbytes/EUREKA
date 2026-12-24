"""R257/F04: clusters of cases and the premises they share."""
import itertools
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from subs import LAWS, GRAPH, used_in, roots

CLUSTERS = {k: [f"FR{int(i):02d}" for i in v.split()] for k, v in {
    "quantum": "4 5 14 15 21 22 25",
    "thermal": "11 18 19 20 29 30 31",
    "spacetime": "1 2 3 7 8 9 10 16 17 26 27",
    "fields": "6 12 13 23 24",
    "matter": "28 32 33 34 35 36"}.items()}


def premises(case, graph):
    return set().union(*[roots(p, graph) for p in used_in([case])])


def components(sets):
    groups = []
    for c, s in sets.items():
        hit = [g for g in groups if g[1] & s]
        new = [{c}, set(s)]
        for g in hit:
            new[0] |= g[0]
            new[1] |= g[1]
            groups.remove(g)
        groups.append(new)
    return sorted((sorted(g[0]) for g in groups), key=len)


def main():
    assert sorted(sum(CLUSTERS.values(), [])) == sorted(LAWS)
    direct = {k: set().union(*[used_in([c]) for c in v]) for k, v in CLUSTERS.items()}
    assert set.intersection(*direct.values()) == {"DIM"}
    assert direct["quantum"] & direct["thermal"] == {"DIM", "QNT", "SPC"}
    assert direct["quantum"] & direct["spacetime"] == {"ACT", "BOO", "CON", "DIM", "FIN", "LOC"}
    assert direct["thermal"] & direct["spacetime"] == {"CLS", "DIM"}
    for a, b in itertools.combinations(CLUSTERS, 2):
        print(a, b, sorted(direct[a] & direct[b]))
    alone = [["FR13"], ["FR15", "FR25"], ["FR29", "FR31"], ["FR36"]]
    comp = components({c: used_in([c]) for c in LAWS})
    assert sorted(comp[:-1]) == alone and len(comp[-1]) == 30, comp
    assert direct["quantum"] & direct["fields"] == {"ACT", "BND", "BOO", "DIM", "FIN", "LOC"}
    assert direct["quantum"] & direct["matter"] == {"DIM", "MCP"}
    assert direct["thermal"] & direct["fields"] == {"CLS", "DIM", "SCL"}
    assert direct["thermal"] & direct["matter"] == {"DIM"} == direct["fields"] & direct["matter"]
    assert direct["spacetime"] & direct["fields"] == {"ACT", "BOO", "CLS", "DIM", "FIN", "HOM", "LOC", "STR"}
    assert direct["spacetime"] & direct["matter"] == {"ATT", "DIM", "FLX", "ISO", "KRE", "NOF"}
    # after substitution FR29 and FR31 join the rest, FR31 through OMG <- GVN
    after = components({c: premises(c, GRAPH) for c in LAWS})
    assert sorted(after[:-1]) == [["FR13"], ["FR15", "FR25"], ["FR36"]] and len(after[-1]) == 32, after
    u = {k: set().union(*[premises(c, GRAPH) for c in v]) for k, v in CLUSTERS.items()}
    assert set.intersection(*u.values()) == {"ACT", "CLS", "DIM", "HOM"}
    # the thermal cluster reaches ACT and HOM through FR20's EJO only
    via = {(c, e) for c in CLUSTERS["thermal"] for e in used_in([c]) if roots(e, GRAPH) & {"ACT", "HOM"}}
    assert via == {("FR20", "EJO")}, via
    for k in CLUSTERS:
        only = u[k] - set().union(*[u[j] for j in u if j != k])
        print(k, len(direct[k]), len(u[k]), len(only))
    print("PASS F04")


if __name__ == "__main__":
    main()
