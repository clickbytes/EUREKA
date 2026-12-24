"""F01: flow and metric from isotropy and homogeneity."""
import sympy as sp
from common import curvature, zero, nonzero

X = sp.Matrix(sp.symbols("x y z"))
Y = sp.Matrix(sp.symbols("p q r"))
H = sp.symbols("H")

def rot(axis):
    c, s = sp.Rational(3, 5), sp.Rational(4, 5)
    i, j = [k for k in range(3) if k != axis]
    M = sp.eye(3)
    M[i, i], M[i, j], M[j, i], M[j, j] = c, -s, s, c
    return M

def about(v, x0, R):
    """Defect of isotropy of the flow about the comoving observer at x0."""
    w = lambda r: v(x0 + r) - v(x0)
    return (w(R * Y) - R * w(Y)).expand()

hubble = lambda x: H * x
cubic = lambda x: (x.dot(x)) * x          # isotropic about the origin only
shear = sp.diag(1, 1, -2)
aniso = lambda x: shear * x               # homogeneous, not isotropic
rigid = sp.Matrix([[0, -1, 0], [1, 0, 0], [0, 0, 0]])
spin = lambda x: rigid * x                # homogeneous, axial, divergence free
for n in range(3):
    zero(about(hubble, X, rot(n)).norm())
    zero(about(cubic, sp.zeros(3, 1), rot(n)).norm())
nonzero(about(cubic, sp.Matrix([1, 0, 0]), rot(2)).norm())
for v in (aniso, spin):
    zero((v(X + Y) - v(X) - v(Y)).norm())                 # homogeneity holds
    assert any(about(v, X, rot(n)) != sp.zeros(3, 1) for n in range(3))

# Triangle step: u, w independent => (s1-s3)u + (s2-s3)w = 0 forces s1=s2=s3.
u, w = sp.Matrix([1, 0, 0]), sp.Matrix([1, 2, 0])
s1, s2, s3 = sp.symbols("s1 s2 s3")
sol = sp.solve(list(s1 * u + s2 * w - s3 * (u + w)), [s1, s2], dict=True)
assert sol == [{s1: s3, s2: s3}]
# The only matrices commuting with two rotations about different axes are multiples of 1.
A = sp.Matrix(3, 3, sp.symbols("m0:9"))
eqs = list(A * rot(0) - rot(0) * A) + list(A * rot(2) - rot(2) * A)
S = sp.solve(eqs, list(A), dict=True)[0]
B = A.subs(S)
assert len(B.free_symbols) == 1 and B[0, 0] == B[1, 1] == B[2, 2]

# Metric: ds^2 = -dt^2 + a^2 [dr^2/(1-K r^2) + r^2 dOmega^2] (c = 1).
r, th, K = sp.symbols("r theta K")
g3 = sp.diag(1 / (1 - K * r**2), r**2, r**2 * sp.sin(th)**2)
ph = sp.symbols("phi")
_, Riem, _, R3 = curvature(g3, [r, th, ph])
for a in range(3):
    for b in range(3):
        for c in range(3):
            for d in range(3):
                const = K * (int(a == c) * g3[b, d] - int(a == d) * g3[b, c])
                zero(Riem[a, b, c, d] - const)     # constant curvature for every K
zero(R3 - 6 * K)
print("PASS F01")
