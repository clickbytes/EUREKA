"""R235 F04: signalling."""
import sympy as sp

R = sp.Rational
M = sp.Matrix([[1, 1], [1, 0]]) / sp.sqrt(3)  # rows Alice, columns Bob
H = sp.Matrix([[1, 1], [1, -1]]) / sp.sqrt(2)

def joint(amp, p):
    w = amp.applyfunc(lambda z: sp.Abs(z)**p)
    return w / sum(w)

def bob0(amp, p):
    j = joint(amp, p)
    return sp.simplify(j[0, 0] + j[1, 0])

assert bob0(M, 4) == R(2, 3)
assert bob0(H * M, 4) == R(8, 9)
assert bob0(M, 2) == bob0(H * M, 2) == R(2, 3)  # Born control
for p in (1, 3, 4, 6):
    assert bob0(M, p) == R(2, 3)
    assert bob0(H * M, p) == R(2**p, 2**p + 2) and bob0(H * M, p) != R(2, 3)

# Failed first attempt: Schmidt state with a rotation does not signal.
th = sp.symbols("theta", real=True)
U = sp.Matrix([[sp.cos(th), sp.sin(th)], [-sp.sin(th), sp.cos(th)]])
S = sp.diag(2, 1) / sp.sqrt(5)
amp = U * S
cols = [sum(amp[i, j]**4 for i in range(2)) for j in range(2)]
assert sp.simplify(cols[0] / (cols[0] + cols[1]) - R(16, 17)) == 0

# The global p=4 rule satisfies CND: joint = Q(a) * rule of conditional state.
j = joint(H * M, 4)
amp = H * M
for a in range(2):
    Q = j[a, 0] + j[a, 1]
    w = [sp.Abs(amp[a, b])**4 for b in range(2)]
    for b in range(2):
        assert sp.simplify(Q * w[b] / sum(w) - j[a, b]) == 0

# Reduced-state rule does not signal; product of marginals is no-signalling.
def marg(amp):
    rhoB = (amp.T * amp).applyfunc(sp.simplify)
    d = [rhoB[0, 0]**2, rhoB[1, 1]**2]
    return d[0] / sum(d)
assert sp.simplify(marg(M) - marg(H * M)) == 0 and sp.simplify(marg(M) - R(4, 5)) == 0
# ...and it is not the Born marginal, so that model is a genuine countermodel.
assert marg(M) != R(2, 3)

# Equal weights from certainty: F_b = q_k for every position k of b.
q = sp.symbols("q0:4")
Fk = [sum(q[j_] * int(j_ == k) for j_ in range(4)) for k in range(4)]
sol = sp.solve([Fk[0] - x for x in Fk[1:]] + [sum(q) - 1], q, dict=True)
assert sol == [{x: R(1, 4) for x in q}]

# Step 2: two ensembles with one density matrix, equal Born average, unequal cubic average.
z0, z1 = sp.Matrix([1, 0]), sp.Matrix([0, 1])
xp, xm = (z0 + z1) / sp.sqrt(2), (z0 - z1) / sp.sqrt(2)
rho = lambda vs: sum((v * v.T for v in vs), sp.zeros(2)) / len(vs)
assert sp.simplify(rho([z0, z1]) - rho([xp, xm])) == sp.zeros(2)
b = sp.Matrix([R(3, 5), R(4, 5)])
c = lambda v: sp.simplify((b.T * v)[0]**2)
born = lambda vs: sum(c(v) for v in vs) / 2
assert sp.simplify(born([z0, z1]) - born([xp, xm])) == 0
quad = lambda vs: sum(c(v)**2 for v in vs) / 2
assert sp.simplify(quad([z0, z1]) - quad([xp, xm])) != 0

# Boundary from interior: (sigma+tau)/2 has full rank and fixes F(sigma).
f_, e0, e1 = sp.symbols("f e0 e1")
E = sp.diag(e0, e1)
sig, tau = sp.diag(1, 0), sp.eye(2) / 2
assert ((sig + tau) / 2).det() != 0
assert sp.solve(sp.Eq((E * (sig + tau) / 2).trace(), f_ / 2 + (E * tau).trace() / 2), f_) == [e0]

# Transfer model (review E4) from rho_AB of the two measured parts only.
import itertools
from fractions import Fraction as Q

def two_part(M, n3):
    """M[(a,b,c)] integer amplitudes; C is passive. Returns Born table and model."""
    N_ = sum(v * v for v in M.values())
    r = {(a, b, a2, b2): Q(sum(M.get((a, b, c), 0) * M.get((a2, b2, c), 0) for c in range(n3)), N_)
         for a, b, a2, b2 in itertools.product(range(2), repeat=4)}
    born = {(a, b): r[a, b, a, b] for a in range(2) for b in range(2)}
    P = dict(born)
    for X in (0, 1):
        cell = lambda x, y: (x, y) if X == 0 else (y, x)
        p = [born[cell(x, 0)] + born[cell(x, 1)] for x in range(2)]
        coh = sum(r[cell(0, y) + cell(1, y)] for y in range(2))
        T = Q(1, 2) * coh**2 * (p[0] - p[1])
        m = [min(born[cell(0, y)], born[cell(1, y)]) for y in range(2)]
        if T:
            for y in range(2):
                P[cell(0, y)] += T * m[y] / sum(m)
                P[cell(1, y)] -= T * m[y] / sum(m)
    return born, P

M3 = {(0, 0, 0): 3, (1, 0, 0): 2, (0, 1, 1): 1, (1, 1, 1): 2, (1, 0, 1): 1}
rot = [[3, -4], [4, 3]]
M3r = {(a, b, c): sum(rot[c][d] * M3.get((a, b, d), 0) for d in range(2))
       for a, b, c in itertools.product(range(2), repeat=3)}
born, P = two_part(M3, 2)
assert two_part(M3r, 2)[1] == P                      # C's basis has no effect
assert sum(P.values()) == 1 and min(P.values()) >= 0 and P != born
M2 = {(0, 0, 0): 2, (0, 1, 0): 1, (1, 0, 0): 1}
born, P = two_part(M2, 1)
assert P[(1, 1)] == 0 and sum(P.values()) == 1       # zero cells stay zero

# The reviewer's three-measured-part extension does signal to the pair (A,B).
src = (__import__("pathlib").Path(__file__).resolve().parent / "review_independent.py").read_text()
ns = {}
exec(src[:src.index("count = 0")], ns)
def ab(state_):
    _, table, _ = ns["model"]({k: (v, 0) for k, v in state_.items() if v}, (2, 2, 2))
    return [table[(a, b, 0)] + table[(a, b, 1)] for a in range(2) for b in range(2)]
assert ab(M3) != ab(M3r)

# The first-version uncorrelated-marginals model gives the Bell state agreement only half the time.
bell = [[R(1, 2) * R(1, 2) for b_ in range(2)] for a_ in range(2)]
assert bell[0][0] + bell[1][1] == R(1, 2)
# Step 0: the "every probability is 1" model breaks no signalling.
trivial = [[1, 1], [1, 1]]
assert sum(trivial[0]) != 1
print("PASS F04")
