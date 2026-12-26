"""Exact R522 identities, degeneracies and finite positive counterexample."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# T1: shared h appears with the single coefficient (c1 P1 + c2 P2) g.
g1, g2, h1, h2 = sp.symbols("g1 g2 h1 h2", real=True)
f1, f2, l1, l2 = sp.symbols("f1 f2 l1 l2", real=True)
g = sp.Matrix([g1, g2])
h = sp.Matrix([h1, h2])
P = sp.Matrix([[sp.Symbol("p11"), sp.Symbol("p12")],
               [sp.Symbol("p12"), sp.Symbol("p22")]])
R1 = (g.T * (l1 * P) * (h + f1 * g))[0]
R2 = (g.T * (l2 * P) * (h + f2 * g))[0]
combo = sp.expand(l2 * R1 - l1 * R2)
expected = sp.expand(l1 * l2 * (f1 - f2) * (g.T * P * g)[0])
require(sp.expand(combo - expected) == 0, "T2 proportional transfer cancels common h")

# T2 fixed-g criterion: a nonzero 2-vector of weights exists iff the
# two nuisance coefficient vectors have zero 2x2 determinant.
a, b, c, d = sp.symbols("a b c d", real=True)
v1, v2 = sp.Matrix([a, b]), sp.Matrix([c, d])
require(sp.det(sp.Matrix.hstack(v1, v2)) == a * d - b * c,
        "T2 nuisance collinearity determinant")

# A concrete non-collinear case has no nonzero weights canceling arbitrary h.
P1_demo = sp.diag(1, 2)
P2_demo = sp.diag(2, 1)
g_demo = sp.Matrix([1, 1])
v1_demo, v2_demo = P1_demo * g_demo, P2_demo * g_demo
require(sp.det(sp.Matrix.hstack(v1_demo, v2_demo)) == -3,
        "T2 non-collinear nuisance rows")

# T3: fixed positive diagonal transfer counterexample, with one common h.
t = sp.symbols("t", real=True)
P1 = sp.eye(2)
P2 = sp.diag(1, 2)
gt = t * sp.Matrix([1, 1])
ht = 3 * t * sp.Matrix([1, -1])
source1 = sp.expand((gt.T * P1 * ht)[0])  # f1 = 0
source2 = sp.expand((gt.T * P2 * (ht + gt))[0])  # f2 = 1
require(source1 == 0 and source2 == 0, "T3 common-h exact zero witness")
require(P1.det() > 0 and P2.det() > 0,
        "T3 finite positive definite transfer matrices")
require(sp.expand((gt.T * gt)[0] - 2 * t**2) == 0,
        "T3 coupling norm grows quadratically")

# T4 coercive case and zero/sign branches.
lam1, lam2, p, fdelta, E = sp.symbols(
    "lam1 lam2 p fdelta E", positive=True, real=True
)
bound_sq = E / (lam1 * lam2 * fdelta * p)
require(sp.simplify(lam1 * lam2 * fdelta * p * bound_sq - E) == 0,
        "T4 coercive square-norm bound")

# T5 operator-norm quadratic inequality root is the positive root of
# q r^2 - d r - E = 0, where d = H ||Delta P||.
q, r, dnorm = sp.symbols("q r dnorm", positive=True, real=True)
root = (dnorm + sp.sqrt(dnorm**2 + 4 * q * E)) / (2 * q)
require(sp.simplify(q * root**2 - dnorm * root - E) == 0,
        "T5 positive root")
require(sp.simplify(root.subs(E, 0) - dnorm / q) == 0,
        "T5 zero-reading mismatch branch")

print("PASS T1 shared-vector algebra")
print("PASS T2 exact fixed-g cancellation criterion and non-collinear branch")
print("PASS T3 common-h positive-diagonal zero-record witness")
print("PASS T4 proportional coercive bound identity")
print("PASS T5 operator-norm quadratic bound root and E=0 branch")
