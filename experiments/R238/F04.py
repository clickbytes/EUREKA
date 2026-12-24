"""R238/F04: exact checks of the dynamics route."""
from sympy import Matrix, Rational as R, symbols, simplify, factor, zeros

def stationary(k):
    n = k.rows
    Q = k.copy()
    for i in range(n):
        Q[i, i] = -sum(k[i, j] for j in range(n) if j != i)
    v = Q.T.nullspace()[0]
    return (v / sum(v)).applyfunc(simplify)

x, F = symbols("x F", positive=True)
ring = Matrix([[0, x, x**2], [1, 0, x], [F, 1, 0]])
pi = Matrix([F * (1 + x) + 1, x * (1 + x + F), x**2 * (2 + x)])
Q = ring - Matrix.diag(*[sum(ring.row(i)) for i in range(3)])
assert (Q.T * pi).expand() == zeros(3, 1)
assert simplify(pi[1] ** 2 - pi[0] * pi[2] - x**2 * (F - 1) * (F - x**2 - x + 1)) == 0
p = stationary(ring.subs({x: R(1, 2), F: 4}))
assert list(p) == [R(56, 83), R(22, 83), R(5, 83)]
assert p[0] * R(1, 2) - p[1] == R(6, 83)
u = ring.subs({x: R(3, 4), F: R(5, 16)})
pu = stationary(u)
assert list(pu) == [R(1, 3)] * 3 and pu[0] * u[0, 1] != pu[1] * u[1, 0]
b = stationary(ring.subs({x: R(1, 2), F: 1}))
assert b[1] ** 2 == b[0] * b[2]  # control

# DBL dropped: r(g)=2^(-g^3) on levels 0,1,2
r = lambda g: R(2) ** (-g**3)
k = Matrix(3, 3, lambda i, j: 0 if i == j else (r(j - i) if j > i else 1))
q = stationary(k)
assert q[1] ** 2 != q[0] * q[2] and k[0, 1] * k[1, 2] * k[2, 0] != k[0, 2] * k[2, 1] * k[1, 0]
# UNI or PRB dropped: distinct gaps 1, sqrt2, sqrt2-1 allow any pi with DBL
w = [R(1), R(1, 2), R(1, 5)]
c = stationary(Matrix(3, 3, lambda i, j: 0 if i == j else (w[j] / w[i] if j > i else 1)))
assert list(c) == [v / sum(w) for v in w]
from sympy import sqrt
assert abs((R(1, 2) ** sqrt(2) - R(1, 5)).evalf()) > R(1, 10)
# symmetric microscopic transitions give Omega_a k_ab = Omega_b k_ba
om = [6, 4, 1]
idx = [a for a, o in enumerate(om) for _ in range(o)]
t = lambda i, j: R(1, 1 + i + j + i * j)
K = Matrix(3, 3, lambda a, b_: 0 if a == b_ else sum(t(i, j) for i in range(11) for j in range(11) if idx[i] == a and idx[j] == b_) / om[a])
s = stationary(K)
assert list(s) == [R(o, 11) for o in om]
assert s[1] ** 2 != s[0] * s[2]  # RDE fails for this finite bath
# any pi stationary with a current
pa, J = [R(1, 2), R(1, 3), R(1, 6)], R(7)
W = zeros(3)
for i in range(3):
    j = (i + 1) % 3
    W[i, j] = (1 + J) / pa[i]
    W[j, i] = 1 / pa[j]
assert list(stationary(W)) == pa
# RDE dropped, probes at all gaps allowed: ratio phi(Eb)/phi(Ea)
phi = lambda e: R(1) / (1 + e**2)
m = stationary(Matrix(3, 3, lambda a, b_: 0 if a == b_ else phi(b_)))
assert list(m) == [R(10, 17), R(5, 17), R(2, 17)]
assert m[1] ** 2 != m[0] * m[2] and phi(1) / phi(0) != phi(2) / phi(1)
print("PASS F04")
