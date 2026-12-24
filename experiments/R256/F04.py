"""R256 F04: bounds."""
from sympy import Matrix, symbols, simplify, diff, limit, oo, Rational as R, eye, zeros, solve, expand

lam, mu, K, t, e1, et = symbols("lam mu K t e1 et")
for d in (2, 3, 4):
    sol = solve(lam * (e1 + (d - 1) * et) + 2 * mu * et, et)[0]
    nu = simplify(-sol / e1)
    assert simplify(nu - lam / ((d - 1) * lam + 2 * mu)) == 0
    nK = simplify(nu.subs(lam, K - 2 * mu / d))
    assert simplify(nK - (d * K - 2 * mu) / (d * (d - 1) * K + 2 * mu)) == 0
    assert nK.subs(K, 0) == -1 and limit(nK.subs(mu, 1), K, oo) == R(1, d - 1)
    dn = simplify(diff(nK, K) * (d * (d - 1) * K + 2 * mu) ** 2)
    assert simplify(dn - 2 * mu * d * d) == 0
    assert simplify(nK.subs({K: -K, mu: -mu}, simultaneous=True) - nK) == 0  # sign blind

# acoustic tensor eigenvalues
n = Matrix([R(2, 3), R(2, 3), R(1, 3)])
Q = mu * eye(3) + (lam + mu) * n * n.T
assert Q.eigenvals() == {mu: 2, lam + 2 * mu: 1}
nu3 = t / (2 * t + 2)
assert nu3.subs(t, -2) == 1 and limit(nu3, t, oo) == R(1, 2)

# countermodel
m, l = 1, R(-3, 4)
assert m > 0 and l + 2 * m == R(5, 4) and l + 2 * m / R(3) < 0 and l / (2 * l + 2 * m) == R(-3, 2)

# clamped identity as Fourier forms: integrand difference for one mode vanishes
k = Matrix(symbols("k0:3", real=True))
a = Matrix(symbols("a0:3", real=True))
eps = (k * a.T + a * k.T) / 2
W = lam / 2 * eps.trace() ** 2 + mu * sum(q**2 for q in eps)
curl = sum((k[i] * a[j] - k[j] * a[i]) ** 2 for i in range(3) for j in range(i + 1, 3))
alt = (mu * curl + (lam + 2 * mu) * k.dot(a) ** 2) / 2
assert expand(W - alt) == 0
assert expand(W - (mu * curl + lam * k.dot(a) ** 2) / 2) != 0  # negative control

# orthotropic compliance
S = Matrix([[1, -2, 0], [-2, 5, 0], [0, 0, 1]])
assert [S[:i, :i].det() for i in (1, 2, 3)] == [1, 1, 1]
assert -S[1, 0] / S[0, 0] == 2
print("F04 ok")
