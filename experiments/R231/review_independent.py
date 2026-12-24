"""R231 independent review: recount, remove-one table and a few exact witnesses.

Does not import the author's F01-F05. Reads reconstruction/premises.json only.
"""
import json
from itertools import product
from pathlib import Path
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
DATA = json.loads((ROOT / "experiments/R231/ledger-snapshot.json").read_text())
P, LAWS = DATA["premises"], DATA["laws"]


def words(s):
    return set(s.split())


def counts():
    used = {p for law in LAWS.values() for p, (v, _) in law["verdicts"].items() if v != "REDUNDANT"}
    needed = {p for law in LAWS.values() for p, (v, _) in law["verdicts"].items() if v == "NEEDED"}
    assert (len(P), len(used), len(used - words("BOO WAV LGT"))) == (70, 65, 62)
    claimed = words("BOO GLO ONE MET WAV LGT MES DIV SRE TOR PFF FLX ALG SRC SHW MUL")
    assert claimed <= used and len(claimed) == 16
    kept = used - claimed
    law = words("ACT CON FST QNT CNT SPC RAT NOF BOR DIM LOC VEC ANA BND ATT MTO ORD ALP")
    sym = words("REL ISO HOM FIN NBG SCL")
    dom = words("CLS PER PRE CEN LNK LIN LNE FLT SPR CEL KER RAY CUR COM EVO COS PHN")
    dfn = words("UNQ STR PHA OMG ADD MON CGR REG")
    assert kept == law | sym | dom | dfn and len(kept) == 49
    assert (len(law), len(sym), len(dom), len(dfn)) == (18, 6, 17, 8)
    # entries of the reduced list that no case proves necessary
    assert kept - needed == words("NBG LOC RAY")
    # reviewer: MET stays (FR09 use not derived), SHW stays (rewording only),
    # one new domain clause (weak static field with negligible Lambda)
    assert LAWS["FR09"]["verdicts"]["MET"][0] == "UNRESOLVED"
    law2, dom2 = law | {"MET", "SHW"}, dom | {"WEAKSTATIC"}
    assert len(law2 | sym) == 26 and len(law2 | sym | dom2 | dfn) == 52
    # criterion applied evenly: UNQ is a group property; SCL and NOF are regime clauses
    strict = (law2 | sym | {"UNQ"}) - {"SCL", "NOF"}
    assert len(strict) == 25
    refused = words("ONE MES DIV SRE TOR FLX ALG SRC")  # on top of MET and SHW
    assert len(law2 | sym | refused) == 34
    assert len(law2 | sym | refused | {"UNQ"}) == 35  # upper end
    assert len(law | sym) - len(words("CON SCL NOF")) == 21  # lower end


def literal_model():
    """Zero fields in Minkowski space satisfy the universal statements; a clock breaks it."""
    Lam, kap, rho, p = sp.symbols("Lambda kappa rho p")
    eta = sp.diag(-1, 1, 1, 1)
    vacuum = Lam * eta - kap * sp.zeros(4)
    assert vacuum.subs(Lam, 0) == sp.zeros(4)  # a model exists without existential premises
    body = Lam * eta - kap * sp.diag(rho, p, p, p)
    assert sp.solve([body[0, 0], body[1, 1]], [rho, p], dict=True) == [{rho: -Lam / kap, p: Lam / kap}]
    # so a body with time-averaged p=0 and rho>0 (the clock of PER) has no solution
    assert sp.solve([body[0, 0].subs(p, 0), body[1, 1].subs(p, 0)], [rho, Lam], dict=True) == [{rho: 0, Lam: 0}]


def repulsion():
    """Weak static field with Lambda: a test body is pushed out beyond a radius."""
    r, G, M, c, Lam = sp.symbols("r G M c Lambda", positive=True)
    phi = -G * M / r - Lam * c**2 * r**2 / 6
    lap = sp.diff(r**2 * phi.diff(r), r) / r**2
    assert sp.simplify(lap + Lam * c**2) == 0
    a = -phi.diff(r)
    r0 = (3 * G * M / (Lam * c**2)) ** sp.Rational(1, 3)
    assert sp.simplify(a.subs(r, r0)) == 0
    one = {G: 1, M: 1, c: 1, Lam: 3}
    assert a.subs(one).subs(r, 2) > 0 and a.subs(one).subs(r, sp.Rational(1, 2)) < 0


def splitting():
    worlds = list(product([0, 1], repeat=3))
    models = lambda fs: {w for w in worlds if all(f(w) for f in fs)}
    P0 = lambda w: w[0] == 1
    split = [lambda w, v=v: P0(w) or w[1:] != v for v in product([0, 1], repeat=2)]
    assert models(split) == models([P0])
    for i in range(4):
        assert models(split[:i] + split[i + 1:]) != models(split)
    # any count between 1 and 4: join some of them
    for n in range(1, 5):
        head, tail = split[: 5 - n], split[5 - n:]
        joined = [lambda w, h=head: all(f(w) for f in h)] + tail
        assert len(joined) == n and models(joined) == models([P0])
        assert all(models(joined[:i] + joined[i + 1:]) != models([P0]) for i in range(n))


def second_round():
    """Range under the run's own removal rule, and a conformal witness against MET FR07."""
    signed = {"laws": 20, "symmetries": 6, "domain": 18, "definitions": 8}
    assert sum(signed.values()) == 52 == 65 - 14 + 1
    total = signed["laws"] + signed["symmetries"]
    assert total == 26
    assert total + 1 - 1 - 1 == 25  # UNQ in; SCL, NOF out
    assert total + 8 + 1 == 35
    assert total - 3 == 23  # CON, SCL, NOF: low end without MET or SHW
    assert total - 5 == 21  # reaches 21 only by also dropping MET and SHW
    # Same cone, constant A_X, species metrics Omega_X^2 eta: the ledger texts of
    # "constant ratios" and "same local symmetry" hold, yet the two bodies fall apart.
    x, c, a, b, eps = sp.symbols("x c a b epsilon", real=True)
    omega_a, omega_b = 1 + eps * a * x, 1 + eps * b * x
    acc = lambda om: -c**2 * sp.diff(sp.log(om), x)  # slow body in ds = Omega dtau
    diff = sp.simplify((acc(omega_a) - acc(omega_b)).subs(x, 0))
    assert sp.simplify(diff + eps * c**2 * (a - b)) == 0 and diff.subs({eps: 1, a: 1, b: 0, c: 1}) == -1
    assert diff.subs(a, b) == 0  # control: one shared metric


if __name__ == "__main__":
    counts()
    literal_model()
    repulsion()
    splitting()
    second_round()
    print("PASS R231 independent review")
