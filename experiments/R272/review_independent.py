"""Independent checks for the R272 review. Reads only ledger-snapshot.json; imports no author code.

The R257 substitution table and the 88/28/34/26 lists are retyped here as data.
"""
import itertools
import json
from collections import Counter
from pathlib import Path

import sympy as sp

D = json.loads((Path(__file__).resolve().parent / "ledger-snapshot.json").read_text())
P, CASES = D["premises"], D["laws"]
USED = {p for c in CASES.values() for p, v in c["verdicts"].items() if v[0] != "REDUNDANT"}


def ls(s):
    return sum(P[p]["class"] in ("law", "symmetry") for p in s)


def classes(s):
    c = Counter(P[p]["class"] for p in s)
    return tuple(c[k] for k in ("law", "symmetry", "domain", "definition"))


# ---- accepted R257 derivations (retyped) ----
FR = "REL ISO HOM UNQ FIN CTX CTV"
FREE = "REL ISO HOM UNQ GAL CTX CTV"
GR = "SRE DIV MTO ORD DIM LOC"
R = {
    "BOO": FR, "ONE": FR, "WAV": "PHA STR ACT HOM BOO FIN DGE2",
    "LGT": "ACT FIN BOO ONE HOM DIM LOC VEC SCL ANA BND",
    "DIV": "ACT NBG", "SRE": "ACT MTO MET", "TOR": "MTO MET", "PFF": "MET RAT NOF",
    "ALG": GR + " MET FLT STA ZLA", "SRC": "SRE FLX BOO CON LOC FLT STA ZLA", "MUL": "",
    "CON": "ACT WHL LOC HOM SEP CLS STR BOO", "EAF": "ACT WHL HOM CLS LOC BOO",
    "MET": "BLK LNK", "LKS": "LNK", "KRE": "BOO FIN FST STR ACT WAV SHW BOR QNT SPC",
    "EJO": "LIN ACT HOM", "QKE": "WAV SHW BOR QNT SPC LNE KRE", "DGE3": "DIM",
    "XCL": "LBC PSN BND FIN FRF FNC SPN LAB DIM BOO HOM", "CHS": "GFL ANM LMT NRN",
    "EIV": GR, "TEQ": "SRE DIV", "AMS": GR, "EBL": "SRE DIV IEO", "GSM": GR,
    "GRP": "HOM", "TRA": "HOM", "ROT": "ISO", "CNH": FR, "GBO": FREE, "GIL": FR + " CLS",
    "DEN": "BOR " + FREE, "NOS": "PIN SET POS", "OMG": "GVN", "ADD": "GVN MUL", "MON": "GVN",
}
REFUSABLE = "ONE DIV SRE TOR ALG SRC CNH CON EAF MET LKS KRE EJO QKE XCL CHS GSM GBO GIL DEN NOS FLO".split()
NEW = {"VEF": "VEC", "OFL": "VEC", "FSL": "LGT FIN", "FLO": "QNT WAV"}


def acyclic(g):
    seen = {}

    def go(k):
        assert seen.get(k) != 1, "loop at " + k
        if k in g and seen.get(k) != 2:
            seen[k] = 1
            for p in g[k].split():
                assert p in USED, p
                go(p)
            seen[k] = 2
    for k in g:
        go(k)


