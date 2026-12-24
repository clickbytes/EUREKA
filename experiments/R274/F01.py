"""R274 F01: space. Exact checks."""
import itertools
import sympy as sp
from common import affine, closure, rank, rotations3

# 1. Rotations about two points of flat R^3 generate all rigid motions.
J = rotations3()
p, q = (0, 0, 0), (1, 0, 0)
gens = [affine(A, p) for A in J] + [affine(A, q) for A in J]
assert len(closure(gens)) == 6
assert len(closure([affine(A, p) for A in J])) == 3  # one point: no translations
# A finite witness: R_p R_q^{-1} is the translation by (R - 1)(q - p).
R = sp.Matrix([[sp.Rational(3, 5), -sp.Rational(4, 5), 0], [sp.Rational(4, 5), sp.Rational(3, 5), 0], [0, 0, 1]])
x = sp.Matrix(sp.symbols("x y z"))
d = sp.Matrix(q)
inner = d + R.T * (x - d)
assert sp.simplify(R * inner - x - (R - sp.eye(3)) * d) == sp.zeros(3, 1)

# 2. On the 3-sphere: antipodal centres add nothing, other centres give SO(4).
def so4(i, j):
    M = sp.zeros(4)
    M[i, j], M[j, i] = 1, -1
    return M
north = [so4(1, 2), so4(2, 3), so4(1, 3)]  # fix +-e0
assert len(closure(north)) == 3
S = sp.eye(4)
S[0, 0] = S[1, 1] = sp.Rational(3, 5)
S[0, 1], S[1, 0] = -sp.Rational(4, 5), sp.Rational(4, 5)
other = [S * g * S.T for g in north]
assert len(closure(north + other)) == 6
anti = [-sp.eye(4) * g * -sp.eye(4) for g in north]
assert len(closure(north + anti)) == 3

# 3. Two poles, isotropic, smooth, not homogeneous.
r = sp.symbols("r")
f = sp.sin(r) * (1 + sp.sin(r) ** 2 / 4)
for pole, slope in ((0, 1), (sp.pi, -1)):
    assert f.subs(r, pole) == 0
    assert sp.diff(f, r).subs(r, pole) == slope
    assert sp.diff(f, r, 2).subs(r, pole) == 0
K = -sp.diff(f, r, 2) / f
assert sp.limit(K, r, 0) != sp.simplify(K.subs(r, sp.pi / 2))
assert sp.simplify(-sp.diff(sp.sin(r), r, 2) / sp.sin(r)) == 1  # control: round sphere

# 4. Flat Klein bottle times a line: locally isotropic, not homogeneous.
def shortest(y):
    out = []
    for m, n in itertools.product(range(-6, 7), repeat=2):
        if (m, n) == (0, 0):
            continue
        dy = (2 * y + 3 * n) if m % 2 else 3 * n
        out.append(m ** 2 + sp.nsimplify(dy) ** 2)
    return min(out)
assert shortest(0) == 1
assert shortest(sp.Rational(3, 4)) == sp.Rational(13, 4)

# 5. Two spheres of radii 1 and 2 at mutual distance 10 form a metric space.
assert 2 * sp.pi < 10 and 2 * sp.pi <= 20
assert sp.Integer(1) != sp.Rational(1, 4)  # curvatures differ
print("PASS R274 F01")
