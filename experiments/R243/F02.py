"""R243 F02 exact checks."""
import sympy as sp

a, w, T, Tp, N, dJ, th, c, s = sp.symbols("a omega T Tp N dJ theta c s", positive=True)

# Cycle: energy balance and the Clausius sum.
Q, Qp = N * a * w * dJ, N * w * dJ
assert sp.expand((Q - Qp) - N * (a - 1) * w * dJ) == 0
assert sp.simplify(Q / T - Qp / Tp - N * w * dJ * (a / T - 1 / Tp)) == 0
assert sp.simplify((a / T - 1 / Tp).subs(Tp, T / a)) == 0

# Exactness condition: u' = (D+1) u/T.
V = sp.symbols("V", positive=True)
for D in range(1, 7):
    u = sp.Function("u")(T)
    lhs = sp.diff(V * u.diff(T) / T, V)
    rhs = sp.diff((1 + sp.Rational(1, D)) * u / T, T)
    sol = sp.solve(sp.Eq(lhs, rhs), u.diff(T))[0]
    assert sp.simplify(sol - (D + 1) * u / T) == 0

# Dimensional analysis: (M, L, Time) of theta, omega, c against u.
M = sp.Matrix([[1, 0, 0], [2, 0, 1], [-2, -1, -1]])
for D in range(1, 6):
    target = sp.Matrix([1, 2 - D, -1])  # J s m^-D
    assert M.LUsolve(target) == sp.Matrix([1, D - 1, -D])
    assert M.det() != 0  # unique product: Rayleigh-Jeans

# Frequency-dependent step: pressure and temperature exponent (s > -1).
x, k = sp.symbols("x k", positive=True)
for D in (1, 2, 3):
    for sv in (sp.Integer(1), sp.Rational(1, 2)):
        # omega = x**(1/(1+s)) T**(1/(1+s)); integrand omega^(D+s) d omega
        p = 1 / (1 + sv)
        om = (x * T) ** p
        power = sp.simplify(om ** (D + sv) * sp.diff(om, x))
        expo = sp.simplify(T * sp.diff(power, T) / power)
        assert expo == (D + 1 + sv) / (1 + sv)
        assert expo != D + 1  # negative control
        # thermodynamics with p = (1+s)u/D reproduces the exponent
        r = (1 + sv) / D
        assert sp.simplify((1 + r) / r - expo) == 0

# u = T^(D-1) h(omega/T^2) keeps the total but is not Wien's form.
h = lambda y: sp.exp(-y)
for D in (2, 3):
    tot = sp.integrate(T ** (D - 1) * h(w / T**2), (w, 0, sp.oo))
    assert sp.simplify(tot - T ** (D + 1)) == 0
    g1 = (T ** (D - 1) * h(w / T**2) / w**D).subs({w: 2, T: 2})
    g2 = (T ** (D - 1) * h(w / T**2) / w**D).subs({w: 3, T: 3})
    assert sp.simplify(g1 - g2) != 0

# Massive waves: mode density is not a pure power.
mu = sp.symbols("mu", positive=True)
dens = w * (w**2 - mu**2) ** sp.Rational(1, 2)  # D = 3
assert sp.simplify(sp.diff(w * sp.diff(dens, w) / dens, w)) != 0
# review E2: J = c0 T / w^2 violates the Clausius sum with two baths, never with one
J2 = lambda om, temp: temp / om**2
work = (a - 1) * w * (J2(a * w, T) - J2(w, T))
assert sp.simplify(work + T * (a - 1) ** 2 * (a + 1) / (a**2 * w)) == 0
dj = J2(w / 4, 1) - J2(w, 8)
hot, cold = w * dj, (w / 4) * dj
assert sp.simplify(cold / (hot - cold)) == sp.Rational(1, 3) > sp.Rational(1, 7)
# review G2: cycle between any two frequencies
w1, w2, Tq = sp.symbols("w1 w2 Tq", positive=True)
assert sp.solve(sp.Eq(w1 / T - w2 / Tq, 0), Tq) == [T * w2 / w1]
# second review H2: u depending on volume keeps p = u/D and the second law
for D in (1, 2, 3):
    y = T * V ** sp.Rational(1, D)
    A = V ** sp.Rational(-1, D) * (-(y ** (D + 1)) / D - y ** (D + 2) / (D + 1))
    U = sp.simplify(A - T * A.diff(T))
    assert sp.simplify(-A.diff(V) - U / (D * V)) == 0
    assert sp.simplify(U - V ** sp.Rational(-1, D) * (y ** (D + 1) + y ** (D + 2))) == 0
    assert sp.simplify((U / V).diff(V)) != 0
print("ok F02")
