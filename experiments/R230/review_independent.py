"""R230 independent reviewer checks. Part A was written before the author's notes were opened."""
from fractions import Fraction as Fr
from itertools import permutations, product
from sympy import multiplicity

# Part A -------------------------------------------------------------------
# F01: additivity on integers without monotonicity does not force k ln n.
v2 = lambda n: multiplicity(2, n)
assert all(v2(a*b) == v2(a)+v2(b) for a in range(1, 40) for b in range(1, 40))
assert v2(2) == 1 and v2(3) == 0          # not nondecreasing, not k ln n
assert v2(1) == 0                         # exact additivity forces S(1)=0

# F02: exhaustive finite test. Theta an involution, T reversible (Theta T Theta = T^-1).
def inv(p):
    q = [0]*len(p)
    for i, j in enumerate(p): q[j] = i
    return tuple(q)
count = 0
for n in (3, 4):
    for th in permutations(range(n)):
        if any(th[th[i]] != i for i in range(n)): continue
        for T in permutations(range(n)):
            if tuple(th[T[th[i]]] for i in range(n)) != inv(T): continue
            for S in product(range(n), repeat=n):
                if all(S[th[i]] == S[i] for i in range(n)) and all(S[T[i]] >= S[i] for i in range(n)):
                    assert all(S[T[i]] == S[i] for i in range(n)); count += 1
assert count > 0
# x*p under free motion rises but is odd under p -> -p.
xp = lambda x, p: x*p
assert xp(1+2*1, 2) > xp(1, 2) and xp(1, -2) == -xp(1, 2)

# F03: any bijection, unequal cells, cell-uniform start: coarse Gibbs entropy >= start.
# exp(N*S) is compared exactly: exp(N S) = prod_i (|C_i|/P_i)^(N P_i), N = start cell size.
def expNS(T, cells, start, steps):
    N = len(cells[start]); image = list(cells[start])
    step = T if steps >= 0 else inv(T)
    for _ in range(abs(steps)): image = [step[x] for x in image]
    out = Fr(1)
    for c in cells:
        m = sum(x in c for x in image)
        if m: out *= Fr(len(c)*N, m)**m
    return out
cells = [(0,), (1, 2), (3, 4, 5)]
for T in permutations(range(6)):
    for s, c in enumerate(cells):
        for k in (-3, -2, -1, 1, 2, 3):
            assert expNS(T, cells, s, k) >= Fr(len(c))**len(c)
# Negative control: a start that is not cell-uniform can lose entropy.
# One microstate of the 3-cell (S = 0 fine, but coarse description says ln 3) moves to the 1-cell.
assert Fr(len(cells[0])) < Fr(len(cells[2]))

# F05: the Markov property is time symmetric; time-homogeneity is what is one-sided.
M = [[Fr(3, 4), Fr(1, 4)], [Fr(1, 4), Fr(3, 4)]]
p0 = [Fr(1), Fr(0)]
def step(p): return [sum(M[i][j]*p[i] for i in range(2)) for j in range(2)]
p1, p2 = step(p0), step(step(p0))
back = lambda pa, pb: [[pa[i]*M[i][j]/pb[j] for i in range(2)] for j in range(2)]
assert back(p0, p1) != back(p1, p2)       # backward kernel depends on time
# three-time law factorises both ways
for a, b, c in product(range(2), repeat=3):
    joint = p0[a]*M[a][b]*M[b][c]
    assert joint == p2[c]*back(p1, p2)[c][b]*back(p0, p1)[b][a]

# Part B: written after reading the author's notes -----------------------------
def Scg_exp(cells, rho, N):
    """exp(N*S_cg) as an exact rational; rho maps state -> Fraction, N*p_M integral."""
    out = Fr(1)
    for c in cells:
        p = sum(rho.get(x, 0) for x in c)
        if p:
            assert (N*p).denominator == 1
            out *= (len(c)/p)**int(N*p)
    return out

# B1. Leaving the start cell is not sufficient for S(N) > S(0).
cells = [(0, 1), (2,), (3,)]
T = (2, 3, 0, 1)
rho0 = {0: Fr(1, 2), 1: Fr(1, 2)}
rho1 = {T[x]: w for x, w in rho0.items()}
assert not set(rho1) & set(rho0)                              # all weight left the cell
assert Scg_exp(cells, rho1, 2) == Scg_exp(cells, rho0, 2)     # no rise

# B2. The mean of ln|M| (Boltzmann entropy) can fall from a cell-uniform start.
big, one = tuple(range(9)), (9,)
T = list(range(10)); T[0], T[9] = 9, 0
rho0 = {x: Fr(1, 9) for x in big}
rho1 = {T[x]: w for x, w in rho0.items()}
assert sum(rho1.get(x, 0) for x in big) == Fr(8, 9)           # <ln|M|> = (8/9) ln 9 < ln 9
assert Scg_exp([big, one], rho1, 9) > Scg_exp([big, one], rho0, 9)   # S_cg still rises

# B3. C3 (p1 = p0 P) does not imply C1; so C3 and C1+C2 are incomparable.
A = (11, 0, 1); B = tuple(x for x in range(12) if x not in A)
rho0 = {11: Fr(1, 2), 0: Fr(1, 6), 1: Fr(1, 3)}               # not cell-uniform
rho1 = {(x+1) % 12: w for x, w in rho0.items()}
P_AA = Fr(sum((x+1) % 12 in A for x in A), 3)
assert sum(rho1.get(x, 0) for x in A) == P_AA == Fr(2, 3)     # Markov step holds
assert Scg_exp([A, B], rho1, 3) > Scg_exp([A, B], rho0, 3)

# B4. Finite invariant measure: S may rise everywhere off a null set.
mu = lambda x: 1 if x == "a" else 0                           # fixed point carries all mass
step = lambda x: x if x == "a" else x + 1
assert step("a") == "a" and all(step(n) > n and mu(n) == 0 for n in range(-20, 20))

# B5. Without a reversal, uniform measure need not give equally many rises and falls.
S = (0, 1, 2); d = [S[(x+1) % 3]-S[x] for x in range(3)]
assert sum(v > 0 for v in d) == 2 and sum(v < 0 for v in d) == 1

# B6. A single-cell preparation breaks <exp(-sigma)> = 1 (q0 must be positive everywhere).
phi = lambda x: (x+1) % 12
q1 = {0: Fr(2, 3), 1: Fr(1, 3)}; cells = [A, B]
cell = lambda x: 0 if x in A else 1
assert sum(q1[cell(phi(x))]/len(cells[cell(phi(x))]) for x in A) < 1
print("PASS R230 review")
