"""R243 independent review checks. Exact/symbolic. Run from any directory."""
import sympy as sp

x, l, a, t, T, c0, w = sp.symbols("x lambda a t T c0 omega", positive=True)
J = lambda Z: -sp.diff(Z, x) / Z
zero = lambda e: sp.simplify(e) == 0

# F02 cycle, derived: two isolated strokes keep J, heats N a w dJ (from T), -N w dJ (to T').
dJ, Tp = sp.symbols("dJ Tp", positive=True)
assert zero(a * dJ / T - dJ / Tp - dJ * (a / T - 1 / Tp))

# ERROR 2: J = c0 T / w^2 with ONE bath (T'=T) never yields work.
work_out = (a - 1) * (c0 * T / (a * w) ** 2 - c0 * T / w**2)  # per N w
assert zero(work_out + c0 * T * (a - 1) ** 2 * (a + 1) / (a**2 * w**2))  # <= 0 for all a>0
# Two baths do violate the Clausius sum (a=1/4, T'=2T/a), but that is not work from one bath.
av, Tv = sp.Rational(1, 4), sp.Integer(1)
Tpv = 2 * Tv / av
d = Tv / av**2 - Tpv  # J(a w,T) - J(w,T') with c0=w=1
assert d > 0 and av / Tv - 1 / Tpv > 0
assert (av - 1) * d < 0  # net work is put IN

# ERROR 1: a fixed two-port between two copies of material X. CLA both ways + continuity
# give t12 J(T) <= t21 J(T) and t21 J(T) <= t12 J(T), hence t12 = t21 when J > 0.
t12, t21, B = sp.symbols("t12 t21 B", positive=True)
assert sp.solve(sp.Eq(t12 * B - t21 * B, 0), t12) == [t21]
# F01's countermodel device, frozen for (X on port 1, Y on port 2), then plugged the other way:
gx, gy, tau = sp.Integer(1), sp.Integer(2), sp.Rational(1, 2)
assert (tau / gx) * gx - (tau / gy) * gy == 0      # as designed
assert (tau / gx) * gy - (tau / gy) * gx != 0      # swapped: flux at equal T

# ERROR 3: atom at zero and no mass near zero does not give a finite total.
# Z = exp(x^-9) = sum x^(-9k)/k!, a positive measure delta_0 + sum J^(9k-1)/(k!(9k-1)!) dJ.
j = sp.symbols("j", positive=True)
for k in (1, 2):
    assert zero(sp.integrate(j ** (9 * k - 1) * sp.exp(-x * j), (j, 0, sp.oo))
                / sp.factorial(9 * k - 1) - x ** (-9 * k))
Z = sp.exp(x**-9)
assert zero(J(Z) - 9 * x**-10)
assert sp.integrate(x**3 * J(Z), (x, 1, sp.oo)) < sp.oo   # theorem's integral
assert sp.integrate(x**3 * J(Z), (x, 0, 1)) == sp.oo      # total energy

# Theorem exponent: int_0^oo t^(D-1) e^(-tJ) dt = Gamma(D)/J^D
for D in (1, 2, 3, 4):
    assert zero(sp.integrate(t ** (D - 1) * sp.exp(-t * j), (t, 0, sp.oo)) - sp.gamma(D) / j**D)

# GAP 1: without CAN, a geometric law with ANY mean f obeys Var = f^2 + l f.
q = sp.symbols("q", positive=True)  # q = f/(f+l) in (0,1)
G = lambda s: (1 - q) / (1 - q * s)
s = sp.symbols("s")
m1 = sp.diff(G(s), s).subs(s, 1)
m2 = sp.diff(G(s), s, 2).subs(s, 1) + m1
assert zero((m2 - m1**2) - (m1**2 + m1))

# F04 sign of lambda: lambda=-l gives offset steps {l, 2l, ...}, also a positive measure.
y = sp.exp(-l * x)
m = J(y / (1 - y))
assert zero(-sp.diff(m, x) - (m**2 - l * m))

# ONS with integer multiplicities (1,2,2,...): a genuine state count that is not Planck.
m = J((1 + y) / (1 - y))
assert zero(m - 2 * l * y / (1 - y**2))
assert not zero(m - l * y / (1 - y))

# F05 model 2 from the Beta integral
u = sp.symbols("u")
lap = sum(sp.binomial(4, k) * (-1) ** k / (x + k) for k in range(5))
assert zero(sp.together(lap) - 24 / sp.prod([x + k for k in range(5)]))
Z2 = 1 + 24 / sp.prod([x + k for k in range(5)])
assert sp.limit(x * J(Z2), x, 0) == 1 and sp.limit(x**6 * J(Z2), x, sp.oo) == 120

# Three-point bound: a line misses three equally spaced values by >= |second difference|/4.
e = sp.symbols("e")
assert (e) - 2 * (-e) + (e) == 4 * e
# ---- Second round (2026-12-24) ----
# Two-port of linear lossless waves: |S|^2 is doubly stochastic, so t12 = t21 (no reciprocity used).
r1, r2 = sp.symbols("r1 r2")
sol = sp.solve([r1 + t12 - 1, r1 + t21 - 1, r2 + t21 - 1, r2 + t12 - 1], [r1, r2, t12], dict=True)
assert sol[0][t12] == t21
# The F01 channel countermodel conserves energy port by port but is not doubly stochastic.
g1, g2 = sp.Integer(1), sp.Integer(2)
f, b = tau / g1, tau / g2
assert (1 - f) * g1 * B + b * g2 * B == g1 * B          # outflow equals the channel's own J
assert (1 - f) + b != 1                                  # row sum is not 1

# E2 numbers: a=1/4, T'=8T, per N c0 T / w.
dj = 1 / av**2 - 8
assert (av * dj, dj, dj - av * dj) == (2, 8, 6) and sp.Rational(2, 6) > sp.Rational(1, 7)

# PRT: partial port exchange (0 < k <= 1) keeps the sign of the transferred action.
k, A, Bv, j1, j2 = sp.symbols("k A Bv j1 j2")
s2 = sp.solve([j2 - j1 - k * (Bv - j1), j1 - j2 - k * (A - j2)], [j1, j2], dict=True)[0]
assert zero((s2[j1] - s2[j2]) - k * (A - Bv) / (2 - k))

# Rubens-Kurlbaum Table II, step equal to Planck's: model 1 is not worse than Planck.
c2 = sp.Float("14387.77") / sp.Float("51.2")             # kelvin
m1f = J(1 + sp.exp(-x) / x)
def defl(expr, Tk):
    v = lambda t: sp.N(expr.subs(x, c2 / t), 30)
    return 132 * (v(Tk) - v(293)) / (v(1273) - v(293))
planck = 1 / (sp.exp(x) - 1)
for Tk, obs in ((85, -20.6), (1773, 196.8)):
    assert abs(defl(m1f, Tk) - obs) < abs(defl(planck, Tk) - obs)
print("PASS R243 review")
