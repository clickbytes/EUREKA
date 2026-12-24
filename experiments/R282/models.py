"""R282 finite model: data structure, the 22 statements and the variants. Exact arithmetic only.

A model has four basis states, read as two two-level parts A and B (basis 00, 01, 10, 11).
Every statement returns (truth, kind of check). Kinds:
  identity        computed from the model for a general state or setting
  witness         an explicit object (map, action) that is then verified exactly
  counterexample  an explicit exact instance at which the statement fails
  data            a finite property of the model's own data
  theorem         proved in the notes; the program checks only hypotheses
  cannot fail     no model of the class violates it; the truth value is a literal
A case the program cannot decide raises Undecided; it is never counted as true or false.
"""
import itertools
import json
from dataclasses import dataclass, replace
from functools import lru_cache
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
ENTRIES = json.loads((HERE / "entries.json").read_text())["entries"]  # premises.json at 1394edc
KEYS = list(ENTRIES)
t, x = sp.symbols("t x", real=True)
I = sp.I
R = sp.Rational


class Undecided(Exception):
    pass


def diag(*v):
    return sp.diag(*v)


def zero(M):
    return all(sp.expand(e) == 0 for e in M)


def scalar(M):
    return zero(M - M[0, 0] * sp.eye(M.rows))


def herm(M):
    return zero(M - M.H)


def bare(M):
    """M without its multiple of 1: the part that moves states."""
    return (M - M.trace() / M.rows * sp.eye(M.rows)).applyfunc(sp.expand)


def cycle(n, i, j, k, a, b, c):
    """Hermitian matrix with entries a at (i,j), b at (j,k), c at (i,k)."""
    M = sp.zeros(n, n)
    for (p, q, v) in ((i, j, a), (j, k, b), (i, k, c)):
        M[p, q] = v
        M[q, p] = sp.conjugate(v)
    return M


@dataclass(frozen=True)
class Model:
    name: str = "base"
    eta: object = None          # the form that gives the norm
    G: object = None            # generator, i psi' = G(t) psi (up to a phase)
    E: object = None            # energy operator E(t)
    kind: str = "linear"        # linear | normalised | dephasing
    W: object = None            # action: i W psi' = (E + const) psi
    U: object = None            # reversal psi -> U conj(psi)
    omega: object = None        # resting (thermal) state
    variables: tuple = ()
    N: object = None            # if set, only operations commuting with N are allowed
    family: object = None       # H(x); H(0) is the energy
    rule: str = "born"          # born | uniform | transfer | support | p4 | label
    desc: str = "plain"         # plain | steered | signed


E0 = diag(0, 0, 1, 3)
Q1 = diag(1, 0, 0, 0)
OMEGA = diag(8, 8, 4, 1) / 21                 # Gibbs weights 2^(-E) / Z
UNIFORM = sp.eye(4) / 4
FAMILY = diag(0, 0, 1 + x**2, 3)
BASE = Model(eta=sp.eye(4), G=E0, E=E0, W=sp.eye(4), U=sp.eye(4), omega=OMEGA,
             variables=(Q1, cycle(4, 0, 2, 3, 1, 1, 1)), family=FAMILY)

# reversal that turns the order of the four levels round (sigma_x on each part)
SWAP = sp.Matrix([[1 if i + j == 3 else 0 for j in range(4)] for i in range(4)])
FLOW = diag(0, -I, -I, -2 * I)

