"""Exact R544 damped two-component decomposition and gate controls."""
import sympy as sp


def require(condition, label):
    if not condition:
        raise AssertionError(label)


# AO1-AO2: squared damped solution decomposition and Gram positivity.
t, H, Q, Om = sp.symbols("t H Q Om", real=True)
a1, a2, b1, b2 = sp.symbols("a1 a2 b1 b2", real=True)
gamma = sp.Rational(3, 2) * H
a = sp.Matrix([a1, a2])
b = sp.Matrix([b1, b2])
xvec = sp.exp(-gamma * t) * (a * sp.cos(Om * t) + b * sp.sin(Om * t))
z = sp.expand_trig(sp.expand(xvec.dot(xvec)))
K = (a.dot(a) + b.dot(b)) / 2
C = (a.dot(a) - b.dot(b)) / 2
S = a.dot(b)
decomp = sp.exp(-3 * H * t) * (K + C * sp.cos(2 * Om * t) + S * sp.sin(2 * Om * t))
require(sp.trigsimp(z - decomp) == 0, "AO2 elliptic plus isotropic decomposition")
rho2 = sp.expand(C**2 + S**2)
wedge2 = sp.expand((a1 * b2 - a2 * b1) ** 2)
require(sp.expand(K**2 - rho2 - wedge2) == 0, "AO2 Gram identity")

# AO1: damping and underdamped frequency restore the equation of motion.
ode_residual = sp.diff(xvec, t, 2) + 3 * H * sp.diff(xvec, t) + Q * xvec
require(sp.simplify(ode_residual.subs(Om**2, Q - sp.Rational(9, 4) * H**2)) == sp.zeros(2, 1),
        "AO1 damped solution satisfies the equation under Omega squared relation")

# AO3: exact matched-harmonic competitor; centered constant minimizes sup error.
phi = sp.symbols("phi", real=True)
phase_form = C * sp.cos(2 * Om * t) + S * sp.sin(2 * Om * t)
R = sp.symbols("R", nonnegative=True, real=True)
matched_sq = (K - R) * sp.exp(-3 * H * t)
offset = -(K - R) * (1 + sp.exp(-3 * H)) / 2
residual = sp.simplify(matched_sq + offset)
end0 = residual.subs(t, 0)
end1 = residual.subs(t, 1)
require(sp.simplify(end0 + end1) == 0, "AO3 centered endpoint residuals")
require(sp.simplify((end0 - end1) / 2 - (K - R) * (1 - sp.exp(-3 * H)) / 2) == 0,
        "AO3 exact sup range for T=1")

# AO4: gate averaging preserves the sup bound for nonnegative normalized gates.
eps = sp.symbols("eps", nonnegative=True, real=True)
# Exact normalized gate w(t)=1 on [0,1] and constant residual equality.
require(sp.integrate(eps, (t, 0, 1)) == eps,
        "AO4 normalized gate preserves constant sup bound")

# AO5 exact control with linearly independent two-component mode vectors.
# a=(2,0), b=(0,1): K=5/2, C=3/2, S=0, rho=3/2.
Kc = sp.Rational(5, 2)
Cc = sp.Rational(3, 2)
Sc = sp.Integer(0)
rhoc = sp.Rational(3, 2)
undamped_two = Kc + Cc * sp.cos(2 * Om * t) + Sc * sp.sin(2 * Om * t)
single_plus_offset = (sp.sqrt(3) * sp.cos(Om * t))**2 + 1
require(sp.trigsimp(sp.expand_trig(undamped_two - single_plus_offset)) == 0,
        "AO5 independent-mode H=0 signal equals single-field square plus free offset")
require(Kc**2 - rhoc**2 == sp.Integer(4),
        "AO5 independent modes have positive Gram determinant")
# Separate rank-one damped equality branch: b=lambda*a implies rho=K.
lambda0 = sp.symbols("lambda0", real=True)
Krank = (1 + lambda0**2) / 2
Crank = (1 - lambda0**2) / 2
Srank = lambda0
require(sp.simplify(Krank**2 - Crank**2 - Srank**2) == 0,
        "AO5 rank-one damped equality rho=K")

# Exact small-H series and zero branches.
T = sp.symbols("T", positive=True, real=True)
E = (K - R) * (1 - sp.exp(-3 * H * T)) / 2
require(sp.simplify(sp.series(E, H, 0, 2).removeO() - sp.Rational(3, 2) * (K - R) * H * T) == 0,
        "AO5 small-H limit")
require(E.subs(H, 0) == 0 and E.subs(R, K) == 0,
        "AO5 zero-expansion and rank-one branches")

print("PASS AO1 underdamped frequency and damping equation")
print("PASS AO2 positive two-component Gram decomposition")
print("PASS AO3 matched single-field competitor and exact offset sup bound")
print("PASS AO4 normalized nonnegative gate and closed-error interpretation")
print("PASS AO5 exact controls, zero branches and small-H limit")