def counts():
    g = {**R, **NEW}
    acyclic(g)
    try:
        acyclic({**g, "QNT": "FLO"})  # negative control
    except AssertionError:
        pass
    else:
        raise AssertionError("loop not caught")
    assert len(CASES) == 50 and len(USED) == 278
    kept = USED - set(g)
    assert len(kept) == 237 and classes(kept) == (84, 16, 117, 20) and ls(kept) == 100
    assert ls(USED) == 134 and ls(USED - set(R)) == 103
    no_vef = ls(USED - (set(g) - {"VEF"}))
    no_vef_lgt = ls(USED - (set(g) - {"VEF", "LGT"}))
    assert (no_vef, no_vef_lgt) == (101, 102)

    mat = "DFS FGR INS AGR LFE ONZ NBO".split()
    low = set("SCL NOF EQW IEO INC ADV SPE SHR INR CSY SYM ONR XPO CPS AEQ ALU RVS".split()) | set(mat)
    lo = ls(kept - low)
    hi_g = {k: v for k, v in g.items() if k not in REFUSABLE}
    hi_kept = USED - set(hi_g)
    extra = {"UNQ", "CEL", "KER", "STR", "REG", "CBF", "NIW"}
    assert not extra & set(hi_g) and all(P[p]["class"] not in ("law", "symmetry") for p in extra)
    hi = ls(hi_kept) + len(extra & hi_kept)
    assert (ls(hi_kept), lo, hi) == (121, 76, 128), (ls(hi_kept), lo, hi)
    hi_vef = ls(USED - (set(hi_g) - {"VEF"})) + len(extra)
    assert hi_vef == 129
    lo2 = ls(kept - low - {"ONF", "GDC", "QFD"})
    hi2 = hi + sum(P[p]["class"] not in ("law", "symmetry") and p in USED for p in ("NMM", "LIN", "GAL"))
    assert (lo2, hi2) == (73, 131), (lo2, hi2)
    print("counts 278 -> 237 (84,16,117,20), 100; VEF refused", no_vef, "; VEF and LGT refused", no_vef_lgt,
          "; range", lo, hi, "; with untaken readings", lo2, hi2)
    return kept


M1 = set("""REL ISO HOM FIN BOO ONE CTX CTV ACT CON LOC WHL BND PSN DIM MET BLK RAT ALP FST LGT SCL ANA VEF FSL
AEQ EGN QNT OSP NOO EJO WAV SHW BOR FLO SPC QKE KRE NRM TRV GRP TRA ROT CLN PRJ EVF NDF XCL LBC IDP LFC CRE CHG
MCP IDN CHS ONF SVO NOS CND CRT OUT POS PIN MES REV RVS CPS ALU EQW GDC EAF EBL INS AGR GIL MIR DFS FGR CAU CSY SYM
SHR INR SGV ONZ NBO SPE""".split())
DEP = {k: {**R, **NEW}[k] for k in "BOO ONE WAV KRE QKE EJO XCL NOS FLO FSL CON EAF GRP TRA ROT GIL".split()}
DEP.update({"REL": "ONE BOO", "ISO": "BOO FIN", "HOM": "ACT CON", "CTX": "BOO", "CTV": "BOO", "FIN": "FSL LGT",
            "MET": "ONE", "BLK": "MET", "QNT": "EGN AEQ FLO", "MES": "REV", "REV": "MES", "TRV": "NRM TRA"})
IND = set("""DIM ACT BND PSN ALP RAT VEF ALU CPS EQW CHG LFC CRE IDN MCP ONF CHS GDC CSY SYM SGV DFS CAU SPE OSP NOO
BOR SHW CLN CND CRT PIN POS RVS""".split())


def group(kept):
    assert (len(M1), len(M1 & kept), len(DEP), len(IND)) == (88, 67, 28, 34)
    assert set(DEP) <= M1 and IND <= M1 and not IND & set(DEP)

    def is_acyclic(nodes):
        g = {k: [p for p in DEP[k].split() if p in nodes] for k in nodes}
        done = set()
        while True:
            ready = [k for k in g if k not in done and all(p in done for p in g[k])]
            if not ready:
                return len(done) == len(g)
            done.update(ready)
    assert not is_acyclic(set(DEP))
    # entries lying on a cycle; the others can always be removed
    def reach(a):
        out, todo = set(), [a]
        while todo:
            for p in DEP[todo.pop()].split():
                if p in DEP and p not in out:
                    out.add(p)
                    todo.append(p)
        return out
    cyc = sorted(k for k in DEP if k in reach(k))
    for r in range(1, len(cyc) + 1):
        cut = next((c for c in itertools.combinations(cyc, r) if is_acyclic(set(DEP) - set(c))), None)
        if cut:
            break
    for pair in (("HOM", "CON"), ("CTX", "BOO"), ("CTV", "BOO"), ("MES", "REV"), ("FLO", "QNT"), ("FIN", "FSL")):
        assert pair[0] in reach(pair[1]) and pair[1] in reach(pair[0]), pair
    print("dependent on a cycle:", len(cyc), " ".join(cyc))
    print("at most", len(DEP) - len(cut), "of 28 removable together; one minimal cut:", " ".join(cut))
    media = set("DFS FGR CAU INS AGR MIR GIL EAF EBL CSY SYM SHR INR SGV ONZ NBO SPE".split())
    assert media <= M1
    print("group without the separate medium sectors:", len(M1 - media),
          "; also without ONF and SCL:", len(M1 - media - {"ONF", "SCL"}))