VARIANTS = {
    # name: (statements expected to fail, changed component, Model)
    "RVS": (["RVS"], "one variable has a complex cycle",
            replace(BASE, variables=(Q1, cycle(4, 0, 2, 3, 1, 1, 1 + I)))),
    "EGN": (["EGN"], "a second action constant for one level: W = diag(1,1,2,1), G = W^-1 E",
            replace(BASE, W=diag(1, 1, 2, 1), G=diag(0, 0, R(1, 2), 3))),
    "DATE": (["GRP", "ACT"], "energy, generator and family times (1 + t^2)",
             replace(BASE, G=(1 + t**2) * E0, E=(1 + t**2) * E0, family=(1 + t**2) * FAMILY)),
    "PSN": (["PSN"], "norm form replaced by minus itself", replace(BASE, eta=-sp.eye(4))),
    "CRT": (["CRT"], "uniform outcome rule; uniform state", replace(BASE, rule="uniform", omega=UNIFORM)),
    "CND": (["CND"], "transfer rule on two parts; uniform state", replace(BASE, rule="transfer", omega=UNIFORM)),
    "OUT": (["OUT"], "every possible outcome is recorded; uniform state",
            replace(BASE, rule="support", omega=UNIFORM)),
    "POS": (["POS"], "hidden description with a negative weight", replace(BASE, desc="signed")),
    "PIN": (["PIN"], "hidden description steered by the distant setting", replace(BASE, desc="steered")),
    "CPS": (["CPS"], "inverted resting state", replace(BASE, omega=diag(1, 1, 2, 3) / 7)),
    "ALU": (["ALU"], "only operations that keep a number N", replace(BASE, N=diag(0, 0, 1, 0))),
    "EQW": (["EQW"], "resting state is one of the two lowest states", replace(BASE, omega=diag(1, 0, 0, 0))),
    "GDC": (["GDC"], "a level that meets the lowest one at one setting",
            replace(BASE, family=diag(0, x**2, 1, 3))),
    # variants that break several statements at once
    "p4": (["NOS", "PIN"], "outcome weights |amplitude|^4, normalised; uniform state",
           replace(BASE, rule="p4", omega=UNIFORM)),
    "LABEL": (["SVO", "NOS", "CND", "PIN"], "a hidden label switches between the square and the fourth power",
              replace(BASE, rule="label", omega=UNIFORM)),
    "FLOW": (["MES", "EGN", "ACT"], "nonlinear flow psi -> A psi/|A psi|, A = diag(1,e^-t,e^-t,e^-2t)",
             replace(BASE, kind="normalised", G=FLOW, U=SWAP, omega=UNIFORM, variables=(SWAP,))),
    "CHANNEL": (["MES", "REV", "RVS", "TRV", "ACT", "EGN"], "dephasing channel, not unitary",
                replace(BASE, kind="dephasing", G=sp.zeros(4, 4))),
}
# controls that must satisfy all 22
CONTROLS = {"PHASE": replace(BASE, G=E0 + t * sp.eye(4))}     # the same motion on states
VARIANTS = {k: (v[0], v[1], replace(v[2], name=k)) for k, v in VARIANTS.items()}
ALL = {"base": BASE, **{k: replace(v, name=k) for k, v in CONTROLS.items()},
       **{k: v[2] for k, v in VARIANTS.items()}}


def class_ok(m):
    """Convention of F01: the zero of energy has no date, and H(0) is the energy."""
    low = [m.E[i, i] for i in range(4)]
    assert m.E.is_diagonal()
    first = min(range(4), key=lambda i: low[i].subs(t, 0))
    return not low[first].has(t) and zero(m.family.subs(x, 0) - m.E)


# ---------------------------------------------------------------- motion
def hermitian_up_to_scalar(M):
    return scalar(M - M.H)


def date_factor(m):
    """G(t) = f(t) G0 + c(t) 1; return f."""
    G0, G = bare(m.G.subs(t, 0)), bare(m.G)
    if zero(G0):
        assert zero(G)
        return sp.Integer(1)
    k = next(i for i in range(4) if G0[i, i] != 0)
    f = sp.simplify(G[k, k] / G0[k, k])
    assert zero(G - f * G0), "G(t) is not f(t) G0 + c(t)"
    return f


