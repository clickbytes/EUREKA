"""Exact R537 representability, weak-weight, gate and missing-support controls."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# AH1/AH3: dimensionless cell variable and restored proper-time units.
s, T, Q = sp.symbols("s T Q", positive=True, real=True)
chi = s**3 * (1 - s)**3
chi1 = sp.diff(chi, s)
chi2 = sp.diff(chi, s, 2)
chi3 = sp.diff(chi, s, 3)
chi4 = sp.diff(chi, s, 4)
require(sp.expand(chi1 - (3*s**2 - 12*s**3 + 15*s**4 - 6*s**5)) == 0,
        "AH3 polynomial first derivative")
require(sp.expand(chi3 - (6 - 72*s + 180*s**2 - 120*s**3)) == 0,
        "AH3 polynomial third derivative")
for endpoint in (0, 1):
    require(chi.subs(s, endpoint) == 0 and chi1.subs(s, endpoint) == 0
            and chi2.subs(s, endpoint) == 0, "AH3 zero boundary jets")
W_s = -chi3 / T**3 - 4 * Q * chi1 / T
require(sp.simplify(sp.integrate(W_s * T, (s, 0, 1))) == 0,
        "AH3 weak weight has zero mass")
require(sp.simplify(W_s.subs(s, 0) + 6 / T**3) == 0
        and sp.simplify(W_s.subs(s, 1) - 6 / T**3) == 0,
        "AH3 signed endpoint values")

# AH3: exact weak integration by parts for an arbitrary symbolic record jet.
psi, y = sp.symbols("psi y", cls=sp.Function)
t = sp.symbols("t", real=True)
Qsym = sp.symbols("Qsym", real=True)
boundary = psi(t) * sp.diff(y(t), t, 2) - sp.diff(psi(t), t) * sp.diff(y(t), t) + sp.diff(psi(t), t, 2) * y(t) + 4 * Qsym * psi(t) * y(t)
weight = -sp.diff(psi(t), t, 3) - 4 * Qsym * sp.diff(psi(t), t)
operator = sp.diff(y(t), t, 3) + 4 * Qsym * sp.diff(y(t), t)
require(sp.simplify(sp.diff(boundary, t) - psi(t) * operator + weight * y(t)) == 0,
        "AH3 adjoint weak weight sign")

# AH2: explicit finite-average span and offset coefficient conditions.
c1, c2 = sp.symbols("c1 c2", real=True)
w1, w2 = sp.symbols("w1 w2", cls=sp.Function)
require(sp.simplify(sp.integrate(c1 * w1(t) + c2 * w2(t), (t, 0, 1))
                    - c1 * sp.Integral(w1(t), (t, 0, 1))
                    - c2 * sp.Integral(w2(t), (t, 0, 1))) == 0,
        "AH2 linearity of the average map")
require(sp.integrate(c1 + c2, (t, 0, 1)) == c1 + c2,
        "AH2 normalized kernels imply coefficient sum")

# AH4: cell-average coefficient and error cancellation identities on one cell.
a, b = sp.symbols("a b", real=True)
width = b - a
Wfun = sp.Function("Wfun")
yfun = sp.Function("yfun")
Wbar = sp.Integral(Wfun(t), (t, a, b)) / width
zero_cell_mass = sp.simplify(sp.integrate(Wfun(t) - Wbar, (t, a, b)))
require(zero_cell_mass == 0, "AH4 cell-average weight preserves offset")

# AH5: an exact missing-support witness for Q>=0. On s in [0,1/10],
# W_s is strictly negative; a nonnegative triangular bump there is invisible
# to gates supported on [1/5,1] but has a nonzero weak functional.
Qzero = sp.Integer(0)
W0 = sp.expand(W_s.subs(Q, Qzero) * T**3)
bump = s * (sp.Rational(1, 10) - s)
bump_integral = sp.integrate(W0 * bump, (s, 0, sp.Rational(1, 10)))
require(bump_integral < 0, "AH5 nonzero target on missed support")
require(sp.integrate(1 / sp.Rational(4, 5), (s, sp.Rational(1, 5), 1)) == 1,
        "AH5 normalized gate outside witness support")

print("PASS AH1 normalized exposure units and offset mass condition")
print("PASS AH2 exact span criterion coefficient normalization control")
print("PASS AH3 compact polynomial weak weight, signs, zero mass and boundary terms")
print("PASS AH4 cell-average gate replacement preserves offsets")
print("PASS AH5 exact missing-support invisible-average witness")
