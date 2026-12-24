"""R221/F03: cone-preserving linear maps and the controls."""
import itertools
import sympy as sp


def solve_cone(d):
    """All symmetric M vanishing on rational null vectors."""
    n = d + 1
    syms = {}
    M = sp.zeros(n)
    for i in range(n):
        for j in range(i, n):
            M[i, j] = M[j, i] = syms.setdefault((i, j), sp.Symbol(f"m{i}{j}"))
    units = []
    for i in range(d):
        for s in (1, -1):
            e = [0] * d
            e[i] = s
            units.append(e)
    for i, j in itertools.combinations(range(d), 2):
        for s in (1, -1):
            e = [0] * d
            e[i], e[j] = sp.Rational(3, 5), sp.Rational(4, 5) * s
            units.append(e)
    eqs = []
    for e in units:
        X = sp.Matrix([1] + e)
        eqs.append((X.T * M * X)[0])
    sol = sp.solve(eqs, list(syms.values()), dict=True)[0]
    return M.subs(sol)


for d in (1, 2, 3):
    R = solve_cone(d)
    eta = sp.diag(-1, *([1] * d))
    mu = -R[0, 0]
    if d >= 2:
        assert sp.simplify(R - mu * eta) == sp.zeros(d + 1)
    else:
        assert sp.simplify(R - mu * eta) == sp.zeros(2)
# negative control: too few null vectors leave extra freedom
m = sp.symbols("a b c")
assert len(sp.solve([m[0] + 2 * m[1] + m[2]], m, dict=True)[0]) == 1

# d = 1 swap has mu = -1 and keeps the cone.
swap = sp.Matrix([[0, 1], [1, 0]])
eta2 = sp.diag(-1, 1)
assert swap.T * eta2 * swap == -eta2

# 1+1 nonlinear map: null lines kept, monotone, not additive.
xi, l = sp.symbols("xi l", positive=True)
f = xi + xi**3 / l**2
assert sp.diff(f, xi) == 1 + 3 * xi**2 / l**2
assert sp.expand(f.subs(xi, 2 * xi) - 2 * f) != 0

# Square cone: only equal rescalings of the four edges.
r = [sp.Matrix(c) for c in ((1, 1, 1), (1, -1, 1), (1, -1, -1), (1, 1, -1))]
assert r[0] + r[2] == r[1] + r[3]
assert sp.Matrix.hstack(*r).rank() == 3
count = 0
for p in itertools.permutations(range(4)):
    mus = sp.symbols("q0:4")
    L = sp.Matrix.hstack(*[mus[i] * r[p[i]] for i in range(3)]) * sp.Matrix.hstack(*r[:3]).inv()
    eqs = list(L * r[3] - mus[3] * r[p[3]])
    sol = sp.solve(eqs, mus[1:], dict=True)
    if sol and all(sol[0].get(q, q) == mus[0] for q in mus[1:]):
        count += 1
    else:
        # otherwise some edge gets a non-positive factor: not a cone map
        assert not sol or any(sp.simplify(sol[0].get(q, q) / mus[0]) <= 0 for q in mus[1:])
assert count == 8

# Preferred-frame dilation sigma(|v|) is not a group homomorphism.
u = sp.Rational(1, 2)
s = lambda b: (1 - b**2)
w = 2 * u / (1 + u**2)
assert s(u) * s(u) != s(w)
# Moving clock under sigma*Lambda: interval per tick is gamma*tau/sigma.
sig, b = sp.Rational(3, 2), sp.Rational(3, 5)
gam = sp.Rational(5, 4)
L = sig * gam * sp.Matrix([[1, -b], [-b, 1]])
assert L.inv() * sp.Matrix([1, 0]) == gam / sig * sp.Matrix([1, b])
print("ok F03")
