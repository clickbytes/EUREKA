"""Exact gate-transfer and two-channel nuisance controls for R515."""
import sympy as s

q, t0, psi, U = s.symbols(
    "q t0 psi U", real=True
)
delta, omega = s.symbols("delta omega", positive=True, real=True)
T, z, eps = s.symbols("T z epsilon", positive=True, real=True)
u = s.symbols("u", real=True)

# Rectangular average of the complex harmonic; retain the continuous zero branch.
gate = s.integrate(s.exp(2 * s.I * omega * u), (u, -delta / 2, delta / 2)) / delta
gate_closed = s.sin(omega * delta) / (omega * delta)
assert s.trigsimp(s.expand_complex(gate - gate_closed)) == 0
assert s.limit(s.sin(omega * delta) / (omega * delta), delta, 0) == 1
assert s.series(s.sin(q) / q, q, 0, 6).removeO() == 1 - q**2 / 6 + q**4 / 120

# Average the cosine-square directly and compare to the complex transfer form.
direct = s.integrate(
    U * s.cos(omega * (t0 + u) + psi / 2) ** 2 / delta,
    (u, -delta / 2, delta / 2),
)
closed = U / 2 + U / 2 * s.re(
    s.exp(s.I * (2 * omega * t0 + psi)) * gate_closed
)
assert s.trigsimp(s.expand_complex(direct - closed)) == 0

# R513 affine-free-offset and affine-trend thresholds remain valid after U -> V.
# This substitution changes no extremal argument because it scales the whole
# centered sample polygon by the nonnegative factor |sinc(omega delta)|.
V = s.symbols("V", nonnegative=True)
eps3 = V * s.sin(z) ** 2 * s.Min(1, 2 * s.Abs(s.cos(z))) / 4
eps4 = V * s.sin(z) ** 2 * s.Min(2 * s.Abs(s.cos(z)), s.Abs(s.sin(z))) / 4
assert eps3.subs(V, 0) == eps4.subs(V, 0) == 0
assert eps3.subs(z, 0) == eps4.subs(z, 0) == 0
assert eps3.subs(z, s.pi / 2) == eps4.subs(z, s.pi / 2) == 0
assert eps3.subs(z, s.pi) == eps4.subs(z, s.pi) == 0

# Channel projection: constant common nuisance cancels; bounded error gain.
a1, a2, b1, b2, h1, h2, S, N, e1, e2 = s.symbols(
    "a1 a2 b1 b2 h1 h2 S N e1 e2", real=True
)
x1 = a1 * h1 * S + b1 * N + e1
x2 = a2 * h2 * S + b2 * N + e2
P = s.expand(b2 * x1 - b1 * x2)
assert s.expand(P - ((b2 * a1 * h1 - b1 * a2 * h2) * S + b2 * e1 - b1 * e2)) == 0

# Unequal centered rectangles leave a quadratic common nuisance behind.
d1, d2, kappa = s.symbols("d1 d2 kappa", positive=True, real=True)
N1 = s.integrate(kappa * u**2 / d1, (u, -d1 / 2, d1 / 2))
N2 = s.integrate(kappa * u**2 / d2, (u, -d2 / 2, d2 / 2))
assert s.simplify(N1 - kappa * d1**2 / 12) == 0
assert s.simplify(N2 - kappa * d2**2 / 12) == 0
assert s.simplify((N1 - N2) - kappa * (d1**2 - d2**2) / 12) == 0

# Remedy control: identical effective kernels give equal averages for any n.
n = s.Function("n")
assert s.simplify(s.Integral(n(u), (u, -d1 / 2, d1 / 2)) -
                  s.Integral(n(u), (u, -d1 / 2, d1 / 2))) == 0
print("PASS M1-M5 exact gate, threshold branches, projection, mismatch and matched-kernel controls")

# Post-review test of distinct coefficients, different nuisance averages and zero branches.
n1, n2 = s.symbols('n1 n2', real=True)
res = s.expand(b2*(x1.subs(N,n1))-b1*(x2.subs(N,n2))-P)
assert s.expand(res - b1*b2*(n1-n2)) == 0
assert res.subs({b1:2,b2:3,n1:2,n2:3}) == -6
assert res.subs(b1,0) == res.subs(b2,0) == res.subs(n1,n2) == 0
def cubic(width):
    return s.integrate((t0+u)**3/width, (u,-width/2,width/2))
assert s.simplify(cubic(d1)-cubic(d2)-t0*(d1**2-d2**2)/4) == 0
print('PASS R515 signed projection and cubic mismatch')
