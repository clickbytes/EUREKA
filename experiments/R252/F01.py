"""F01: flux steps and the countermodels. Exact symbolic checks."""
from sympy import symbols, pi, solve, Rational, simplify, integer_nthroot, diff, Symbol, cos, sin, integrate

h, hb, q, R, A, n, k0, a, al, lam, d, Bin, Bex, rho, sig = symbols(
    'h hbar q R A n k0 a alpha lambda d Bin Bex rho sigma', positive=True)
h = 2*pi*hb
Phi = 2*pi*R*A                      # uniform tangential potential on the loop


def k(m, twist=0):
    return (m + twist/(2*pi))/R - q*A/hb


# base result
s = solve(k(n), A)[0]
assert simplify(Phi.subs(A, s) - n*h/q) == 0
# twisted boundary condition (SGV dropped)
s = solve(k(n, al), A)[0]
assert simplify(Phi.subs(A, s) - (n + al/(2*pi))*h/q) == 0
# built-in gradient (CZK dropped) and double well
s = solve(k(n) - k0, A)[0]
assert simplify(Phi.subs(A, s) - (n - k0*R)*h/q) == 0
x = Symbol('x')
roots = solve(diff((x**2 - a**2)**2, x), x)
assert set(roots) == {0, a, -a}
# gauge dropped: material dependent step
J = q*rho/hb*(n/R - q*A/hb) - sig*A
s = solve(J, A)[0]
g = q/hb + sig*hb/(q*rho)
assert simplify(Phi.subs(A, s) - 2*pi*n/g) == 0
# thin wall (CFL dropped)
F = symbols('F')
Fex = pi*R**2*Bex
Bi = F/(pi*R**2)
J = (Bi - Bex)/d                     # times 1/mu0
fl = F + lam**2*2*pi*R*J - n*h/q
sol = solve(fl, F)[0]
beta = 2*lam**2/(R*d)
assert simplify(sol - (n*h/q + beta*Fex)/(1 + beta)) == 0
assert simplify(diff(sol, Bex)) != 0       # flux follows the outer field
# negative control: the wrong step must fail
assert simplify(Phi.subs(A, solve(k(n), A)[0]) - n*h/(2*q)) != 0
# open segment (NZR dropped): arc phase gradient matches any potential
phi, A0 = symbols('phi A0')
theta = q*R*A0*phi/hb
assert simplify(diff(theta, phi)/R - q*A0/hb) == 0
# the three current-law premises are independent
k_, a_, s_ = symbols('k a_ s')
dw = diff((k_**2 - a_**2)**2, k_)
assert dw.subs(k_, 0) == 0 and set(solve(dw, k_)) == {0, a_, -a_}          # NBO holds, ONZ fails
g_, At = symbols('gradtheta At')
Jg = q*rho/hb*(g_ - q*At/hb) - sig*At
assert len(solve(Jg, g_)) == 1 and solve(Jg.subs(At, 0), g_) == [0]     # ONZ, NBO hold
chi = symbols('dchi')
assert simplify(Jg.subs({g_: g_ + q*chi/hb, At: At + chi}, simultaneous=True) - Jg) != 0   # GCV fails
Jk = rho*(g_ - q*At/hb - k0)
assert simplify(Jk.subs({g_: g_ + q*chi/hb, At: At + chi}, simultaneous=True) - Jk) == 0
assert solve(Jk.subs(At, 0), g_) == [k0]                                  # NBO fails
print('F01 PASS')