def MES(m):
    if m.kind == "dephasing":
        # (|0>+|1>)/sqrt2 -> off-diagonal times e^-t: purity falls below 1
        rho = sp.Matrix([[1, sp.exp(-1)], [sp.exp(-1), 1]]) / 2
        assert (rho * rho).trace() < 1
        return False, "counterexample"
    if hermitian_up_to_scalar(m.G):
        return True, "theorem"               # unitary on states keeps the invariant volume
    # normalised flow: p0 -> p0 / (p0 + e^-2t q1 + e^-4t q3) >= p0/(p0 + e^-2t (1-p0))
    assert m.G == FLOW and m.kind == "normalised"
    p, e = sp.symbols("p e", positive=True)
    image = p / (p + e * (1 - p))
    assert sp.simplify(image.subs(p, R(1, 2)) - 1 / (1 + e)) == 0
    assert (1 / (1 + e)).subs(e, R(1, 4)) > R(1, 2)   # {p0 > 1/2} lands strictly inside itself
    return False, "counterexample"


def reverses(m):
    """Theta = U K with Theta Phi(t,s) Theta^-1 = Phi(-s,-t)^-1 on states: U G0* U^+ = G0, f even."""
    U = m.U
    assert zero(U * U.H - sp.eye(4)) and scalar(U * U.conjugate())
    f = date_factor(m)
    G0 = m.G.subs(t, 0)
    return sp.expand(f.subs(t, -t) - f) == 0 and scalar(U * G0.conjugate() * U.H - G0)


def keeps(m):
    if not zero(m.U * m.omega.conjugate() * m.U.H - m.omega):
        return False
    for A in m.variables:
        B = m.U * A.conjugate() * m.U.H
        if not (zero(B - A) or zero(B + A)):
            return False
    return True


def obstruction(m):
    """Exact proof that no reversal keeps the variables: U must be diagonal, and a cycle forbids it."""
    G, (P, C) = m.G, m.variables
    assert G.is_diagonal() and herm(G) and P.is_diagonal() and P * P == P
    lv = [G[i, i] for i in range(4)]
    assert sorted(lv) != sorted(max(lv) + min(lv) - v for v in lv)    # so no unitary reversal
    assert len({(G[i, i], P[i, i]) for i in range(4)}) == 4           # so U is diagonal
    prod = sp.expand(C[0, 2] * C[2, 3] * C[3, 0])
    # U_jj U_kk* conj(C_jk) = s C_jk around a 3-cycle gives conj(prod) = s prod, s = +1 or -1
    return all(sp.expand(sp.conjugate(prod) - s * prod) != 0 for s in (1, -1))


def REV(m):
    if m.kind == "dephasing":
        assert TRV(m)[0] is False
        return False, "theorem"              # a reversal would make the motion onto
    if reverses(m):
        return True, "witness"
    raise Undecided("REV")


def RVS(m):
    if m.kind == "dephasing":
        assert REV(m)[0] is False
        return False, "theorem"
    if reverses(m) and keeps(m):
        return True, "witness"
    if obstruction(m):
        return False, "counterexample"
    raise Undecided("RVS")


def GRP(m):
    return zero(bare(m.G) - bare(m.G.subs(t, 0))), "identity"


def TRV(m):
    if m.kind == "dephasing":
        # a preimage of (|0>+|1>)/sqrt2 would need the off-diagonal element e^t/2: not a state
        pre = sp.Matrix([[1, sp.E], [sp.E, 1]]) / 2
        assert min(pre.eigenvals()) < 0
        return False, "counterexample"
    if m.kind == "normalised":
        assert diag(1, sp.exp(-t), sp.exp(-t), sp.exp(-2 * t)).det() != 0
    return True, "theorem"                   # an invertible linear map, also after renormalising


def NRM(m):
    return True, "cannot fail"               # states are unit vectors and motion maps states


def ACT(m):
    """A date-free action with the energy as conserved charge: i W psi' = (E + const) psi."""
    if m.kind == "dephasing":
        return False, "theorem"              # an action's flow is onto and keeps phase volume
    if not GRP(m)[0] or not zero(sp.diff(m.E, t)):
        return False, "theorem"              # a date-free action has date-free motion and energy
    if not hermitian_up_to_scalar(m.G):
        assert MES(m)[0] is False
        return False, "theorem"              # Liouville
    W, G0 = m.W, m.G.subs(t, 0)
    if herm(W) and all(W[:k, :k].det() > 0 for k in range(1, 5)) and scalar(W * G0 - m.E):
        assert zero(G0 * m.E - m.E * G0)     # <E> is conserved
        return True, "witness"
    raise Undecided("ACT")


