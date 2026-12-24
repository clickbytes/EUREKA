"""R282 independent review checks. Exact arithmetic; no import of the author's code; no live register.

Statements are those of F01.md, recoded here from their text.
"""
import itertools

import sympy as sp

I, R = sp.I, sp.Rational
s2 = sp.sqrt(2)
t, s, u = sp.symbols("t s u", real=True)


def Z(M):
    return all(sp.simplify(e) == 0 for e in M)


def proportional(A, B):
    """A = c B for one nonzero c (the two maps agree on rays)."""
    i, j = next((i, j) for i in range(B.rows) for j in range(B.cols) if sp.simplify(B[i, j]) != 0)
    c = sp.simplify(A[i, j] / B[i, j])
    return c != 0 and Z(A - c * B)


# ---- 1. The OUT variant breaks PIN as F01 words it -------------------------------------------
psi = sp.Matrix([1, 0, 0, 1]) / s2                       # (|00> + |11>)/sqrt2
comp = [sp.Matrix([1, 0]), sp.Matrix([0, 1])]
pm = [sp.Matrix([1, 1]) / s2, sp.Matrix([1, -1]) / s2]


def born(A, B):
    return [[sp.simplify(abs((sp.kronecker_product(a, b).H * psi)[0]) ** 2) for b in B] for a in A]


def support(tab):
    return [[int(v != 0) for v in row] for row in tab]


first, second = support(born(comp, comp)), support(born(pm, comp))
sum_first = [first[0][b] + first[1][b] for b in (0, 1)]
sum_second = [second[0][b] + second[1][b] for b in (0, 1)]
assert sum_first == [1, 1] and sum_second == [2, 2]      # sum_a P(a,b|x) depends on x: PIN fails
# Any description with setting-independent weights averages to the table. PIN at each lambda would make
# the averaged sum independent of x. It is not, so no description of this rule satisfies PIN.
# Control: the Born table itself has x-independent sums.
assert [sum(born(comp, comp)[a][0] for a in (0, 1))] == [sum(born(pm, comp)[a][0] for a in (0, 1))]
# Repair: PIN about "is b recorded" (not the sum) does hold here.
assert [max(first[0][b], first[1][b]) for b in (0, 1)] == [max(second[0][b], second[1][b]) for b in (0, 1)]

# ---- 2. D6: the scalar part of G is not fixed by a motion on rays ----------------------------
E0 = sp.diag(0, 0, 1, 3)
U = lambda a, b: sp.diag(*[sp.exp(-I * (E0[i, i] * (a - b) + (a**2 - b**2) / 2)) for i in range(4)])
Et = E0 + t * sp.eye(4)                                  # E = G: EGN holds with lambda = 1, c = 0
assert Z(I * sp.diff(U(t, s), t) - Et * U(t, s))
assert proportional(U(t + u, s + u), U(t, s))            # the motion on states is date-free
assert not Z(sp.diff(Et, t))                             # the energy of EGN is not

# ---- 3. REV as worded forces adjacent propagators to commute; MES does not give REV ----------
a = sp.diag(1, I)
b = sp.Matrix([[1, -1], [1, 1]]) / s2
assert Z(a.H * a - sp.eye(2)) and Z(b.H * b - sp.eye(2))   # both keep the invariant volume
assert not proportional(a * b, b * a)
# If Theta inverts a, b and ab on rays then (ab)^-1 = a^-1 b^-1, so ab = ba on rays. Contradiction.
assert proportional((a * b).inv(), b.inv() * a.inv())
assert not proportional((a * b).inv(), a.inv() * b.inv())

# ---- 4. REV does not give MES on rays; it does for finitely many states ----------------------
e = sp.symbols("e", positive=True)                         # e = exp(-t)
A = sp.diag(1, e, e, e**2)
S = sp.Matrix(4, 4, lambda i, j: int(i + j == 3))
assert proportional(S * A * S, A.inv())
assert (A / e).det() == 1                                  # the same ray map is a volume-keeping linear map on C^4
assert not Z(A.H * A - sp.eye(4))                          # and A keeps the norm only after renormalising by hand
p = sp.symbols("p", positive=True)
assert sp.simplify((p / (p + e**2 * (1 - p))).subs(p, R(1, 2)) - 1 / (1 + e**2)) == 0
assert (1 / (1 + e**2)).subs(e, R(1, 2)) > R(1, 2)
for n in (3, 4):                                           # finite sets: every permutation is reversible
    for q in itertools.permutations(range(n)):
        inv = tuple(q.index(i) for i in range(n))
        assert any(all(th[q[i]] == inv[th[i]] for i in range(n)) for th in itertools.permutations(range(n)))

# ---- 5. PIN and RVS witnesses re-derived ------------------------------------------------------
cells = sp.symbols("p0:4", nonnegative=True)
ma = sp.symbols("m0:2")
lam, sx = sp.symbols("lam sx")
P = lambda i, j: cells[2 * i + j] + lam * sx * (1, -1)[j] * ma[i]
assert all(sp.expand(P(i, 0) + P(i, 1) - cells[2 * i] - cells[2 * i + 1]) == 0 for i in (0, 1))
assert sp.expand(P(0, 0) + P(1, 0) - cells[0] - cells[2]) == sp.expand(lam * sx * (ma[0] + ma[1]))
prod = 1 * 1 * sp.conjugate(1 + I)                         # A02 A23 A30
assert all(sp.expand(sp.conjugate(prod) - k * prod) != 0 for k in (1, -1))

# ---- 6. Bounds from the witnesses that survive ------------------------------------------------
KEYS = set("MES REV RVS GRP TRV NRM ACT EGN BND PSN SVO NOS CND CRT OUT POS PIN CPS ALU EQW LFE GDC".split())
IMPLIES = [("MES", "EGN PSN"), ("NRM", "EGN"), ("REV", "RVS"), ("TRV", "REV"), ("NOS", "PIN OUT"),
           ("SVO", "CND CRT NOS OUT"), ("GRP", "ACT")]