def witnesses():
    t, x0, v, b, s, lam, m = sp.symbols("t x0 v b s lambda m", real=True)
    x = sp.symbols("x", real=True)
    # SHW variant: momentum from exp(i b x^2) psi. Mean momentum of a free packet is lam(<k> + 2b<x>).
    mean_p = lam * (m * v / lam + 2 * b * (x0 + v * t))
    assert sp.diff(mean_p, t) == 2 * b * lam * v  # not conserved unless b v = 0: CON breaks
    assert sp.diff(mean_p.subs(b, 0), t) == 0  # control
    psi = (2 * sp.pi * s**2) ** sp.Rational(-1, 4) * sp.exp(-(x - x0) ** 2 / (4 * s**2))
    chi = sp.exp(sp.I * b * x**2) * psi
    s_ = sp.symbols("s_", positive=True)
    integrand = sp.simplify((sp.conjugate(chi) * (-sp.I) * sp.diff(chi, x)).subs(s, s_))
    assert sp.simplify(sp.integrate(sp.expand_complex(integrand), (x, -sp.oo, sp.oo)) - 2 * b * x0) == 0
    # RAT variant: a mass m(x) for one species gives acceleration at rest; a particle of eta has none.
    X = sp.Function("X")(t)
    M = sp.Function("M")
    L = -M(X) * sp.sqrt(1 - X.diff(t) ** 2)
    eq = sp.diff(L.diff(X.diff(t)), t) - L.diff(X)
    acc = sp.solve(eq, X.diff(t, 2))[0].subs(X.diff(t), 0).doit()
    assert sp.simplify(acc + M(X).diff(X) / M(X)) == 0 and acc != 0  # MET fails for this species
    # EVF: first-order Maxwell has a constraint, so not every starting value is a solution.
    y, z = sp.symbols("y z")
    E = (x, 0, 0)
    assert sum(sp.diff(c, q) for c, q in zip(E, (x, y, z))) == 1
    # SLL against MES: contradiction only on ONE system; with two sectors both hold.
    cyc = {0: 1, 1: 2, 2: 0}
    for S in itertools.product(range(3), repeat=3):
        if all(S[cyc[i]] >= S[i] for i in cyc):
            assert len(set(S)) == 1  # one finite system: constant
    ent = [0, 1, 2]
    other = {0: 1, 1: 2, 2: 2}
    assert all(ent[other[i]] >= ent[i] for i in other) and len(set(cyc.values())) == 3
    # INC: a uniform flow stays uniform under a boost: no clash of INC alone with REL.
    u, w = sp.symbols("u w")
    assert sp.diff((u - w) / (1 - u * w), x) == 0
    print("witnesses: SHW variant breaks momentum conservation; RAT variant breaks one metric; "
          "Maxwell constraint; SLL/MES coexist on separate systems")


