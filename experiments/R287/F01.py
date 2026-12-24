import sympy as sp

I2, Z = sp.eye(2), sp.zeros(2)
def block(a, b, c, d):
    return sp.Matrix(sp.BlockMatrix([[a, b], [c, d]]))
def free(L):
    return block(I2, L * I2, Z, I2)
def lens(P):
    return block(I2, Z, P, I2)

def jacobi(steps):
    M = sp.eye(4)
    for s in steps:
        M = s * M
    Ds = M[:2, 2:]                      # from the source vertex to the observer
    Do = M.inv()[:2, 2:]                # from the observer vertex back to the source
    return Ds, Do

R = sp.Rational
P = sp.Matrix([[2, 3], [3, -1]])
Q = sp.Matrix([[0, R(1, 2)], [R(1, 2), 5]])
Ds, Do = jacobi([free(1), lens(P), free(2), lens(Q), free(R(1, 3))])
assert sp.simplify(Do + Ds.T) == Z
assert Ds != Ds.T                       # the identity is not trivial
assert sorted((Ds.T * Ds).eigenvals().items(), key=str) == sorted((Do.T * Do).eigenvals().items(), key=str)
# a non-symmetric tidal matrix breaks the matrix identity but not the determinants
Ds2, Do2 = jacobi([free(1), lens(sp.Matrix([[0, 1], [0, 0]])), free(1), lens(sp.Matrix([[1, 0], [2, 3]])), free(1)])
assert sp.simplify(Do2 + Ds2.T) != Z
assert Ds2.det() == Do2.det()
# Jacobi's complementary minor identity for a generic 4x4 matrix with m = 2
Mg = sp.Matrix(4, 4, [2, 1, 0, 3, 1, 1, 4, 0, 0, 2, 1, 1, 5, 0, 1, 2])
assert Mg.inv()[:2, 2:].det() == Mg[:2, 2:].det() / Mg.det()

# torsion countermodel: connection, metric compatibility, null norm, linearised rays
g = sp.diag(-1, 1, 1, 1)
kv = sp.symbols('k0:4')
e = sp.Matrix([0, 1, 0, 0])
l = sp.Matrix([R(1, 2), 0, 0, -R(1, 2)])
axis = sp.Matrix([1, 0, 0, 1])
assert (l.T * g * axis)[0] == -1
el, ll = g * e, g * l
Gam = [[[el[b] * (el[a] * ll[c] - ll[a] * el[c]) for c in range(4)] for b in range(4)] for a in range(4)]
assert all(Gam[a][b][c] + Gam[c][b][a] == 0 for a in range(4) for b in range(4) for c in range(4))
assert any(Gam[a][b][c] != Gam[a][c][b] for a in range(4) for b in range(4) for c in range(4))
k = sp.Matrix(kv)
acc = g.inv() * sp.Matrix([-sum(Gam[a][b][c] * k[b] * k[c] for b in range(4) for c in range(4)) for a in range(4)])
assert sp.expand((k.T * g * acc)[0]) == 0            # norm preserved
eps = sp.symbols('eps')
v1, v2, v0, v3 = sp.symbols('v1 v2 v0 v3')
lin = acc.subs({kv[0]: 1 + eps * v0, kv[1]: eps * v1, kv[2]: eps * v2, kv[3]: 1 + eps * v3})
assert [sp.expand(c).coeff(eps, 1) for c in lin[1:3]] == [v1, 0]
assert acc.subs({kv[0]: 1, kv[1]: 0, kv[2]: 0, kv[3]: 1}) == sp.zeros(4, 1)

L, s = sp.symbols('L s', positive=True)
xs = sp.exp(s) - 1
xo = sp.exp(s - L) - 1
for sol in (xs, xo):
    assert sp.simplify(sp.diff(sol, s, 2) - sp.diff(sol, s)) == 0
assert xs.subs(s, 0) == 0 and sp.diff(xs, s).subs(s, 0) == 1
assert sp.simplify(xo.subs(s, L)) == 0 and sp.simplify(sp.diff(xo, s).subs(s, L)) == 1
ratio = sp.simplify((xs.subs(s, L) * L) / (-xo.subs(s, 0) * L))
assert sp.simplify(ratio - sp.exp(L)) == 0 and ratio != 1

# cone at the ends: h = -c(t)^2 dt^2 + dx^2
cs, co, r = sp.symbols('c_s c_o r', positive=True)
ds, do, onez = r, r, cs / co
assert sp.simplify(ds - onez * (co / cs) * do) == 0
assert sp.simplify((ds - onez * do).subs({cs: 2, co: 1})) != 0

# screen metric does not depend on shifts along k (observer independence)
a1, a2 = sp.symbols('a1 a2')
e1, e2 = sp.Matrix([0, 1, 0, 0]), sp.Matrix([0, 0, 1, 0])
f = [e1 + a1 * axis, e2 + a2 * axis]
assert sp.Matrix(2, 2, lambda i, j: sp.expand((f[i].T * g * f[j])[0])) == I2
print('PASS F01')
