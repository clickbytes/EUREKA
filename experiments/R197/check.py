"""R197. Exact integrated two-scale, calibration and inverse controls."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. A time fraction p at energy L1 with ratio x1, then L2 with ratio x2.
p, L1, L2, x1, x2 = sp.symbols("p L1 L2 x1 x2", positive=True)
mean_L = p*L1+(1-p)*L2
mean_v = p*L1*x1+(1-p)*L2*x2
weight = p*L1/mean_L
equal(mean_v/mean_L, weight*x1+(1-weight)*x2)
equal(mean_v-mean_L*(p*x1+(1-p)*x2), p*(1-p)*(L1-L2)*(x1-x2))

# F02. Compare two rows and windows, keeping all gains.
a, b, d, e = sp.symbols("a b d e", nonnegative=True)
g, h, k, n = sp.symbols("g h k n", positive=True)
rows = sp.Matrix([[a, b], [d, e]])
scales = sp.Matrix([[L1, L2], [L1*x1, L2*x2]])
base = rows*scales
measured = sp.diag(g, h)*base*sp.diag(k, n)
det = a*e-b*d
equal(measured.det(), g*h*k*n*det*L1*L2*(x2-x1))
equal(measured.det().subs(x2, x1), 0)
equal(measured.det().subs({d: g*a, e: g*b}), 0)


def cross(matrix):
    return matrix[0, 0]*matrix[1, 1]/(matrix[1, 0]*matrix[0, 1])


equal(cross(measured), cross(base))
equal(cross(measured).subs(x2, x1), 1)

# F03. Assume nonzero determinant for inversion. A common residual scale
# just multiplies both recovered integrals.
Ci, Cj = k*base[0, 0], k*base[1, 0]
ratio = Ci/Cj
equal((e*Ci-b*Cj)/det, k*L1)
equal((a*Cj-d*Ci)/det, k*L1*x1)
equal(ratio*e-b, det/(d+e*x1))
equal((a-ratio*d)/(ratio*e-b), x1)
equal((Ci/Cj).subs({a: g*d, b: g*e}), g)
# Rows (1,1),(1,2). Data (1,2) give L=0; (1,1) give V=0.
for first, second in [(1, 2), (1, 1), (1, 3)]:
    require(min(2*first-second, second-first) <= 0)

# F04. Equal unit integrated Lambda, ratios 1 and 2.
composition = sp.Matrix([[1, 0], [0, 1], [1, 1]])
table = composition*sp.Matrix([[1, 1], [1, 2]])
equal((table-sp.Matrix([[1, 1], [1, 2], [2, 3]])).norm(), 0)
equal(table.rank(), 2)
equal(cross(table), 2)
equal(cross(table.extract([0, 2], [0, 1])), sp.Rational(3, 2))
equal((mean_v/mean_L).subs({p: sp.S.Half, L1: 1, L2: 1,
                            x1: sp.S.Half, x2: sp.Rational(3, 2)}), 1)
valid = composition*sp.Matrix([[1, 1, 1], [1, 2, 3]])
equal(valid.det(), 0)
invalid = sp.Matrix([[1, 1, 2], [1, 2, 3], [2, 5, 7]])
equal(invalid.rank(), 2)
require(invalid[2, 1]/invalid[2, 0] > max(invalid[i, 1]/invalid[i, 0] for i in (0, 1)))
equal((invalid.row(2)+invalid.row(0)-3*invalid.row(1)).norm(), 0)

# F05. Replace the last energy response by v^2/Lambda. Same two scales,
# with three windows of constant ratios and equal integrated Lambda.
nonlinear = sp.Matrix([[1, 1, 1], [1, 2, 3], [1, 4, 9]])
equal(nonlinear.det(), 2)
equal(nonlinear.rank(), 3)
print("R197 F01–F05: weighting, minors, calibrated inverse and rank counterexamples PASS")
