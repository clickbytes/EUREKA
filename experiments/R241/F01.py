"""R241 F01: one-dimensional exchange characters, an S_3 doublet, label-blind states, a line."""
import itertools
import sympy as sp

# S_N: generator characters must square to 1 and obey the braid relation.
for N in (3, 4, 5):
    n = N - 1
    good = [c for c in itertools.product((1, -1), repeat=n)
            if all(c[i]*c[i+1]*c[i] == c[i+1]*c[i]*c[i+1] for i in range(n-1))]
    assert sorted(good) == [tuple([-1]*n), tuple([1]*n)]
# negative control: mixed signs break the braid relation
assert 1*(-1)*1 != (-1)*1*(-1)

# Braid group: no square relation. Unit characters are equal and free.
x, y = sp.symbols('x y', nonzero=True)
assert sp.solve(sp.factor(x*y*x - y*x*y), x) == [y]
theta = sp.Rational(1, 3)*sp.pi
q = sp.exp(sp.I*theta)
assert sp.simplify(q**2 - 1) != 0          # not allowed in S_N, allowed for braids

# S_3 doublet (two-component wave function).
s1 = sp.Matrix([[1, 0], [0, -1]])
s2 = sp.Matrix([[-1, sp.sqrt(3)], [sp.sqrt(3), 1]])/2
I2 = sp.eye(2)
assert s1*s1 == I2 and (s2*s2).applyfunc(sp.expand) == I2
assert (s1*s2*s1 - s2*s1*s2).applyfunc(sp.expand) == sp.zeros(2)
assert (s1*s2 - s2*s1).applyfunc(sp.expand) != sp.zeros(2)   # not a phase

# Label-blind states of three bosons with a two-valued hidden label, three modes.
d, k, N = 3, 2, 3
basis = list(itertools.product(range(d), repeat=N))
idx = {b: i for i, b in enumerate(basis)}
perms = list(itertools.permutations(range(N)))
def pmat(p):
    M = sp.zeros(len(basis))
    for b in basis:
        M[idx[tuple(b[p[i]] for i in range(N))], idx[b]] = 1
    return M
def cycles(p):
    seen, c = set(), 0
    for i in range(N):
        if i not in seen:
            c += 1
            while i not in seen:
                seen.add(i); i = p[i]
    return c
def sign(p):
    return (-1)**(N - cycles(p))
# trace of the symmetric projector on (V x W)^3 over the labels W
rho = sum((pmat(p)*k**cycles(p) for p in perms), sp.zeros(27))/6
anti = sum((sign(p)*pmat(p) for p in perms), sp.zeros(27))/6
sym = sum((pmat(p) for p in perms), sp.zeros(27))/6
mixed = sp.eye(27) - sym - anti
assert rho.trace() == sp.binomial(d*k + N - 1, N) == 56
assert rho*anti == sp.zeros(27)                      # no spatial antisymmetric part
assert rho*sym == 4*sym and rho*mixed == mixed        # weights dim S_lambda(C^2)/dim[lambda]
assert sym.trace() == 10 and mixed.trace() == 16 and anti.trace() == 1

# Line: relative coordinate r>0, Robin condition psi'(0)=c psi(0), real c, gives zero current.
c, a = sp.symbols('c a', real=True)
psi0 = a*sp.exp(sp.I*sp.symbols('t', real=True))
current = sp.im(sp.conjugate(psi0)*(c*psi0))
assert sp.simplify(current) == 0
assert sp.simplify(sp.im(sp.conjugate(psi0)*(sp.I*c*psi0)) - c*a**2) == 0  # control: complex c leaks
print('PASS F01')
