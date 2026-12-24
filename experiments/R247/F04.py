"""R247/F04: exact checks of the three exits."""
from sympy import (Matrix, Rational as R, apart, cosh, diff, exp, integrate, oo, pi,
                   series, simplify, sinh, solve, symbols, tanh, zeros)

k, kap, T1, T2, t = symbols("k kappa T1 T2 t", positive=True)
a = k + kap
A = Matrix([[a, -kap], [-kap, a]])
s11, s12, s22 = symbols("s11 s12 s22")
Sig = Matrix([[s11, s12], [s12, s22]])
sol = solve(list(A * Sig + Sig * A - 2 * Matrix.diag(T1, T2)), [s11, s12, s22], dict=True)[0]
Sig = Sig.subs(sol)
q = simplify((A * Sig)[0, 1])
assert simplify(q - kap * (T1 - T2) / (2 * a)) == 0
assert simplify(A * Sig - Matrix([[T1, q], [-q, T2]])) == zeros(2, 2)
e11 = (exp(-k * t) + exp(-(k + 2 * kap) * t)) / 2
e12 = (exp(-k * t) - exp(-(k + 2 * kap) * t)) / 2
prop = Matrix([[e11, e12], [e12, e11]])
assert simplify(diff(prop, t) + A * prop) == zeros(2, 2) and prop.subs(t, 0) == Matrix.eye(2)
minus_dC = (prop * A * Sig)[0, 0]
assert simplify((minus_dC - (T1 * e11 - q * e12))) == 0
assert simplify((e12 / e11 - tanh(kap * t)).rewrite(exp)) == 0
u = Matrix([1, 1])
assert simplify((u.T * prop * A * Sig * u)[0] / (u.T * prop * u)[0] - (T1 + T2) / 2) == 0
# heat from bath 1 and the Harada-Sasa combination at equal times
Q1 = a * T1 - (A * Sig * A)[0, 0]
assert simplify(Q1 - kap * q) == 0
Cv_reg0 = diff(T1 * e11 - q * e12, t).subs(t, 0)
chi_reg0 = diff(e11, t).subs(t, 0)
assert simplify((Cv_reg0 - T1 * chi_reg0) + Q1) == 0

# active particle
g, gam, tau, T, K, w = symbols("g gamma tau T K w", positive=True)
S_th = 2 * gam * T / (K**2 + gam**2 * w**2)
S_a = 2 * g / ((1 + w**2 * tau**2) * (K**2 + gam**2 * w**2))
chi2 = gam * w / (K**2 + gam**2 * w**2)
Teff = simplify(w * (S_th + S_a) / (2 * chi2))
assert simplify(Teff - T - g / gam / (1 + w**2 * tau**2)) == 0

def full(expr, vals):
    return integrate(apart(expr.subs(vals), w), (w, -oo, oo)) / (2 * pi)

for vals in ({g: 1, gam: 1, tau: 2, K: 3}, {g: 5, gam: 2, tau: 1, K: 7}):
    va = vals[g] / R(vals[K] * (vals[gam] + vals[K] * vals[tau]))
    assert simplify(full(S_a, vals) - va) == 0
    J = vals[gam] * full(w**2 * S_a, vals)
    assert simplify(J - vals[g] / R(vals[tau] * (vals[gam] + vals[K] * vals[tau]))) == 0
# trap temperature and free-particle dc temperature differ
assert simplify(g / (gam + K * tau) - g / gam) != 0

# driven ring with two alternating barriers
f, w1, w2, lam, z = symbols("f w1 w2 lam z", positive=True)
ap, bm = w1 * exp(f / 2), w1 * exp(-f / 2)
cp, dm = w2 * exp(f / 2), w2 * exp(-f / 2)
rA, rB = ap + dm, bm + cp
Mz = Matrix([[-rA - lam, bm / z + cp * z], [ap * z + dm / z, -rB - lam]])
P = lam**2 + (rA + rB) * lam - (ap * cp * (z**2 - 1) + bm * dm * (z**-2 - 1))
assert simplify(Mz.det() - P) == 0
Rr = rA + rB
v = 2 * (ap * cp - bm * dm) / Rr
D = (2 * (ap * cp + bm * dm) - v**2) / Rr
# v, D from implicit differentiation of P(lam(s), e^s) = 0
s = symbols("s")
lam2 = v * s + D * s**2
res = series(P.subs(z, exp(s)).subs(lam, lam2), s, 0, 3).removeO()
assert simplify(res) == 0
assert simplify(v - 4 * w1 * w2 * sinh(f / 2).rewrite(exp) / (w1 + w2)) == 0
h = w1 * w2 / (w1 + w2) ** 2
ratio = (1 + (2 - 4 * h) * sinh(f / 2)**2) / cosh(f / 2)**2
assert simplify((D / diff(v, f) - ratio).rewrite(exp)) == 0
assert simplify(ratio.subs(w2, w1).rewrite(exp) - 1) == 0      # uniform ring
assert ratio.subs(f, 0) == 1
assert abs((ratio.subs({w1: 1, w2: 3, f: 2}) - 1).evalf()) > 0.1
# secant mobility of the uniform ring differs at finite drive
assert abs((v.subs({w1: 1, w2: 1, f: 2}) / 2 - diff(v, f).subs({w1: 1, w2: 1, f: 0})).evalf()) > 0.1
print("PASS F04")
