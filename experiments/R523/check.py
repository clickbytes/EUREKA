"""R523 exact identities and counterexamples; no simulation or data fit."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# U1: the common time gate cancels arbitrary common charge pointwise.
di, dj, fi, fj, mu, g = sp.symbols("di dj fi fj mu g", real=True)
eta_i = 2 * di * (mu + fi) * g**2
eta_j = 2 * dj * (mu + fj) * g**2
contrast = eta_i / (2 * di) - eta_j / (2 * dj)
require(sp.factor(contrast - (fi - fj) * g**2) == 0, "U1 common-charge cancellation")
require(sp.factor(contrast / (fi - fj) - g**2) == 0, "U1 squared-response extraction")

# U2: exact finite weighted Cauchy remainder is a sum of squares.
w1, w2, g1, g2, v1, v2 = sp.symbols("w1 w2 g1 g2 v1 v2", nonnegative=True)
lhs = (w1 * g1**2 + w2 * g2**2) * (w1 * v1**2 + w2 * v2**2) - (w1 * g1 * v1 + w2 * g2 * v2)**2
require(sp.factor(lhs - w1 * w2 * (g1 * v2 - g2 * v1)**2) == 0, "U2 Cauchy sum-of-squares witness")

# U3: transfer factor and support-hole failure witness.
t, T = sp.symbols("t T", positive=True)
v_ols = 6 * t * (T - t) / T**3
uniform_transfer = sp.factor(v_ols / (1 / T))
require(sp.simplify(uniform_transfer - 6 * t * (T - t) / T**2) == 0, "U3 uniform transfer ratio")
require(sp.factor(sp.Rational(3, 2) - uniform_transfer - 6 * (t - T / 2)**2 / T**2) == 0, "U3 transfer maximum")
require(sp.integrate(1 / T, (t, 0, T)) == 1, "U3 normalized uniform gate")
require(sp.integrate(v_ols, (t, 0, T)) == 1, "U3 normalized OLS kernel")
hole_w = sp.Piecewise((2, (t >= sp.Rational(1, 2)) & (t <= 1)), (0, True))
hole_h = sp.Integer(1)
hole_v = sp.Piecewise((2, (t >= 0) & (t < sp.Rational(1, 2))), (0, True))
hole_source_integral = sp.integrate(hole_w, (t, 0, 1))
hole_kinetic_integral = sp.integrate(hole_h, (t, 0, 1))
hole_clock_integral = sp.integrate(hole_v, (t, 0, 1))
require(hole_source_integral == hole_kinetic_integral == hole_clock_integral == 1, "U3 support-hole gates normalized")
# In units of one fixed time and velocity scale, concentrate both functions on the hole.
height = sp.Symbol("height", positive=True)
response = height*hole_v/2
speed = hole_v/2
require(sp.integrate(hole_w*response**2, (t,0,1)) == 0, "blind source")
require(sp.integrate(hole_h*speed**2, (t,0,1)) == sp.Rational(1,2), "finite kinetic budget")
require(sp.integrate(hole_v*response*speed, (t,0,1)) == height, "unbounded slope")

# U4: two disjoint normalized source gates hide a nonzero response exactly.
f1, f2 = sp.symbols("f1 f2", real=True)
mu_first, mu_second = -f1, -f2
avg1 = sp.integrate(mu_first + f1, (t, 0, 1))
avg2 = sp.integrate(mu_second + f2, (t, 1, 2))
require(avg1 == 0 and avg2 == 0, "U4 invisible different-gate force witness")
require(sp.integrate(1, (t, 0, 1)) == 1 and sp.integrate(1, (t, 1, 2)) == 1, "U4 gate normalization")

# U5: exact slope kernels and cubic counterexample on a fixed interval.
Y = (t/T)**3
secant = sp.simplify((Y.subs(t, T) - Y.subs(t, 0)) / T)
ols = sp.simplify(sp.integrate((t - T / 2) * Y, (t, 0, T)) / (T**3 / 12))
secant_from_kernel = sp.simplify(sp.integrate((1 / T) * sp.diff(Y, t), (t, 0, T)))
ols_from_kernel = sp.simplify(sp.integrate(v_ols * sp.diff(Y, t), (t, 0, T)))
require(secant == 1/T and ols == sp.Rational(9, 10) / T, "U5 cubic endpoint/OLS witness")
require(secant_from_kernel == secant and ols_from_kernel == ols, "U5 derivative-kernel identities")

print("PASS R523 U1 exact common-gate cancellation and source contrast")
print("PASS R523 U2 weighted Cauchy finite exact witness")
print("PASS R523 U3 normalized kernels, optimal uniform factor 3/2, equality location, and support-hole witness")
print("PASS R523 U4 exact invisible witness for distinct source gates")
print("PASS R523 U5 secant and continuous OLS kernels; cubic witness secant=1/T, OLS=9/(10T)")