def closure(S0):
    out = set(S0) | {"BND", "LFE"}
    while True:
        new = {c for c, pr in IMPLIES if set(pr.split()) <= out} - out
        if not new:
            return out
        out |= new


fails = [{k} for k in "RVS EGN PSN CRT CND POS PIN CPS ALU EQW GDC".split()]
fails += [{"OUT", "PIN"}, {"GRP", "ACT"}]                  # OUT variant as worded; date variant


def hitting(sets):
    """Least number of members of a generating set forced by the models (a subset missing all of a
    model's failures cannot give them)."""
    keys = sorted(set().union(*sets))
    return next(n for n in range(len(keys) + 1) for c in itertools.combinations(keys, n)
                if all(set(c) & f for f in sets))


assert hitting(fails) == 12                                # first wording (sum): OUT not forced
assert hitting(fails[:-2] + [{"OUT"}, {"GRP", "ACT"}]) == 13   # second wording (record): OUT breaks alone
upper = set("RVS EGN ACT PSN CRT CND OUT POS PIN CPS ALU EQW GDC".split())
assert len(upper) == 13 and closure(upper) == KEYS
assert closure(upper - {"ACT"}) != KEYS

# ==== Second round ============================================================================
# 7. New PIN ("is b recorded") on the OUT variant: all real two-qubit instances used here, both sides
bases = [comp, pm, [sp.Matrix([3, 4]) / 5, sp.Matrix([-4, 3]) / 5]]
states = [sp.Matrix(v) for v in ([1, 1, 1, 0], [1, 0, 0, 1], [2, 1, 1, 3], [1, 1, 1, -1])]
for v in states:
    v = v / sp.sqrt((v.T * v)[0])
    for fixed in bases:
        for side in (0, 1):
            seen = set()
            for other in bases:
                A, B = (other, fixed) if side == 0 else (fixed, other)
                tab = [[sp.simplify(((sp.kronecker_product(a, b).T * v)[0]) ** 2) for b in B] for a in A]
                lines = [[tab[i][j] for i in range(2)] if side == 0 else tab[j] for j in range(2)]
                seen.add(tuple(int(any(q != 0 for q in line)) for line in lines))
            assert len(seen) == 1

# 8. BND and LFE CAN fail in the stated class when the form is indefinite
eta = sp.diag(1, -1)
En = sp.Matrix([[0, 2], [-2, 0]])
assert Z(eta * En - En.H * eta)                            # E is eta-self-adjoint (class item 3)
assert set(En.eigenvals()) == {2 * I, -2 * I}              # no lowest value: BND fails
h = sp.symbols("h", real=True)
M = sp.diag(1, -1)
assert Z(eta * M - M.H * eta)
lam_h = (En - h * M).eigenvals()
assert set(sp.simplify(k**2) for k in lam_h) == {h**2 - 4}
h0 = sp.sqrt(4 - sp.pi**2 / 4)                             # beta = 1
assert h0.is_real and sp.simplify(2 * sp.cosh(sp.sqrt(h0**2 - 4))) == 0   # Z = 0: F is singular: LFE fails
# the same generator does not keep the volume (MES), as F04 says for an indefinite form
Phi1 = sp.cosh(2 * t) * sp.eye(2) - I * sp.sinh(2 * t) / 2 * En
assert Z((I * sp.diff(Phi1, t) - En * Phi1).applyfunc(lambda q: q.rewrite(sp.exp)))
assert not Z((Phi1.H * Phi1 - sp.eye(2)).applyfunc(lambda q: q.rewrite(sp.exp)))

# 9. D6 needs W = lambda * eta (or a basis with eta = 1), not W = lambda * 1
eta2 = sp.diag(1, 2)
E2 = sp.Matrix([[0, 2], [1, 1]])                           # eta2-self-adjoint, not Hermitian
assert Z(eta2 * E2 - E2.H * eta2) and not Z(E2 - E2.H)
assert Z(eta2.inv() * (eta2 * E2) - E2)                    # W = eta: psi' equation gives G = E
assert not Z(eta2 * E2 - E2)                               # W = 1 gives G = eta E, not E

# 10. MES does not give the mirrored REV: G(t) = e^t diag(0,1,3), unitary and commuting
c, tt = sp.symbols("c tt", real=True)
G0 = [0, 1, 3]
f = sp.exp
gaps = lambda v: (v[1] - v[0], v[2] - v[1])
# antiunitary Theta needs G(2c-t) ~ G(t) + scalar; unitary needs G(2c-t) ~ -G(t) + scalar
assert gaps(G0) != gaps(sorted(-q for q in G0))            # (1,2) against (2,1): no unitary Theta, f > 0
assert sp.solve(sp.Eq(f(2 * c - tt), f(tt)), tt) in ([c], [])   # antiunitary: only at t = c, not for all t

# 11. Lower bound and set with BND, LFE derived from PSN
IMPLIES2 = IMPLIES + [("BND", "PSN"), ("LFE", "PSN"), ("ACT", "EGN GRP PSN")]


def closure2(S0, rules):
    out = set(S0)
    while True:
        new = {c_ for c_, pr in rules if set(pr.split()) <= out} - out
        if not new:
            return out
        out |= new


assert closure2(upper | {"NRM"}, IMPLIES2) == KEYS
assert closure2((upper - {"PSN"}) | {"NRM"}, IMPLIES2) != KEYS

print("PASS R282 review: PIN on records keeps the OUT variant (13; 12 with the sum wording); "
      "BND and LFE can fail when PSN does, so they are derived, not impossible to violate")
