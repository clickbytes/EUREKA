"""R224/F04: active mass, countermodels, pressure and self-energy bookkeeping."""
from sympy import Matrix, Rational as R, diff, integrate, pi, simplify, solve, symbols, Function, log

a1, a2, p1, p2, W, m1, m2 = symbols("a1 a2 p1 p2 W m1 m2", positive=True)
F2, F1 = -a1 * p2 * W, a2 * p1 * W
assert solve(F1 + F2, a1) == [a2 * p1 / p2]
assert (F1 + F2).subs({a1: 2, a2: 1, p1: 1, p2: 1, W: 1}) != 0       # self-acceleration
assert (F1 + F2).subs({a1: 3 * p1, a2: 3 * p2}) == 0
# momentum conserved, free fall not universal
lam1, lam2 = symbols("l1 l2", positive=True)
assert (F1 + F2).subs({a1: lam1 * m1, p1: lam1 * m1, a2: lam2 * m2, p2: lam2 * m2}).expand() == 0
assert simplify(lam1 * m1 / m1 - lam2 * m2 / m2) != 0
# universal free fall (F on X = m_X g_Y) plus the third law factorizes the force
m3, g1, g2, g3 = symbols("m3 g1 g2 g3", positive=True)
sol = solve([m1 * g2 - m2 * g1, m1 * g3 - m3 * g1], [g2, g3], dict=True)[0]
assert simplify(sol[g2] / m2 - g1 / m1) == 0 and simplify(sol[g3] / m3 - g1 / m1) == 0
# symmetric but not factorized coupling matrix
x, y = symbols("alpha1 alpha2", real=True)
G = Matrix([[1 + x * x, 1 + x * y], [1 + x * y, 1 + y * y]])
assert G == G.T and simplify(G.det() - (x - y) ** 2) == 0
assert simplify(G[0, 1] / G[1, 0]) == 1                  # reference-body ratio m_a/m_p is universal
assert simplify(G[0, 0] - G[0, 1]) != 0                   # but each mass depends on the reference
# uniform sphere: virial, potential integral, Tolman sum
r, Rs, rho, Gn, c, u = symbols("r R rho G c u", positive=True)
P = R(2, 3) * pi * Gn * rho**2 * (Rs**2 - r**2)
M = R(4, 3) * pi * rho * Rs**3
Phi = -Gn * M * (3 * Rs**2 - r**2) / (2 * Rs**3)
vol = lambda f: integrate(f * 4 * pi * r**2, (r, 0, Rs))
Wg = -R(3, 5) * Gn * M**2 / Rs
assert simplify(vol(3 * P) + Wg) == 0
assert simplify(vol(rho * Phi) - 2 * Wg) == 0
tolman = vol(rho * c**2 + u) + vol(rho * Phi) + vol(3 * P)          # first order
assert simplify(tolman - (M * c**2 + vol(u) + Wg)) == 0
assert simplify(tolman - vol(3 * P) - (M * c**2 + vol(u) + Wg)) != 0  # pressure dropped
# self-gravity through F01: A = A0 + W0 G(Phi)/G0
ph, A0, W0 = symbols("Phi A0 W0")
g = Function("G", positive=True)(ph)
G0 = symbols("G0", positive=True)
s = c**2 * diff(log(A0 + W0 * g / G0), ph)
assert simplify(s - c**2 * (W0 * g / G0) / (A0 + W0 * g / G0) * diff(log(g), ph)) == 0
print("PASS F04")