def EGN(m):
    """One constant lam > 0 such that E(t)/lam generates the motion on states."""
    if m.kind == "dephasing" or not hermitian_up_to_scalar(m.G):
        return False, "theorem"              # motion not generated by a Hermitian operator
    G, E = bare(m.G), bare(m.E)
    k = next(i for i in range(4) if G[i, i] != 0)
    lam = sp.simplify(E[k, k] / G[k, k])
    if not lam.free_symbols and lam > 0 and zero(E - lam * G):
        return True, "witness"
    return False, "counterexample"


# ---------------------------------------------------------------- energy and state
def BND(m):
    """A lowest value exists: every eigenvalue of E(t) is real. PSN implies it; without PSN it can fail."""
    ok = all(v.is_real for v in m.E.eigenvals())
    return bool(ok), ("theorem" if ok else "counterexample")


def PSN(m):
    pos = herm(m.eta) and all(m.eta[:k, :k].det() > 0 for k in range(1, 5))
    return bool(pos), "data" if pos else "counterexample"


def levels(m):
    E = m.E.subs(t, 0)
    assert E.is_diagonal() and m.omega.is_diagonal() and sum(m.omega.diagonal()) == 1
    return [E[i, i] for i in range(4)], [m.omega[i, i] for i in range(4)]


def CPS(m):
    """R270/F02: no work from any number of copies iff ground-supported or Gibbs."""
    e, p = levels(m)
    assert zero(sp.diff(m.E, t) * m.omega - m.omega * sp.diff(m.E, t))
    if all(p[i] == 0 or e[i] == min(e) for i in range(4)):
        return True, "theorem"
    if all(v > 0 for v in p):
        gibbs = all(p[i] <= p[j] for i in range(4) for j in range(4) if e[i] >= e[j])
        i0 = e.index(min(e))
        ref = next((i for i in range(4) if e[i] != e[i0]), None)
        if gibbs and ref is not None:
            for i in range(4):              # (p_i/p_0)^(e_ref-e_0) = (p_ref/p_0)^(e_i-e_0)
                gibbs &= (p[i] / p[i0]) ** (e[ref] - e[i0]) == (p[ref] / p[i0]) ** (e[i] - e[i0])
        if gibbs:
            return True, "theorem"
    # one copy: a swap of two levels that draws work
    for i, j in itertools.combinations(range(4), 2):
        if (p[i] - p[j]) * (e[i] - e[j]) > 0 and (m.N is None or m.N[i, i] == m.N[j, j]):
            return False, "counterexample"
    raise Undecided("CPS")


def ALU(m):
    if m.N is None:
        return True, "data"
    assert any(not zero(m.N * U - U * m.N) for U in
               (sp.eye(4).permute([[i, j]]) for i, j in itertools.combinations(range(4), 2)))
    return False, "counterexample"


def EQW(m):
    e, p = levels(m)
    ok = all(p[i] == p[j] for i in range(4) for j in range(4) if e[i] == e[j])
    return ok, "data" if ok else "counterexample"


def LFE(m):
    """ln tr exp(-(E - h M)/kT), T > 0. Hermitian E: analytic for every Hermitian M (theorem).
    The two-level indefinite case has an exact zero of the trace."""
    if herm(m.E):
        return True, "theorem"
    if m.E.shape == (2, 2) and m.eta == diag(1, -1):
        h = sp.Symbol("h", real=True)
        M = diag(1, -1)
        assert herm(m.eta * m.E) and herm(m.eta * M)          # both eta-self-adjoint
        K = m.E - h * M
        root = sp.sqrt((K.trace() / 2)**2 - K.det())          # Z = 2 exp(-tr/2) cosh(root), kT = 1
        h0 = sp.sqrt(4 - sp.pi**2 / 4)
        assert K.trace() == 0 and h0.is_real and sp.simplify(sp.cosh(root.subs(h, h0))) == 0
        return False, "counterexample"
    raise Undecided("LFE")


