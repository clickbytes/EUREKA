#!/usr/bin/env python3
"""R311: sort the reviewed "silent_on" texts by missing premise and search for small additions.
The sorting (NEED) is a judgement. The script checks its bookkeeping and counts, not its truth."""
import json, itertools
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
CARDS = [c for i in range(1, 10) for c in json.loads((ROOT/f"translation/D{i}.json").read_text())["cards"]]
REG = json.loads((ROOT/"reconstruction/premises.json").read_text())

# addition -> (premise keys, reconstruction cases that found them needed)
GROUPS = {
 "MOT":   (["ACT","FST","CLS","WHL","SEP","HOM"], ["FR01","FR04","FR12"]),
 "EM":    (["VEC","SCL","ANA","BND","DIM","MCP","LGT"], ["FR06","FR22","FR50","FR63"]),
 "GRAV":  (["MTO","ORD","DIM","DIV"], ["FR09"]),
 "QM":    (["QNT","SPC","LIN","NRM","TRV","CTY","GRP","TRA","ROT","GBO","DEN","IDP","XCL"], ["FR04","FR14","FR21","FR34"]),
 "STAT":  (["EQW","SHE","ADE","IBS","SLP","MES","CAN","IND","RET","BPS"], ["FR18","FR19"]),
 "QCD":   (["GFL"], ["FR23"]),
 "WEAK":  (["GFL","LMT"], ["FR23"]),
 "PHASE": (["NMM","DFS","SFR","SMG","FGR","NXF","UGS","CHS","TZE","SGV","NZR","PRS"], ["FR35","FR32","FR33"]),
 "UFF":   (["MET","RAT","NOF"], ["FR07"]),
}
NEED = {
 "D1-01":"MOT", "D1-02":"MOT", "D1-04":"MOT", "D1-05":"EM",
 "D2-01":"GRAV", "D2-02":"GRAV", "D2-03":"GRAV", "D2-04":"GRAV MOT", "D2-05":"GRAV UFF",
 "D3-01":"EM", "D3-02":"EM", "D3-03":"EM MOT", "D3-04":"EM MOT", "D3-05":"EM QM",
 "D4-01":"STAT", "D4-02":"STAT", "D4-03":"STAT QM EM", "D4-04":"STAT", "D4-05":"STAT QM",
 "D5-01":"QM EM", "D5-02":"QM EM", "D5-03":"QM EM", "D5-04":"QM EM QCD", "D5-05":"QM",
 "D6-01":"QCD QM", "D6-02":"QCD QM", "D6-03":"QCD QM", "D6-04":"WEAK QM", "D6-05":"QCD QM EM",
 "D7-01":"GRAV QM MOT", "D7-02":"GRAV STAT QM EM QCD WEAK MOT", "D7-03":"GRAV STAT QM",
 "D7-04":"GRAV EM MOT", "D7-05":"GRAV QM QCD MOT",
 "D8-01":"GRAV", "D8-03":"GRAV STAT QM EM", "D8-04":"GRAV STAT QM EM QCD WEAK",
 "D9-01":"QM EM PHASE", "D9-02":"QM EM PHASE", "D9-03":"QM EM PHASE",
 "D9-04":"QM EM PHASE", "D9-05":"QM EM PHASE",
}
NEED = {k: frozenset(v.split()) for k, v in NEED.items()}

# every card exactly once: sorted, or no gap
ids = [c["id"] for c in CARDS]
assert len(ids) == len(set(ids)) == 45
nogap = sorted(c["id"] for c in CARDS if c.get("silent_on") in (None, "", "None"))
assert nogap == ["D1-03", "D8-02", "D8-05"]
def partition_ok(need): return set(need) | set(nogap) == set(ids) and not set(need) & set(nogap)
assert partition_ok(NEED) and len(NEED) == 42
src = (Path(__file__).read_text().split("NEED = {", 1)[1]).split("}", 1)[0]
assert all(src.count(f'"{i}"') == 1 for i in NEED)          # no key silently overwritten

# premise keys exist, and each was NEEDED in one of the named cases
for name, (keys, cases) in GROUPS.items():
    for k in keys:
        assert k in REG["premises"], k
        assert any(REG["laws"][f]["verdicts"].get(k, [""])[0] == "NEEDED" for f in cases), (name, k)
assert set().union(*NEED.values()) == set(GROUPS)

G = list(GROUPS)
def covered(S): return sorted(i for i, n in NEED.items() if n <= set(S))
print("group  cards-needing-it  cards-it-unblocks-alone")
for g in G:
    print(f"{g:6} {sum(g in n for n in NEED.values()):3} {len(covered({g})):6}")
print("\nbest set of each size (exhaustive, ties listed)")
best = {}
for k in range(len(G)+1):
    res = [(len(covered(S)), S) for S in itertools.combinations(G, k)]
    m = max(r[0] for r in res)
    best[k] = (m, [set(S) for n, S in res if n == m])
    print(k, m, [" ".join(S) for n, S in res if n == m])
