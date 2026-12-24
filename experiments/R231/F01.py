"""R231/F01: ledger classification, derivation graph, and exact algebra for the substitutions."""
import json
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]

def no_dup(pairs):
    keys = [k for k, _ in pairs]
    assert len(keys) == len(set(keys)), "duplicate key in ledger"
    return dict(pairs)

# snapshot: exact copy of reconstruction/premises.json at commit 0d718c1 (eleven cases)
DATA = json.loads((ROOT / "experiments/R231/ledger-snapshot.json").read_text(), object_pairs_hook=no_dup)
P, LAWS = DATA["premises"], DATA["laws"]

# removed entry -> parents (each must survive or be removed by its own derivation)
DERIVED = {
    "BOO": "REL ISO HOM UNQ FIN", "GLO": "REL FIN", "ONE": "REL ISO HOM UNQ FIN",
    "WAV": "PHA STR ACT HOM BOO FIN DIM", "LGT": "ACT FIN BOO ONE HOM DIM LOC VEC SCL ANA BND",
    "MES": "ACT CLS", "DIV": "ACT NBG", "SRE": "ACT MTO MET",
    "TOR": "MTO MET", "PFF": "MET RAT NOF", "FLX": "MTO DIV ORD DIM LOC SRE MET WSF",
    "ALG": "MTO DIV ORD DIM LOC SRE MET WSF", "SRC": "SRE FLX BOO CON LOC WSF", "MUL": "",
}
NEW = {"WSF"}  # weak static field with negligible Lambda: a domain clause the ledger lacks
CLASS = {
    "LAW": "ACT CON MET FST QNT CNT SPC RAT NOF BOR SHW DIM LOC VEC ANA BND ATT MTO ORD ALP",
    "SYMMETRY": "REL ISO HOM FIN NBG SCL",
    "DOMAIN": "CLS PER PRE CEN LNK LIN LNE FLT SPR CEL KER RAY CUR COM EVO COS PHN WSF",
    "DEFINITION": "UNQ STR PHA OMG ADD MON CGR REG",
}
CLASS = {k: v.split() for k, v in CLASS.items()}
# classes of the five entries that are only REDUNDANT
OTHER = {"LOR": "SYMMETRY", "CLK": "LAW", "ORI": "LAW", "GAU": "SYMMETRY", "TRS": "SYMMETRY"}

def ledger():
    used, red = set(), set()
    for case, law in LAWS.items():
        for key, (verdict, evidence) in law["verdicts"].items():
            assert key in P and (ROOT / evidence).is_file(), (case, key, evidence)
            (red if verdict == "REDUNDANT" else used).add(key)
    return used, red - used

def acyclic(graph):
    state = {}
    def visit(k):
        if state.get(k) == 1:
            raise ValueError("circular derivation at " + k)
        if state.get(k) == 2:
            return
        state[k] = 1
        for parent in graph.get(k, "").split():
            assert parent in P or parent in NEW, parent
            visit(parent)
        state[k] = 2
    for k in graph:
        visit(k)