def GDC(m):
    H0 = m.family.subs(t, 0)
    f = sp.simplify(m.family[2, 2] / H0[2, 2]) if H0[2, 2] != 0 else sp.Integer(1)
    assert H0.is_diagonal() and zero(m.family - f * H0) and (f == 1 or f.is_positive)
    lv = [H0[i, i] for i in range(4)]
    base = lv[0]
    same = all(sp.expand(v - base) == 0 or
               (sp.Poly(v - base, x).count_roots() == 0 and (v - base).subs(x, 0) > 0) for v in lv)
    if same:
        return True, "identity"              # the lowest level keeps its multiplicity for every real x
    count = lambda a: sum(1 for v in lv if v.subs(x, a) == min(w.subs(x, a) for w in lv))
    assert count(0) != count(R(1, 2))
    return False, "counterexample"


# ---------------------------------------------------------------- outcome rules
# A rule reads the squared amplitudes n[a][b] of a two-part state (sum 1), the squared coherences
# cA, cB of the two reduced states, and a hidden label k. It returns the joint record weights and
# the weight that each single record appears. The same code is used on numbers and on symbols.
def ind(v):
    return 0 if v == 0 else 1


def power(v, p):
    s = sum(q**p for q in v)
    return [q**p / s for q in v]


def transfer(n, cA, cB, eps=R(1, 2)):
    """R235/F04 transfer model."""
    P = [row[:] for row in n]
    pA = [n[0][0] + n[0][1], n[1][0] + n[1][1]]
    pB = [n[0][0] + n[1][0], n[0][1] + n[1][1]]
    for part, c2, p in (("A", cA, pA), ("B", cB, pB)):
        T = eps * c2 * (p[0] - p[1])
        if T == 0:
            continue
        cell = (lambda a, o: (a, o)) if part == "A" else (lambda a, o: (o, a))
        mm = [sp.Min(n[cell(0, o)[0]][cell(0, o)[1]], n[cell(1, o)[0]][cell(1, o)[1]]) for o in (0, 1)]
        for o in (0, 1):
            if mm[o] == 0:
                continue
            share = T * mm[o] / (mm[0] + mm[1])
            i, j = cell(0, o)
            P[i][j] += share
            i, j = cell(1, o)
            P[i][j] -= share
    return P


def rows(P):
    return [P[0][0] + P[0][1], P[1][0] + P[1][1]]


def cols(P):
    return [P[0][0] + P[1][0], P[0][1] + P[1][1]]


def rule(name, n, cA, cB, k=0):
    """(joint weights, weights of A's records, weights of B's records)."""
    if name == "born":
        J = n
    elif name == "uniform":
        return [[R(1, 4)] * 2, [R(1, 4)] * 2], [R(1, 2)] * 2, [R(1, 2)] * 2
    elif name == "support":
        J = [[ind(v) for v in row] for row in n]
        return J, [ind(v) for v in rows(n)], [ind(v) for v in cols(n)]
    elif name == "transfer":
        J = transfer(n, cA, cB)
    elif name == "p4" or (name == "label" and k == 1):
        v = power([n[0][0], n[0][1], n[1][0], n[1][1]], 2)
        J = [v[:2], v[2:]]
    elif name == "label":
        J = n
    else:
        raise Undecided(name)
    return J, rows(J), cols(J)


def of_one(name, p, c2, k=0):
    """Weights of a single two-level system with populations p and squared coherence c2."""
    if name == "born" or (name == "label" and k == 0):
        return list(p)
    if name == "uniform":
        return [R(1, 2)] * 2
    if name == "support":
        return [ind(v) for v in p]
    if name == "transfer":
        d = R(1, 2) * c2 * (p[0] - p[1])
        return [p[0] + d, p[1] - d]
    return power(p, 2)


