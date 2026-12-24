"""R289 independent review checks. Reads only the premise list at commit a276b31 (through git show).

Sections 1 to 8 are the first round. Figures marked FIRST VERSION (286, 124, 87, 282, 121, 280, 120) belong
to the version reviewed first and are kept as a record. Section 9, the second round, holds the corrected figures.

No author code is imported and the live register is not read. The derivation graph of R257/R272 is retyped.
"""
import json
import subprocess
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RAW = subprocess.run(["git", "-C", str(ROOT), "show", "a276b31:reconstruction/premises.json"],
                     check=True, capture_output=True, text=True).stdout
D = json.loads(RAW)
P, C = D["premises"], D["laws"]

# derived entry: parents (retyped from R257/subs.py and R272/subs.py, LGT not taken)
FRAME = "REL ISO HOM UNQ FIN CTX CTV"
FREE = "REL ISO HOM UNQ GAL CTX CTV"
GRAV = "SRE DIV MTO ORD DIM LOC"
G = dict(
    BOO=FRAME, ONE=FRAME, WAV="PHA STR ACT HOM BOO FIN DGE2", DIV="ACT NBG", SRE="ACT MTO MET",
    TOR="MTO MET", PFF="MET RAT NOF", ALG=GRAV + " MET FLT STA ZLA",
    SRC="SRE FLX BOO CON LOC FLT STA ZLA", MUL="", CON="ACT WHL LOC HOM SEP CLS STR BOO",
    EAF="ACT WHL HOM CLS LOC BOO", MET="BLK LNK", LKS="LNK",
    KRE="BOO FIN FST STR ACT WAV SHW BOR QNT SPC FLO", EJO="LIN ACT HOM",
    QKE="WAV SHW BOR QNT SPC LNE KRE FLO", DGE3="DIM",
    XCL="LBC PSN BND FIN FRF FNC SPN LAB DIM BOO HOM", CHS="GFL ANM LMT NRN", EIV=GRAV, TEQ="SRE DIV",
    AMS=GRAV, EBL="SRE DIV IEO", GSM=GRAV, GRP="HOM", TRA="HOM", ROT="ISO", CNH=FRAME, GBO=FREE,
    GIL=FRAME + " CLS", DEN="BOR " + FREE, NOS="PIN SET POS", OMG="GVN", ADD="GVN MUL", MON="GVN",
    OFL="VEC", FSL="LGT FIN")
NEW = dict(FWK="BND", ISV="REL ISO HOM", LOW="OSP BND QNT")


def verdict(case, key):
    return C[case]["verdicts"].get(key, [None])[0]


def users(k):
    return [c for c in C if verdict(c, k) in ("NEEDED", "UNRESOLVED")]


USED = {k for k in P if users(k)}


def lawsym(s):
    return sum(P[k]["class"] in ("law", "symmetry") for k in s)


def size(s):
    return len(s), lawsym(s)


# 1. counts (289 and 127 are also the corrected figures; 286 and 124 are FIRST VERSION)
assert len(C) == 62 and size(USED) == (327, 158)
PLAIN = USED - set(G)
assert size(PLAIN) == (289, 127)
ALL = PLAIN - set(NEW)
assert size(ALL) == (286, 124)
cls = Counter(P[k]["class"] for k in ALL)
assert (cls["law"], cls["symmetry"], cls["domain"], cls["definition"]) == (107, 17, 141, 21)
one = [k for k in ALL if P[k]["class"] in ("law", "symmetry") and len(users(k)) == 1]
assert len(one) == 86 and len(users("DIM")) == len(users("FIN")) == 12

# 2. range, FIRST VERSION: the ends 87 and 154
low = ("SCL NOF DFS FGR INS AGR LFE ONZ NBO EQW IEO INC ADV SPE SHR INR CSY SYM ONR XPO CPS AEQ ALU RVS "
       "NJS RTL EXE FLS SLS HE1 HE2 LCP NTP ABL SMX POL MVL").split()
assert set(low) <= ALL and lawsym(ALL - set(low)) == 87
# derivations marked priced, or corrected in R231, in R257 (retyped)
refused = set("CON EAF MET LKS KRE EJO QKE XCL CHS GSM GBO GIL DEN NOS ONE DIV SRE TOR ALG SRC CNH".split())
high = lawsym(USED - (set(G) - refused)) + len("UNQ CEL KER STR REG CBF NIW".split())
assert high == 154, high

# 3. FIRST VERSION: the three new derivations each invert a derivation made inside the case that uses the entry
for case, premise, conclusion in (("FR51", "ISV", "HOM"), ("FR54", "FWK", "BND"), ("FR57", "LOW", "OSP")):
    assert verdict(case, premise) == "NEEDED" and verdict(case, conclusion) == "REDUNDANT"
    assert conclusion in NEW[premise].split()
assert verdict("FR57", "QNT") is None and verdict("FR57", "BND") is None
assert "EGN" not in NEW["LOW"].split()
assert size(PLAIN - {"FWK", "ISV"}) == (287, 125)      # LOW alone taken back

# 4. parents that no case uses any more
assert not users("CTX") and not users("CTV")
assert all({p for p in G[k].split() if p not in USED} <= {"CTX", "CTV"} for k in G if k in USED)

# 5. the gravity example
ten = "DIV SRE TOR EIV TEQ AMS EBL GSM ALG SRC".split()


def roots(k):
    if k not in G or k not in USED:
        return {k}
    return set().union(set(), *(roots(p) for p in G[k].split() if p in USED))


