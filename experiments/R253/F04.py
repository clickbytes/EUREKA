"""F04: thin-torus model, translation algebra, Laughlin degree."""
from itertools import combinations
from fractions import Fraction
from sympy import symbols, Poly, prod, Matrix, zeros, exp, pi, I, simplify, eye

U1, U2 = Fraction(3), Fraction(1)


def energies(N, Nf):
    for occ in combinations(range(Nf), N):
        s = set(occ)
        yield frozenset(s), sum(U1*((j+1) % Nf in s) + U2*((j+2) % Nf in s) for j in s)


for N in (2, 3, 4):
    Nf = 3*N
    E = dict(energies(N, Nf))
    g = [s for s, v in E.items() if v == 0]
    assert len(g) == 3 and min(v for v in E.values() if v > 0) == U2
    shift = lambda s: frozenset((j-1) % Nf for j in s)
    for s in g:
        assert shift(s) in g and shift(s) != s and shift(shift(shift(s))) == s
        assert E[shift(s)] == E[s]
    assert Fraction(N, Nf) == Fraction(1, 3)
    # negative control: one extra orbital lifts the threefold degeneracy
    E2 = dict(energies(N, Nf+1))
    assert len([v for v in E2.values() if v == 0]) != 3
# t2 t1 = w t1 t2
for Nf in (3, 6):
    w = exp(2*pi*I/Nf)
    t1 = zeros(Nf); t2 = zeros(Nf)
    for j in range(Nf):
        t1[(j+1) % Nf, j] = 1
        t2[j, j] = w**j
    assert (t2*t1 - w*t1*t2).applyfunc(simplify) == zeros(Nf)
# Laughlin degree
for N in (2, 3, 4):
    z = symbols(f'z0:{N}')
    p = Poly(prod((z[i]-z[j])**3 for i in range(N) for j in range(i+1, N)), *z)
    assert all(p.degree(v) == 3*(N-1) for v in z)
    assert {sum(m) for m in p.monoms()} == {3*N*(N-1)//2}
print('F04 PASS')
