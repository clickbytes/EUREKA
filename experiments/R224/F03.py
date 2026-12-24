"""R224/F03: Eotvos parameter of the two-origin mass, signs, and STO N2 arithmetic (no fit)."""
from sympy import N, Rational as R, diff, log, simplify, sqrt, symbols, exp, Function

U, aA, bA, aB, bB, sig, kap = symbols("U a_A b_A a_B b_B sigma kappa", real=True)
L = Function("Lambda", positive=True)(U)
d = Function("delta")(U)
mass = lambda a, b: L * (a + b * exp(d))
f = lambda a, b: b * exp(d) / (a + b * exp(d))
# a = g (1 - dlnA/dU)
acc = lambda a, b: 1 - diff(log(mass(a, b)), U)
for a, b in ((aA, bA), (aB, bB)):
    assert simplify(acc(a, b) - (1 - diff(L, U) / L - f(a, b) * diff(d, U))) == 0
fA, fB = symbols("f_A f_B")
x, y = 1 - sig - fA * kap, 1 - sig - fB * kap
eta = 2 * (x - y) / (x + y)
assert simplify(eta + (fA - fB) * kap / (1 - sig - kap * (fA + fB) / 2)) == 0
assert simplify(diff(eta, kap).subs({kap: 0, sig: 0}) + (fA - fB)) == 0
assert eta.subs(fB, fA) == 0 and eta.subs(kap, 0) == 0
assert simplify(diff(eta, kap).subs({kap: 0, sig: 0}) - (fA - fB)) != 0  # sign control

def charge(A, Z):
    """DD eqs. 73-75, F_A = 1, as restated in STO core_numbers.py"""
    A, Z = R(A), R(Z)
    qm = R(93, 1000) - R(36, 1000) / A ** R(1, 3) - R(20, 1000) * (A - 2 * Z) ** 2 / A**2 \
        - R(14, 100000) * Z * (Z - 1) / A ** R(4, 3)
    return qm + R(17, 10000) * (A - 2 * Z) / A + R(55, 100000) * Z / A


eta_max = R(15, 10**16) + 2 * sqrt(R(23, 10**16) ** 2 + R(15, 10**16) ** 2)
df = abs(charge(R("47.9"), 22) - charge(R("195.1"), 78))
bound = N(eta_max / df, 30)
assert R(69, 10**16) < N(eta_max, 30) < R(71, 10**16)
assert R(27, 10**4) < N(df, 30) < R(29, 10**4)
assert R(24, 10**13) < bound < R(26, 10**13)
# clock: dln(mu)/dU = -(c^2/mu) dmu/dPhi = (f_p - 1) kappa
slope = R(48, 1000) - 1
k0, k1 = R(-7, 10**8) / slope, R(45, 10**8) / abs(slope)
assert R(9, 10**7) < abs(k0) + 2 * k1 < R(11, 10**7)
# Rb isotopes
drb = abs(charge(85, 37) - charge(87, 37))
erb = R(16, 10**13) + 2 * sqrt(R(18, 10**13) ** 2 + R(34, 10**13) ** 2)
assert R(18, 10**7) < N(erb / drb, 30) < R(22, 10**7)
print("PASS F03")
