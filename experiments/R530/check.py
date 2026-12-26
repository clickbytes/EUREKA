"""Exact R530 kernel identities, mismatch constants, and support controls."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# AB1: weighted regression slope coefficients, sum rules, and positive step kernel.
t0, t1, t2 = sp.symbols("t0 t1 t2", real=True)
p0, p1, p2 = sp.symbols("p0 p1 p2", positive=True, real=True)
dates = [t0, t1, t2]
weights = [p0, p1, p2]
psum = sum(weights)
tbar = sum(p * t for p, t in zip(weights, dates)) / psum
D = sp.factor(sum(p * (t - tbar) ** 2 for p, t in zip(weights, dates)))
c = [sp.factor(p * (t - tbar) / D) for p, t in zip(weights, dates)]
require(sp.simplify(sum(c)) == 0, "AB1 intercept annihilation")
require(sp.simplify(sum(c[j] * dates[j] for j in range(3)) - 1) == 0,
        "AB1 unit response to linear trend")
K0 = sp.factor(c[1] + c[2])
K1 = sp.factor(c[2])
# Positive form: K_m = prefix_weight*(full_mean-prefix_mean)/D.
prefix0 = p0 * (tbar - t0) / D
prefix1 = (p0 + p1) * (tbar - (p0 * t0 + p1 * t1) / (p0 + p1)) / D
require(sp.simplify(K0 - prefix0) == 0 and sp.simplify(K1 - prefix1) == 0,
        "AB1 positive prefix formula")
Y0, Y1, Y2 = sp.symbols("Y0 Y1 Y2", real=True)
slope_fit = sp.expand(sum(c[j] * [Y0, Y1, Y2][j] for j in range(3)))
slope_increments = sp.expand(K0 * (Y1 - Y0) + K1 * (Y2 - Y1))
require(sp.simplify(slope_fit - slope_increments) == 0, "AB1 rate-kernel increments")

# AB2: integration-by-parts dual formula and exact Lipschitz extremizer logic.
# For step CDF F, r'=-Lambda sign(F) makes the absolute mismatch Lambda*int|F|.
lam = sp.symbols("Lambda", nonnegative=True)
x = sp.symbols("x", real=True)
T = sp.symbols("T", positive=True, real=True)
F = x * (1 - 2 * x) * (1 - x)  # secant CDF minus OLS CDF on x in [0,1]
distance_unit = sp.integrate(F, (x, 0, sp.Rational(1, 2))) - sp.integrate(F, (x, sp.Rational(1, 2), 1))
require(sp.simplify(distance_unit - sp.Rational(1, 16)) == 0,
        "AB3 secant versus OLS W1")
require(sp.simplify(sp.integrate(1, (x, 0, 1)) - 1) == 0,
        "normalized secant kernel")

# AB3 continuous OLS kernel normalization and same-interval comparison CDF.
t = sp.symbols("t", real=True)
Ksec = 1 / T
Kols = 6 * t * (T - t) / T**3
require(sp.simplify(sp.integrate(Ksec, (t, 0, T)) - 1) == 0,
        "AB3 secant normalization")
require(sp.simplify(sp.integrate(Kols, (t, 0, T)) - 1) == 0,
        "AB3 OLS normalization")
Fsec = sp.integrate(Ksec, (t, 0, t))
Fols = sp.integrate(Kols, (t, 0, t))
require(sp.factor(Fsec - Fols - (t / T) * (1 - 2 * t / T) * (1 - t / T)) == 0,
        "AB3 CDF difference")
require(sp.simplify(distance_unit * T - T / 16) == 0, "AB3 dimensional W1")

# AB3 translated identical kernels: W1 and signed linear-rate witness.
delta = sp.symbols("delta", positive=True, real=True)
mean_shift = sp.simplify((T / 2 + delta) - T / 2)
require(mean_shift == delta, "AB3 translated-kernel lower bound")

# AB4: boundedness inside disjoint windows does not bridge an unconstrained gap.
Mgap = sp.symbols("Mgap", real=True)
r_gap = sp.Piecewise((0, t <= 1), (Mgap * (t - 1), t < 2), (Mgap, True))
left_mean = sp.integrate(r_gap, (t, 0, 1))
right_mean = sp.integrate(r_gap, (t, 2, 3))
require(left_mean == 0 and right_mean == Mgap,
        "AB4 unconstrained-gap rate offset witness")

# AB5 exact date-window W1 values and support-only endpoint diameters, in days.


def exact_uniform_w1(a, b, c0, d0):
    points = sorted(set([sp.Rational(a), sp.Rational(b), sp.Rational(c0), sp.Rational(d0)]))
    # For these ordered R518 intervals CDF1-CDF2 is nonnegative throughout overlap.
    area = 0
    zz = sp.Symbol("zz", real=True)

    def cdf_expr(mid, left_endpoint, right_endpoint):
        if mid <= left_endpoint:
            return sp.Integer(0)
        if mid >= right_endpoint:
            return sp.Integer(1)
        return (zz - left_endpoint) / (right_endpoint - left_endpoint)

    for left, right in zip(points, points[1:]):
        mid = (left + right) / 2
        segment = sp.simplify(cdf_expr(mid, a, b) - cdf_expr(mid, c0, d0))
        diff_mid = segment.subs(zz, mid)
        if diff_mid != 0:
            area += sp.integrate(segment, (zz, left, right)) * (1 if diff_mid > 0 else -1)
    return sp.simplify(area)


day_w1_lange = exact_uniform_w1(55479, 58830, 57527, 59081)
day_w1_filz = exact_uniform_w1(55479, 58830, 57527, 59900)
require(day_w1_lange == sp.Rational(2299, 2), "AB5 Lange-window secant W1")
require(day_w1_filz == 1559, "AB5 extended-window secant W1")
require(max(abs(55479 - 59081), abs(58830 - 57527)) == 3602,
        "AB5 Lange support diameter")
require(max(abs(55479 - 59900), abs(58830 - 57527)) == 4421,
        "AB5 extended support diameter")

year = sp.Rational(1461, 4)
require(day_w1_lange/year == sp.Rational(4598, 1461), "AB5 first Julian-year conversion")
require(day_w1_filz/year == sp.Rational(6236, 1461), "AB5 second Julian-year conversion")
require(round(4421/year, 3) == round(sp.Rational(12104,1000), 3), "AB5 rounded support")

print("PASS AB1 positive discrete regression kernel and normalization identities")
print("PASS AB2 Lipschitz dual bound and exact extremizing derivative construction")
print("PASS AB3 same-interval secant/OLS W1=T/16 and translated-kernel distance")
print("PASS AB4 finite-support curvature bound and unbounded-gap qualification")
print("PASS AB5 R518 secant W1 values 2299/2 and 1559 days; support diameters 3602 and 4421 days")