def second_round():
    """Counts, group and dependency graph after the author's corrections. Retyped data only."""
    new = {"OFL": "VEC", "FSL": "LGT FIN"}
    r = {k: v for k, v in R.items() if k != "LGT"}
    g = {**r, **new}
    acyclic(g)
    kept = USED - set(g)
    assert len(g) == 38 and len(kept) == 240 and classes(kept) == (87, 16, 117, 20) and ls(kept) == 103
    # F01 says 241 and 103 "with the other 36 derivations alone"; that is the figure for all 37
    assert (len(USED - set(r)), ls(USED - set(r))) == (242, 104)
    assert (len(USED - set(R)), ls(USED - set(R))) == (241, 103)
    mat = set("DFS FGR INS AGR LFE ONZ NBO".split())
    low = mat | set("SCL NOF EQW IEO INC ADV SPE SHR INR CSY SYM ONR XPO CPS AEQ ALU RVS".split())
    refused = set(REFUSABLE) - {"FLO"}
    hi_kept = USED - (set(g) - refused)
    extra = set("UNQ CEL KER STR REG CBF NIW".split())  # seven entries, not five
    assert len(extra) == 7 and (ls(hi_kept), ls(hi_kept) + len(extra)) == (123, 130)
    assert ls(kept - low) == 79 and ls(kept - low - {"ONF", "GDC", "QFD"}) == 76
    assert 130 + len({"NMM", "LIN", "GAL"}) == 133
    # the 36 cases. FR10 uses LGT and has a Higgs field and gravity, so VEC does not cover it either.
    u36 = {p for c, v in CASES.items() if int(c[2:]) <= 36
           for p, x in v["verdicts"].items() if x[0] != "REDUNDANT"}
    assert "no other field" in P["VEC"]["text"]
    assert [c for c, v in CASES.items() if "LGT" in v["verdicts"]] == ["FR10", "FR48", "FR50"]
    assert CASES["FR10"]["verdicts"]["HGG"][0] == CASES["FR10"]["verdicts"]["GRG"][0] == "NEEDED"
    as_stated, same_rule = u36 - set(R), u36 - (set(R) - {"LGT"})
    assert (len(u36), len(as_stated), ls(as_stated), len(same_rule), ls(same_rule)) == (219, 182, 81, 183, 82)
    # the floor is now a counted entry, so it can be listed as a parent of KRE and QKE without a loop
    acyclic({**g, "KRE": g["KRE"] + " FLO", "QKE": g["QKE"] + " FLO"})

    group = (M1 - set("INS AGR MIR GIL".split())) | {"LFE"}
    assert (len(group), len(group & kept)) == (85, 68)
    media = set("DFS FGR CAU INS AGR MIR GIL EAF EBL CSY SYM SHR INR SGV ONZ NBO SPE".split())
    assert (len(media), len(media & group), len(group - media - {"ONF", "SCL"})) == (17, 13, 70)

    dep = {k: v for k, v in DEP.items() if k not in ("GIL", "FLO", "QNT")}
    dep["MET"] = "ONE RAT"
    ind = (IND - set("SHW CHG RAT OSP CLN".split()))
    assert (len(dep), len(ind), len(group - set(dep) - ind)) == (25, 29, 31)
    assert set(dep) <= group and ind <= group and not ind & set(dep)

    def reach(a):
        out, todo = set(), [a]
        while todo:
            for q in dep[todo.pop()].split():
                if q in dep and q not in out:
                    out.add(q)
                    todo.append(q)
        return out

    def free(nodes):
        done = set()
        while True:
            ready = [k for k in nodes if k not in done
                     and all(q in done for q in dep[k].split() if q in nodes)]
            if not ready:
                return len(done) == len(nodes)
            done.update(ready)
    cyc = sorted(k for k in dep if k in reach(k))
    size = next(n for n in range(len(cyc) + 1)
                if any(free(set(dep) - set(c)) for c in itertools.combinations(cyc, n)))
    assert (len(cyc), size, len(dep) - size) == (12, 5, 20)
    print("second round: 240 (87,16,117,20), 103; range 79 130 (76 133); 36 cases under the same rule 183, 82;",
          "group 85 (68), 70; 25/29/31; on a cycle 12, removable at most 20")


if __name__ == "__main__":
    kept = counts()
    group(kept)
    witnesses()
    second_round()
    print("PASS R272 review")