def main():
    used, only_red = ledger()
    assert len(P) == 70 and len(used) == 65 and only_red == {"LOR", "CLK", "ORI", "GAU", "TRS"}
    assert only_red == set(OTHER)
    acyclic(DERIVED)
    try:
        acyclic({**DERIVED, "MET": "SRE"})
        raise AssertionError("control: a loop went unnoticed")
    except ValueError:
        pass
    assert set(DERIVED) <= used
    flat = [k for v in CLASS.values() for k in v]
    kept = (used - set(DERIVED)) | NEW
    assert len(flat) == len(set(flat)) and set(flat) == kept
    counts = {k: len(v) for k, v in CLASS.items()}
    assert counts == {"LAW": 20, "SYMMETRY": 6, "DOMAIN": 18, "DEFINITION": 8}
    assert len(flat) == 52
    base = set(CLASS["LAW"]) | set(CLASS["SYMMETRY"])
    assert len(base) == 26
    refused = set("ONE MES DIV SRE TOR FLX ALG SRC".split())  # refuse eight contested derivations
    table = {
        "signed": len(base),
        "route B": len(base - {"REL", "ISO", "HOM"}),
        "one class rule": len((base | {"UNQ"}) - {"SCL", "NOF"}),
        "CON traded": len(base - {"CON"}),
        "low": len(base - set("CON SCL NOF".split())),
        "high": len(base | refused | {"UNQ"}),
    }
    assert table == {"signed": 26, "route B": 23, "one class rule": 25, "CON traded": 25,
                     "low": 23, "high": 35}, table
    print(table)

    # GLO: with K=1/c^2>0 composition never leaves the open interval
    u, v, c = sp.symbols("u v c", positive=True)
    w = (u + v) / (1 + u * v / c**2)
    assert sp.factor(c**2 - w**2 - c**2 * (c**2 - u**2) * (c**2 - v**2) / (c**2 + u * v)**2) == 0

    # ONE: one boost cannot keep two cones K, K' unless K'=K
    K, Kp = sp.symbols("K Kp", positive=True)
    L = sp.Matrix([[1, -K * v], [-v, 1]]) / sp.sqrt(1 - K * v**2)  # (t,x)
    form = lambda k: sp.diag(-1, k)
    m = sp.simplify(L.T * form(Kp) * L)
    assert sp.factor(m[0, 1] * (1 - K * v**2) - v * (K - Kp)) == 0
    assert sp.simplify(m.subs(Kp, K) - form(K)) == sp.zeros(2)

    # MET: a form vanishing on the whole Minkowski cone is a multiple of eta
    syms = sp.symbols("m0:10")
    M = sp.zeros(4)
    it = iter(syms)
    for i in range(4):
        for j in range(i, 4):
            M[i, j] = M[j, i] = next(it)
    q = sp.Rational
    dirs = [(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1),
            (q(3, 5), q(4, 5), 0), (q(3, 5), 0, q(4, 5)), (0, q(3, 5), q(4, 5))]
    eqs = [(sp.Matrix([1, *n]).T * M * sp.Matrix([1, *n]))[0] for n in dirs]
    sol = sp.solve(eqs, syms, dict=True)[0]
    eta = sp.diag(-1, 1, 1, 1)
    Ms = M.subs(sol)
    assert sp.simplify(Ms - Ms[1, 1] * eta) == sp.zeros(4)
    a, b, Phi = sp.symbols("a b Phi", positive=True)
    assert sp.diff((a * Phi) / (b * Phi), Phi) == 0
    mu, k1, k2 = sp.symbols("mu k1 k2", positive=True)
    assert sp.simplify(sp.diff(mu**k1 / mu**k2, mu)) != 0  # control: varying ratios
    n1, n2 = sp.symbols("n1 n2", positive=True)
    assert sp.solve(n1**2 / n2**2 - 1, n1) == [n2]  # cones agree only for equal lapse

    # MES: Hamiltonian flow has zero divergence; a physical marginal need not
    x, y, px, py, g, vx = sp.symbols("x y px py g vx")
    H = sp.Function("H")(x, y, px, py)
    div = sp.diff(H.diff(px), x) + sp.diff(H.diff(py), y) - sp.diff(H.diff(x), px) - sp.diff(H.diff(y), py)
    assert sp.simplify(div) == 0
    assert sp.diff(vx, x) + sp.diff(-g * vx, vx) == -g
    Hb = (px + g * x / 2) * (py - g * y / 2)  # Bateman
    flow = [Hb.diff(px), Hb.diff(py), -Hb.diff(x), -Hb.diff(y)]
    assert sp.simplify(sum(f.diff(s) for f, s in zip(flow, (x, y, px, py)))) == 0

    # SRE: with a=0 the equation b g = kappa T has no dust solution
    bb, kap, rho = sp.symbols("b kappa rho")
    eq = bb * eta - kap * sp.diag(rho, 0, 0, 0)
    assert sp.solve([eq[0, 0], eq[1, 1]], [bb, rho], dict=True) == [{bb: 0, rho: 0}]

    # FLX/ALG: linear R_00 of ds^2 = -(1+2e Phi)dt^2 + (1-2e Psi)dx^2 is the Laplacian of Phi
    t, X, Y, Z, e = sp.symbols("t X Y Z e")
    F, S = sp.Function("F")(X, Y, Z), sp.Function("S")(X, Y, Z)
    co = [t, X, Y, Z]
    gm = sp.diag(-(1 + 2 * e * F), 1 - 2 * e * S, 1 - 2 * e * S, 1 - 2 * e * S)
    gi = gm.inv()
    G = [[[sum(gi[i, l] * (gm[l, j].diff(co[k]) + gm[l, k].diff(co[j]) - gm[j, k].diff(co[l]))
               for l in range(4)) / 2 for k in range(4)] for j in range(4)] for i in range(4)]
    R00 = sum(G[i][0][0].diff(co[i]) - G[i][0][i].diff(t)
              + sum(G[i][i][l] * G[l][0][0] - G[i][0][l] * G[l][0][i] for l in range(4)) for i in range(4))
    lin = sp.series(R00, e, 0, 2).removeO().coeff(e, 1)
    assert sp.simplify(lin - sum(F.diff(s, 2) for s in (X, Y, Z))) == 0

    # SRC: von Laue. A compactly supported divergence-free stress has zero integral.
    x1, y1 = sp.symbols("x1 y1")
    airy = (1 - x1**2)**3 * (1 - y1**2)**3
    Txx, Tyy, Txy = airy.diff(y1, 2), airy.diff(x1, 2), -airy.diff(x1, y1)
    assert sp.expand(Txx.diff(x1) + Txy.diff(y1)) == 0 and sp.expand(Txy.diff(x1) + Tyy.diff(y1)) == 0
    box = lambda f: sp.integrate(sp.expand(f), (x1, -1, 1), (y1, -1, 1))
    assert box(Txx) == 0 and box(Tyy) == 0 and box(airy) != 0

    # MUL: counting of a product state space
    assert len({(i, j) for i in range(3) for j in range(5)}) == 3 * 5
    print("PASS F01")

if __name__ == "__main__":
    main()