assert len(set().union(*map(roots, ten))) == 22 and "FLX" in roots("SRC")
assert sorted({c for k in ten for c in users(k)}) == ["FR08", "FR09", "FR16", "FR26", "FR27", "FR58"]

# 6. owner choices, FIRST VERSION base 286
assert users("FLX") == ["FR08", "FR27", "FR34"] and users("SRM") == ["FR34"]
assert size(ALL - {"FLX", "SRM"}) == (284, 123)                     # D1
assert size(ALL - {"CWT"}) == (285, 124)                            # D2
assert P["MVL"]["class"] == "law" and users("MVL") == ["FR62"]      # D3: 286, 123
assert size(ALL - {"FLO"}) == (285, 123)                            # D5
five = ALL - {"FLX", "SRM", "CWT", "FLO"}
assert (len(five), lawsym(five) - 1) == (282, 121)
seven = five - {"ADV", "CAN"}
assert (len(seven), lawsym(seven) - 1) == (280, 120)
# a merge that F04 does not list: the two "energies add" rows
assert users("ADC") == ["FR49"] and users("ADE") and {"ADC", "ADE"} <= ALL

# 7. exchange table: names said to enter FR60 and FR47 that have no key
for k in "JSS SAM OEN SPV MSL HL2 FAD SVC TMW".split():
    assert k not in P, k

# 8. negative control: the loop test can fail
def loops(edges):
    seen = {}

    def visit(k):
        if seen.get(k) == 1:
            return True
        if seen.get(k) == 2:
            return False
        seen[k] = 1
        bad = any(visit(p) for p in edges.get(k, "").split())
        seen[k] = 2
        return bad

    return any(visit(k) for k in edges)


assert not loops({**G, **NEW})
for conclusion, premise in (("HOM", "ISV"), ("BND", "FWK"), ("OSP", "LOW")):
    assert loops({**G, **NEW, conclusion: premise})

# 9. SECOND ROUND: the corrected figures. No new derivation is counted.
main = PLAIN
c2 = Counter(P[k]["class"] for k in main)
assert (len(main), c2["law"], c2["symmetry"], lawsym(main)) == (289, 109, 18, 127)
ls_main = [k for k in main if P[k]["class"] in ("law", "symmetry")]
assert sum(len(users(k)) == 1 for k in ls_main) == 89
assert 103 + 27 - 3 == 127 and len(USED) - len(main) == 38

# the four turned-around derivations, each a loop with a derivation inside a case
four = dict(NEW, ISE="HOM ISO", LOW="OSP BND QNT EGN")
assert size(main - set(four)) == (285, 123)
inside = dict(HOM="ISE ISV", BND="FWK", OSP="LOW NTP ABL")
assert not loops({**G, **inside})
for key, parents in four.items():
    assert loops({**G, **inside, key: parents}), key

# evenness: every (derived entry, case that uses it, parent that the case marks REDUNDANT)
met = {(k, c, p) for k in G for c in users(k) for p in G[k].split() if verdict(c, p) == "REDUNDANT"}
assert met == {("GBO", "FR14", "GAL"), ("DEN", "FR14", "GAL"), ("DIV", "FR09", "ACT"),
               ("SRE", "FR09", "ACT"), ("BOO", "FR04", "REL")}, met
assert users("GAL") == ["FR53"] and {"GBO", "DEN"} <= set("GBO DEN".split()) <= refused
# FR53 gets momentum conservation from EAF, and EAF is derived from the action, which holds it
assert verdict("FR53", "EAF") == "NEEDED" and "ACT" in G["EAF"].split() and "momentum" in P["ACT"]["text"]

# range 86 to 154
classed = ("SCL NOF DFS FGR INS AGR LFE ONZ NBO EQW IEO INC ADV SPE SHR INR CSY SYM ONR XPO CPS AEQ ALU RVS "
           "NJS RTL EXE FLS SLS HE1 HE2 LCP LOW NTP ABL SMX POL MVL").split()
assert set(classed) <= main and lawsym(main - set(classed)) == 89
assert lawsym(main - set(classed) - set(four)) == 86
step = lawsym(USED - (set(G) - refused))
assert (step, step + 1, step + 5, step + 7) == (147, 148, 152, 154)

# exchange table, net = clauses without an entry that enter minus entries that leave
net = dict(FR47=4 - 2, FR48=2, FR49=2 - 2, FR51=0, FR52=0, FR53=0, FR54=1, FR55=0, FR56=1, FR57=4 - 2,
           FR58=-2, FR59=2 - 1, FR62=-1)
assert len(net) == 13 and [c for c, v in net.items() if v < 0] == ["FR58", "FR62"]

# choices C1 to C5 and the floor of the momentum steps
choice = [({"FLX", "SRM"}, 0), ({"CWT"}, 0), ({"ADC"}, 0), (set(), 1), ({"ADV"}, 0)]   # (leaves, law to definition)
got = [(len(main - out), lawsym(main - out) - moved) for out, moved in choice]
assert got == [(287, 126), (288, 127), (288, 127), (289, 126), (288, 126)], got
out = set().union(*(o for o, _ in choice))
assert (len(main - out), lawsym(main - out) - 1) == (284, 124)
assert (len(main - {"FLO"}), lawsym(main - {"FLO"})) == (288, 126)
assert (len(main - out - {"FLO"}), lawsym(main - out - {"FLO"}) - 1) == (283, 123)

print("PASS review R289 round 2: 327 -> 289 (127), 86-154; choices 284 (124), with FLO 283 (123)")
