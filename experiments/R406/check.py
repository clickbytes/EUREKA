"""R406 first variations and exact linearized witnesses along x, units c=1."""
from sympy import cos, diff, simplify, sin, sqrt, symbols

epsilon, P, Q, R, V, alpha = symbols("epsilon P Q R V alpha", real=True)
# Normalize H by A and both field-current components by 4 C A^3.
H = sqrt((1+epsilon*P)**2 - epsilon**2*Q**2)
n0 = (1+epsilon*P)/H
nx = -epsilon*Q/H
density = 1+epsilon*R
weight = H**3-alpha*density


def first(expr):
    return simplify(diff(expr, epsilon).subs(epsilon, 0))


assert first(H) == P and first(n0) == 0 and first(nx) == -Q
assert first(weight*n0) == 3*P-alpha*R
assert first(weight*nx) == -(1-alpha)*Q
assert first(density*sqrt(1+epsilon**2*V**2)) == R
assert first(density*epsilon*V) == V
assert first(H/sqrt(1+epsilon**2*V**2)) == P

x, t, k, length = symbols("x t k length", real=True)


def check_mode(potential, flow, relative_density):
    p = diff(potential, t)
    q = diff(potential, x)
    w = flow+q
    r = relative_density
    assert simplify(3*diff(p,t)-alpha*diff(r,t)-(1-alpha)*diff(q,x)) == 0
    assert simplify(diff(r,t)+diff(flow,x)) == 0
    assert simplify(diff(flow,t)+diff(p,x)) == 0
    assert simplify(diff(w,t)) == 0
    assert simplify(3*diff(p,t)-diff(q-alpha*w,x)) == 0
    assert simplify(diff(r-3*p,t)-(alpha-1)*diff(w,x)) == 0
    assert simplify(3*diff(p,t,2)-diff(p,x,2)) == 0


wave = length*cos(k*x-k*t/sqrt(3))
check_mode(wave, -diff(wave,x), 3*diff(wave,t))
chi = length*sin(k*x)
check_mode(alpha*chi, (1-alpha)*diff(chi,x), (alpha-1)*t*diff(chi,x,2))
check_mode(t*P, V, R)
print("PASS R406 source sign, normalized velocities, acoustic, stationary and uniform controls")
