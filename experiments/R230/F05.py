"""R230/F05: exact Markov, fluctuation-relation and unravelling checks."""
from itertools import product
from sympy import I, Matrix, Rational as R, cos, exp, eye, log, simplify, sin, symbols, zeros

N = 12
A = [11, 0, 1]
cells = [A, [x for x in range(N) if x not in A]]
u = Matrix([[R(len(M), N) for M in cells]])


def mats(phi):
    inv = {phi[x]: x for x in phi}
    P = Matrix(2, 2, lambda i, j: R(sum(phi[x] in cells[j] for x in cells[i]), len(cells[i])))
    Rm = Matrix(2, 2, lambda i, j: R(sum(inv[x] in cells[j] for x in cells[i]), len(cells[i])))
    return P, Rm


for phi in ({x: (x + 1) % N for x in range(N)}, {x: (5 * x + 3) % N for x in range(N)}):
    P, B = mats(phi)
    assert u * P == u
    assert all(u[i] * P[i, j] == u[j] * B[j, i] for i in range(2) for j in range(2))
P, B = mats({x: (x + 1) % N for x in range(N)})
assert P == B
p0 = Matrix([[1, 0]])
assert (p0 * P**2)[0] != R(1, 3)  # exact p_A(2)=1/3 is not Markov

# L-bit ring
L = 5
X = list(product((0, 1), repeat=L))
start = [x for x in X if x[0] == 1]
for n in range(-L, L + 1):
    frac = R(sum(x[n % L] == 1 for x in start), len(start))
    assert frac == (1 if n % L == 0 else R(1, 2))
shift = lambda x: x[1:] + x[:1]
refl = lambda x: tuple(x[-i % L] for i in range(L))
assert all(refl(shift(refl(shift(x)))) == x and refl(x)[0] == x[0] for x in X)

# fluctuation relation on an arbitrary permutation
phi = {x: (5 * x + 3) % N for x in range(N)}
cell = {x: i for i, M in enumerate(cells) for x in M}
q0, q1 = [R(4, 5), R(1, 5)], [R(2, 7), R(5, 7)]
PF = {x: q0[cell[x]] / len(cells[cell[x]]) for x in range(N)}
ratio = {x: PF[x] / (q1[cell[phi[x]]] / len(cells[cell[phi[x]]])) for x in range(N)}
assert sum(PF[x] / ratio[x] for x in range(N)) == 1
for r in set(ratio.values()):
    fw = sum(PF[x] for x in range(N) if ratio[x] == r)
    bw = sum(q1[cell[phi[x]]] / len(cells[cell[phi[x]]]) for x in range(N) if ratio[x] == r)
    assert fw == r * bw
# mean sigma equals coarse entropy change when q1 is the true final distribution
pf = [sum(PF[x] for x in range(N) if cell[phi[x]] == j) for j in range(2)]
S = lambda p: -sum(p[i] * log(p[i] / len(cells[i])) for i in range(2) if p[i])
mean = sum(PF[x] * (log(q0[cell[x]] / len(cells[cell[x]])) - log(pf[cell[phi[x]]] / len(cells[cell[phi[x]]])))
           for x in range(N))
assert abs((mean - (S(pf) - S(q0))).evalf(60)) < 1e-50 and mean.evalf() > 0

# two unitary kicks average to dephasing; exact for L = sigma_z
th, a, b, c = symbols("th a b c", real=True)
rho = Matrix([[a, b + I * c], [b - I * c, 1 - a]])
U = Matrix([[exp(-I * th), 0], [0, exp(I * th)]])
avg = (U * rho * U.H + U.H * rho * U) / 2
target = Matrix([[a, (b + I * c) * cos(2 * th)], [(b - I * c) * cos(2 * th), 1 - a]])
assert (avg - target).applyfunc(lambda e: simplify(e.rewrite(cos))) == zeros(2)
Lz = Matrix([[1, 0], [0, -1]])
com = lambda x, y: x * y - y * x
second = rho - th**2 / 2 * com(Lz, com(Lz, rho))
assert (target - second).applyfunc(lambda e: e.series(th, 0, 4).removeO().expand()) == zeros(2)

# many kicks: cos^n(2 sqrt(g/n)) -> exp(-2 g)
from sympy import limit, sqrt, oo, symbols as _s
g, k = _s("g k", positive=True)
assert limit(k * log(cos(2 * sqrt(g / k))), k, oo) == -2 * g

# C3 with a strict drop but without C1: register of L = 5 bits, N = 3
S5 = [(1,) + b + (0,) for b in product((0, 1), repeat=3)]
assert len(S5) < len(start)
for n in range(1, 4):
    assert R(sum(x[n % L] == 1 for x in S5), len(S5)) == R(1, 2)

# review E1: all weight leaves the cell, no rise
ent = lambda cs, rho: -sum(p * log(p / len(c)) for c in cs if (p := sum(rho.get(x, 0) for x in c)))
c3 = [(0, 1), (2,), (3,)]
assert simplify(ent(c3, {2: R(1, 2), 3: R(1, 2)}) - ent(c3, {0: R(1, 2), 1: R(1, 2)})) == 0
# review G2: mean ln|M| falls while S_cg rises
c2 = [tuple(range(9)), (9,)]
r0 = {x: R(1, 9) for x in range(9)}
r1 = {(9 if x == 0 else x): R(1, 9) for x in range(9)}
assert sum(r1.get(x, 0) for x in c2[0]) == R(8, 9)
assert (ent(c2, r1) - ent(c2, r0)).evalf(40) > 0

# CSL numbers: 3 hbar^2 lambda/(4 m0^2 rC^2) per kg
hbar, m0 = R("1.054571817e-34"), R("1.66053907e-27")
per_kg = 3 * hbar**2 * R("3.3e-11") / (4 * m0**2 * R("1e-7") ** 2)
assert R("9e-12") < per_kg < R("11e-12")
print("PASS F05")
