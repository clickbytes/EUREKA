"""R236/F05 verdict table: set logic of the proved rows."""
D = set(range(1, 30))
bounded = {1, 2, 3}                       # strong coupling excluded in D=4
circle = {2, 3}
escape = {d for d in D if d >= 3}
atom = {3}
sharp = {d for d in D if d >= 3 and d % 2}
shape = {1, 3}
waves = {d for d in D if d >= 2 and (d+1)*(d-2) > 0}
unique = {d for d in D if d <= 3}
two = {d for d in D if (d+1)*(d-2) == 4}

assert circle & escape == {3}
assert sharp & shape == {3}
assert waves & unique == {3} and two == {3} and atom == {3}
for pair in (circle & sharp, circle & waves, bounded & sharp):
    assert pair == {3}
# negative controls: single arguments that do not select 3
for single in (bounded, circle, escape, sharp, shape, waves, unique):
    assert single != {3}
assert bounded & circle != {3} and escape & sharp != {3} and escape & waves != {3}
print("PASS R236 F05")

# pair of law-type premises
from sympy import (Function, Rational, besselk, diff, integrate, oo, pi, simplify, sqrt,
                   symbols, tanh, N)

r, s, kap, A, Z, P, M, kappa, al, rho, p, om = symbols("r s kappa A Z P M k alpha rho p omega", positive=True)
# upper bound: s A + kappa - Z s^(D-2) P -> -oo for D >= 4
for D in range(4, 10):
    assert (s*A + kap - Z*s**(D-2)*P).limit(s, oo) == -oo
assert (s*A - Z*s*P).subs({A: 2, Z: 1, P: 1}) > 0          # D=3: weak charge, no collapse
# trace-reversed Einstein, static: R00 = k (T00 - eta00 T/(n-2))
n = symbols("n")
T = -rho + (n-1)*p
R00 = rho - (-1)*T/(n-2)
assert simplify(R00.subs(p, 0) - rho*(n-3)/(n-2)) == 0
assert simplify(R00.subs(n, 3) - 2*p) == 0                   # density drops out in 2+1
# R + alpha R^2 in 2+1: Phi = -(k M/4 pi) K0(m r)
m = 1/sqrt(8*al)
R = kappa*M*m**2*besselk(0, m*r)/pi
Phi = -kappa*M*besselk(0, m*r)/(4*pi)
lap = lambda f: diff(f, r, 2) + diff(f, r)/r
for at in (Rational(1, 2), 2, 5):
    vals = {kappa: 1, M: 1, al: 1, r: at}
    assert abs(N((lap(R) - m**2*R).subs(vals), 30)) < 1e-20
    assert abs(N((lap(Phi) + R/4).subs(vals), 30)) < 1e-20
    assert N(diff(Phi, r).subs(vals)) > 0                    # attraction
total_R = kappa*M*m**2/pi*2*pi/m**2                          # integral of K0 over the plane is 2 pi/m^2
assert simplify(kappa*M/2 - total_R/4) == 0                  # no net flux at infinity
# Brans-Dicke in 2+1
coeff = 1 - (om+1)/(om+2)
assert simplify(coeff - 1/(om+2)) == 0
# electric flux |g|^2 g in D=5: potential r^(-1/3)
g = r**Rational(-4, 3)
assert simplify(diff(r**4*g**3, r)) == 0
# R = k T in 1+1: R = -2 Phi'', dust T = -rho
x, k_, Mm = symbols("x k M", positive=True)
Phi1 = k_*Mm*x/4                      # x > 0 branch of k M |x| / 4
assert diff(Phi1, x, 2) == 0 and diff(Phi1, x) > 0
assert simplify(2*diff(Phi1, x) - k_*Mm/2) == 0   # jump of Phi' equals the integral of k rho / 2
print("PASS R236 F05 pair theorem")