def of_pure(name, v, k=0):
    v = [sp.sympify(q) for q in v]               # exact arithmetic, never floats
    s = v[0]**2 + v[1]**2
    p = [v[0]**2 / s, v[1]**2 / s]
    return of_one(name, p, p[0] * p[1], k)


def data(M):
    """n, cA, cB of a real amplitude table."""
    s = sum(M[a][b]**2 for a in (0, 1) for b in (0, 1))
    n = [[R(M[a][b]**2, s) for b in (0, 1)] for a in (0, 1)]
    cA = R(M[0][0] * M[1][0] + M[0][1] * M[1][1], s)**2
    cB = R(M[0][0] * M[0][1] + M[1][0] * M[1][1], s)**2
    return n, cA, cB


def turn(U, M, V):
    return [[sum(U[a][c] * M[c][d] * V[b][d] for c in (0, 1) for d in (0, 1))
             for b in (0, 1)] for a in (0, 1)]


# exact instances: integer states and integer orthogonal bases (rules normalise)
STATES = [[[1, 1], [1, 0]], [[1, 0], [0, 1]], [[1, 1], [0, 0]], [[1, 0], [0, 0]], [[2, 1], [1, 3]],
          [[3, 4], [0, 0]], [[1, 1], [1, -1]], [[2, 1], [0, 1]], [[1, 2], [1, 2]]]
BASES = [[[1, 0], [0, 1]], [[1, 1], [1, -1]], [[3, 4], [-4, 3]]]

# general symbols
n4 = sp.symbols("n0:4", positive=True)
CA, CB = sp.symbols("cA cB", positive=True)


def patterns():
    """A general table and every table with some cells zero, with the coherences each can have.
    A coherence of A vanishes unless some b has both cells nonzero; likewise for B."""
    for pat in itertools.product((1, 0), repeat=4):
        if any(pat):
            v = [n4[i] * pat[i] for i in range(4)]
            cA = CA if (v[0] != 0 and v[2] != 0) or (v[1] != 0 and v[3] != 0) else 0
            cB = CB if (v[0] != 0 and v[1] != 0) or (v[2] != 0 and v[3] != 0) else 0
            yield [v[:2], v[2:]], cA, cB


def same(a, b):
    return all(sp.simplify(u - v) == 0 for u, v in zip(a, b))


def flat(J):
    return J[0] + J[1]


def reduced_state_invariant():
    """A unitary on one part leaves the other part's reduced state (populations and coherences) alone."""
    z = sp.symbols("z0:4")
    w = sp.symbols("w0:4")                       # w = conj z
    al, be, alc, bec = sp.symbols("al be alc bec")
    UA, UAc = [[al, -bec], [be, alc]], [[alc, -be], [bec, al]]
    for b, d in itertools.product((0, 1), repeat=2):
        new = sum(sum(UA[a][c] * z[2 * c + b] for c in (0, 1)) *
                  sum(UAc[a][e] * w[2 * e + d] for e in (0, 1)) for a in (0, 1))
        old = z[b] * w[d] + z[2 + b] * w[2 + d]
        if sp.expand(new - (al * alc + be * bec) * old) != 0:
            return False
    return True                                  # and |al|^2 + |be|^2 = 1


@lru_cache(maxsize=None)
def nos_of(name):
    for k in (0, 1):
        for M, B in itertools.product(STATES, BASES):
            # B's records under Alice's bases, A's records under Bob's bases
            if len({tuple(rule(name, *data(turn(U, M, B)), k)[2]) for U in BASES}) > 1:
                return False, "counterexample"
            if len({tuple(rule(name, *data(turn(B, M, V)), k)[1]) for V in BASES}) > 1:
                return False, "counterexample"
        for M in STATES:                         # an added part in a sharp state changes nothing
            if M[1] == [0, 0] and not same(rule(name, *data(M), k)[2], of_pure(name, M[0], k)):
                return False, "counterexample"
    assert reduced_state_invariant()
    for k in (0, 1):                             # records of one part depend on its reduced state only
        for n, cA, cB in patterns():
            J, ra, rb = rule(name, n, cA, cB, k)
            if not (same(rb, of_one(name, cols(n), cB, k)) and same(ra, of_one(name, rows(n), cA, k))):
                raise Undecided("NOS " + name)
    return True, "identity"


