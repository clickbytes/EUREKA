"""F03: corrections to the step. Exact checks."""
from sympy import symbols, sinh, cosh, pi, simplify, diff, sqrt, I, expand, exp, Rational, solve, integrate

x, d, lam, B0, R, n, hb, q, M, Om, F0 = symbols('x d lambda B0 R n hbar q M Omega F0', positive=True)
B = B0*sinh((d - x)/lam)/sinh(d/lam)
assert simplify(diff(B, x, 2) - B/lam**2) == 0
assert B.subs(x, d) == 0 and simplify(B.subs(x, 0) - B0) == 0
flux_x = F0 + 2*pi*R*integrate(B, (x, 0, x))
fluxoid = flux_x - 2*pi*R*lam**2*diff(B, x)
assert simplify(diff(fluxoid, x).rewrite(exp)) == 0
# mid-wall departure from the fluxoid value
dev = (2*pi*R*lam**2*diff(B, x)).subs(x, d/2)
target = -pi*R*lam*B0/sinh(d/(2*lam))
assert simplify((dev - target).rewrite(exp)) == 0
assert simplify((2*pi*R*lam**2*diff(B, x)).subs(x, d/2)) != 0       # never exactly zero
# rotation
S = pi*R**2
h = 2*pi*hb
F = symbols('F')
sol = solve(h*n - q*F - M*(Om*R)*2*pi*R, F)[0]
assert simplify(sol - (n*h/q - 2*M*Om*S/q)) == 0
assert simplify(sol.subs(Om, 0) - n*h/q) == 0
# London field for q=-2e, M=2m
e, me = symbols('e m', positive=True)
assert simplify((-2*M*Om/q).subs({M: 2*me, q: -2*e}) - 2*me*Om/e) == 0
# poles of g: Im sqrt(mu + i Delta)
mu, D = symbols('mu Delta', positive=True)
y0 = sqrt((sqrt(mu**2 + D**2) - mu)/2)
x0 = D/(2*y0)
assert simplify(expand((x0 + I*y0)**2) - (mu + I*D)) == 0
u = x0 + I*y0
assert simplify(expand((u**2 - mu)**2 + D**2)) == 0
# Poisson parity factor
assert all(1 - (-1)**m == (2 if m % 2 else 0) for m in range(-7, 8))
print('F03 PASS')