assert [best[k][0] for k in range(10)] == [0,4,8,14,20,27,33,38,41,42]
assert [sum(g in n for n in NEED.values()) for g in G] == [10,21,13,24,9,8,3,5,1]
assert len(covered({"QM"})) == 1 and best[4][1] == [{"MOT","EM","GRAV","QM"}]
assert len(covered(set(G)-{"UFF"})) == 41
assert best[9][1] == [set(G)] and all(len(covered(set(G)-{g})) < 42 for g in G)

# granularity test: the same cards under a coarser cut
COARSE = {"MOT":"FIELD","EM":"FIELD","QCD":"FIELD","WEAK":"FIELD","QM":"FIELD",
          "GRAV":"GRAV","STAT":"STAT","PHASE":"PHASE","UFF":"UFF"}
CN = {i: frozenset(COARSE[g] for g in n) for i, n in NEED.items()}
def cc(S): return sum(n <= set(S) for n in CN.values())
print("\ncoarse cut:", cc({"FIELD"}), cc({"FIELD","GRAV"}), cc({"FIELD","GRAV","STAT"}))
assert (cc({"FIELD"}), cc({"FIELD","GRAV"}), cc({"FIELD","GRAV","STAT"})) == (19, 27, 36)

# status of the covered cards
st = {c["id"]: c["status"] for c in CARDS}
print("silent cards with a gap:", sum(st[i]=="SILENT" for i in NEED), "of", sum(v=="SILENT" for v in st.values()))

# ---- point-dependent units: g -> W^2 g, lengths ~ W, masses ~ 1/W (4 dimensions) ----
W = sp.symbols("W", positive=True)
def weight(sqrtg=0, ginv=0, mass=0, phi=0, F=0):
    return W**(4*sqrtg - 2*ginv - mass - phi)          # F_{mu nu}=dA has weight 0
assert weight(sqrtg=1, ginv=2) == 1                     # Maxwell action
assert weight(sqrtg=1, mass=2, phi=2) == 1              # mass term, mass transforms
assert weight(sqrtg=1, phi=2) == W**2                   # negative control: mass held fixed
m, E, T, p, x, h, n, k, u = sp.symbols("m E T p x h n k u", positive=True)
assert sp.simplify((E/W)/(T/W) - E/T) == 0              # Boltzmann exponent
assert sp.simplify((E/W)/T - E/T) != 0                  # control: temperature not transformed
assert (W*x)**3*(p/W)**3/h**3 == x**3*p**3/h**3         # phase-space cells
assert (sp.pi**2/15*(T/W)**4)/(u/W**4) == sp.pi**2/15*T**4/u   # Stefan-Boltzmann
assert (m/W)*(W*x) == m*x                               # point action m dtau

# Einstein-Hilbert term, conformally flat test metric g = W(t)^2 eta, M -> M/W
t, M = sp.symbols("t M", positive=True)
a = sp.Function("a")(t)
coords = sp.symbols("t x y z"); coords = (t,) + coords[1:]
def ricci_scalar(g):
    gi = g.inv(); R4 = range(4)
    Gm = [[[sum(gi[i,l]*(g[l,j].diff(coords[q])+g[l,q].diff(coords[j])-g[j,q].diff(coords[l])) for l in R4)/2
            for q in R4] for j in R4] for i in R4]
    Ric = lambda j,q: sum(Gm[i][j][q].diff(coords[i]) - Gm[i][j][i].diff(coords[q])
          + sum(Gm[i][i][l]*Gm[l][j][q] - Gm[i][q][l]*Gm[l][j][i] for l in R4) for i in R4)
    return sp.simplify(sum(gi[j,q]*Ric(j,q) for j in R4 for q in R4))
R = ricci_scalar(a**2*sp.diag(-1,1,1,1))
assert sp.simplify(R - 6*a.diff(t,2)/a**3) == 0
L_new = a**4 * (M/a)**2 * R                              # density after the change; flat before (R=0)
assert sp.simplify(L_new) != 0
boundary = (6*M**2*a.diff(t)/a).diff(t)                  # total derivative
left = sp.simplify(L_new - boundary)
assert sp.simplify(left - 6*M**2*(a.diff(t)/a)**2) == 0
# not a total derivative: its Euler-Lagrange expression in a does not vanish. So in the other
# frame M needs a gradient term. This is a change of frame of one theory, not a clash.
from sympy.calculus.euler import euler_equations
eq = euler_equations((a.diff(t)/a)**2, a, t)
assert eq and sp.simplify(eq[0].lhs) != 0
assert sp.simplify(L_new.subs(a, sp.Integer(3)).doit()) == 0            # constant W is harmless

# negative control on the bookkeeping: dropping one card must be caught
assert not partition_ok({k: v for k, v in NEED.items() if k != "D9-05"})
print("PASS R311")