@lru_cache(maxsize=None)
def cnd_of(name):
    """Is there one function R of the state vector with joint = first weight times R(conditional)?"""
    needed = {}
    for k in (0, 1):
        for M in STATES + [turn(B, M, V) for M in STATES[:4] for B in BASES[1:2] for V in BASES[:1]]:
            J, ra, _ = rule(name, *data(M), k)
            for a in (0, 1):
                u, v = M[a]
                if (u, v) == (0, 0):
                    continue                     # no conditional state
                if ra[a] == 0:
                    continue
                key = (R(u**2, u**2 + v**2), sp.sign(u * v))
                val = tuple(sp.nsimplify(J[a][b] / ra[a]) for b in (0, 1))
                if needed.setdefault(key, val) != val:
                    return False, "counterexample"
    for n, cA, cB in patterns():                 # joint = first weight times the one-system rule
        J, ra, _ = rule(name, n, cA, cB)
        for a in (0, 1):
            s = n[a][0] + n[a][1]
            if s == 0:
                continue
            q = [n[a][0] / s, n[a][1] / s]
            if not same(J[a], [ra[a] * r for r in of_one(name, q, q[0] * q[1])]):
                raise Undecided("CND " + name)
    return True, "identity"


@lru_cache(maxsize=None)
def crt_of(name):
    r = sp.Symbol("r", positive=True)
    for k in (0, 1):
        if not same(of_pure(name, [1, 0], k), [1, 0]):
            return False, "counterexample"
        for M in ([[1, 0], [0, 0]], [[3, 4], [0, 0]]):
            J, ra, _ = rule(name, *data(M), k)
            if not (same(ra, [1, 0]) and same(J[1], [0, 0])):
                return False, "counterexample"
    for k in (0, 1):                             # a0 (x) general state, and a general state (x) b0
        J, ra, _ = rule(name, [[r, 1 - r], [0, 0]], 0, r * (1 - r), k)
        K, _, rb = rule(name, [[r, 0], [1 - r, 0]], r * (1 - r), 0, k)
        if not (same(ra, [1, 0]) and same(J[1], [0, 0]) and same(rb, [1, 0]) and same([K[0][1], K[1][1]], [0, 0])):
            raise Undecided("CRT " + name)
    return True, "identity"


@lru_cache(maxsize=None)
def out_of(name):
    """One record per run: single-record weights are probabilities and add up from the joint ones."""
    for k in (0, 1):
        for M in STATES:
            J, ra, rb = rule(name, *data(M), k)
            if not (sum(flat(J)) == 1 and sum(ra) == 1 and sum(rb) == 1 and same(rb, cols(J))
                    and all(0 <= v <= 1 for v in flat(J))):
                return False, "counterexample"
    for k in (0, 1):
        for n, cA, cB in patterns():
            J, ra, rb = rule(name, n, cA, cB, k)
            # the joint weights add to the total of the table (1 for a state); fixed or normalised
            # rules add to 1 by themselves
            total = 1 if name in ("uniform", "p4") or (name == "label" and k == 1) else sum(flat(n))
            if sp.simplify(sum(flat(J)) - total) != 0:
                raise Undecided("OUT " + name)
            if not same(rb, cols(J)) or not same(ra, rows(J)):
                raise Undecided("OUT " + name)
    return True, "identity"


