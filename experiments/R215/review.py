"""Independent exact reconstruction of the R197/F01-F05 controls."""

import sympy as sp


def eq(left, right):
    if isinstance(left, sp.MatrixBase) or isinstance(right, sp.MatrixBase):
        if left != right:
            raise AssertionError((left, right))
        return
    err = sp.cancel(left - right)
    if err != 0:
        raise AssertionError(err)


# F01: common proper-time sampling gives action-valued integrals. The
# integrated ratio is Lambda-weighted and changes under common modulation.
p = sp.Rational(1, 2)
x1, x2 = sp.Rational(1, 2), sp.Rational(3, 2)
L1, L2 = sp.Integer(1), sp.Integer(1)
L = p * L1 + (1 - p) * L2
V = p * L1 * x1 + (1 - p) * L2 * x2
eq(V / L, 1)
kappa, aa, bb = sp.symbols("kappa aa bb", positive=True)
eq(kappa * L * (aa + bb * V/L), kappa * (aa * L + bb * V))
# Double both energies only in the second dwell: the weighted mean becomes 7/6.
eq((p*L1*x1 + (1-p)*2*L2*x2) / (p*L1 + (1-p)*2*L2), sp.Rational(7, 6))

# F02: determinant and cross-ratio cancellation; rank-one iff all pairs
# of row compositions or all integrated ratios coincide.
a, b, d, e = sp.symbols("a b d e", nonnegative=True)
L1, L2, s1, s2 = sp.symbols("L1 L2 s1 s2", positive=True)
r1, r2, g1, g2 = sp.symbols("rho1 rho2 g1 g2", positive=True)
C = sp.Matrix([[r1*g1*L1*(a+b*s1), r1*g2*L2*(a+b*s2)],
               [r2*g1*L1*(d+e*s1), r2*g2*L2*(d+e*s2)]])
D = a*e-b*d
eq(C.det(), r1*r2*g1*g2*L1*L2*D*(s2-s1))
W = C[0, 0]*C[1, 1]/(C[0, 1]*C[1, 0])
eq(W-1, D*(s2-s1)/((a+b*s2)*(d+e*s1)))
eq(C.subs(s2, s1).det(), 0)
eq(C.subs({d: 2*a, e: 2*b}).det(), 0)
# Cell-specific gains destroy cancellation; mismatched sampling can create rank.
same = sp.ones(2, 2)
cell_gain = sp.Matrix([[2, 1], [1, 1]])
eq(cell_gain[0, 0]*cell_gain[1, 1]/(cell_gain[0, 1]*cell_gain[1, 0]), 2)
unmatched = sp.Matrix([[1, 1], [1, 2]])
eq(unmatched.rank(), 2)

# F03: solve a calibrated column, orientation, strict positivity, and
# proportional-row and duplicate-window branches.
rows = sp.Matrix([[1, 1], [1, 2]])
Delta = sp.det(rows)
for y, expected in [(sp.Matrix([1, 2]), (0, 1)),
                    (sp.Matrix([1, 1]), (1, 0)),
                    (sp.Matrix([1, 3]), (-1, 2))]:
    P = (rows[1, 1]*y[0] - rows[0, 1]*y[1]) / Delta
    Q = (rows[0, 0]*y[1] - rows[1, 0]*y[0]) / Delta
    eq(P, expected[0]); eq(Q, expected[1])
# A valid positive point and reversed row orientation return same solution.
y = sp.Matrix([sp.Rational(3, 2), sp.Rational(5, 2)])
eq((2*y[0]-y[1])/Delta, sp.Rational(1, 2))
eq((y[1]-y[0])/Delta, 1)
eq((rows[::-1, :]).det(), -Delta)
# Dependent rows require proportional calibrated entries. Duplicate windows
# share V/L even when their positive column gains differ.
dependent_rows = sp.Matrix([[1, 2], [2, 4], [3, 6]])
eq(dependent_rows.rank(), 1)
eq(sp.Matrix([2, 4, 6]), 2*sp.Matrix([1, 2, 3]))
eq((sp.Rational(2, 3)*2)/(sp.Rational(2, 3)*1), 2)

# F04: same weighted mean gives rank one; rank two does not ensure the
# known positive response cone.
composition = sp.Matrix([[1, 0], [0, 1], [1, 1]])
equal_mean = composition*sp.Matrix([[1, 1], [1, 1]])
eq(equal_mean.rank(), 1)
eq(equal_mean[2, 0], 2)
invalid = sp.Matrix([[1, 1], [1, 2], [2, 5]])
eq(invalid.rank(), 2)
eq(invalid[2, 1]/invalid[2, 0], sp.Rational(5, 2))
assert sp.Rational(5, 2) > 2
eq(invalid.row(2), -invalid.row(0) + 3*invalid.row(1))

# F05: the nonlinear third response makes a nonzero minor with only two
# underlying positive scales. It rejects the affine response representation.
nonlinear = sp.Matrix([[1, 1, 1], [1, 2, 3], [1, 4, 9]])
eq(nonlinear.det(), 2)
eq(nonlinear.rank(), 3)
# For a varying ratio, the nonlinear integral exceeds V^2/L by weighted
# variance; exact two-point witness (L-weighted equal dwell) is 1/4.
eq((sp.Rational(1, 2)*x1**2 + sp.Rational(1, 2)*x2**2) -
   (sp.Rational(1, 2)*x1 + sp.Rational(1, 2)*x2)**2, sp.Rational(1, 4))

print("R215 independent F01-F05 reconstruction and assigned controls PASS")