@lru_cache(maxsize=None)
def svo_of(name):
    for M in STATES:
        if not same(flat(rule(name, *data(M), 0)[0]), flat(rule(name, *data(M), 1)[0])):
            return False, "counterexample"
    for n, cA, cB in patterns():
        if not same(flat(rule(name, n, cA, cB, 0)[0]), flat(rule(name, n, cA, cB, 1)[0])):
            raise Undecided("SVO " + name)
    return True, "identity"


# ---------------------------------------------------------------- hidden description
def description(m, M, UA, UB, k=0):
    """List of (weight, joint, A records, B records) for state M and the two settings."""
    J, ra, rb = rule(m.rule, *data(turn(UA, M, UB)), k)
    if m.desc == "steered":
        s = 1 if UA == BASES[0] else -1          # Alice's setting
        low = [min(J[0]), min(J[1])]
        out = []
        for lam in (1, -1):
            P = [[J[a][b] + lam * s * (1, -1)[b] * low[a] for b in (0, 1)] for a in (0, 1)]
            out.append((R(1, 2), P, rows(P), cols(P)))
    else:
        weights = (1, 1, -1) if m.desc == "signed" else (1,)
        out = [(w, J, ra, rb) for w in weights]
    assert sum(w for w, *_ in out) == 1
    for part, want in ((1, flat(J)), (2, ra), (3, rb)):   # the weighted responses give the rule
        got = [sum(o[0] * (flat(o[part]) if part == 1 else o[part])[i] for o in out) for i in range(len(want))]
        assert same(got, want), (m.name, part)
    return out


def pin_instances(m, summed):
    """A counterexample to PIN at fixed lambda? summed: first wording, sum over the other records."""
    for k in (0, 1):
        for M, B in itertools.product(STATES, BASES):
            for side in ("B", "A"):
                seen = {}
                for U in BASES:
                    UA, UB = (U, B) if side == "B" else (B, U)
                    for i, (_, J, ra, rb) in enumerate(description(m, M, UA, UB, k)):
                        if side == "B":
                            v = cols(J) if summed else rb
                        else:
                            v = rows(J) if summed else ra
                        if seen.setdefault(i, tuple(v)) != tuple(v):
                            return True
    return False


@lru_cache(maxsize=None)
def pin_of(name, summed):
    m = ALL[name]
    if pin_instances(m, summed):
        return False, "counterexample"
    if m.desc == "steered":
        raise Undecided("PIN")
    # every response is the rule's own, so independence for all states is the rule's
    ok, _ = nos_of(m.rule)
    if not ok:
        raise Undecided("PIN")
    if summed:                                   # the sum equals the record weight only if one record
        if not out_of(m.rule)[0]:
            raise Undecided("PIN summed")
    return True, "identity"


def PIN(m):
    """The weight that b is recorded, at fixed lambda, does not depend on the distant setting."""
    return pin_of(m.name, False)


def PIN_first(m):
    """First wording of F01: sum over the other side's records. Kept to show what it changes."""
    return pin_of(m.name, True)


def POS(m):
    for M, UA in itertools.product(STATES, BASES):
        for w, J, ra, rb in description(m, M, UA, BASES[0]):
            if w < 0 or any(v < 0 for v in flat(J) + ra + rb):
                return False, "counterexample"
    # non-negative for every state: squares (born, p4), constants; transfer by the proof of R235/F04
    return True, "theorem" if m.rule == "transfer" else "data"


def NOS(m): return nos_of(m.rule)
def CND(m): return cnd_of(m.rule)
def CRT(m): return crt_of(m.rule)
def OUT(m): return out_of(m.rule)
def SVO(m): return svo_of(m.rule)


STATEMENTS = {k: globals()[k] for k in KEYS}


@lru_cache(maxsize=None)
def _evaluate(name):
    m = ALL[name]
    assert class_ok(m), name
    return tuple((k, STATEMENTS[k](m)) for k in KEYS)


def evaluate(name):
    return dict(_evaluate(name))


def failing(name):
    return {k for k, (v, _) in evaluate(name).items() if not v}


def independent_claim(name, key):
    """True only if the variant breaks `key` and keeps all other 21 statements."""
    return failing(name) == {key}
