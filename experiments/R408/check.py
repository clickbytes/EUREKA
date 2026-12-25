"""R408. Exact first-order comparison, signature -+++, time axis ct in m."""
from sympy import I, Matrix, Rational as R, cos, diff, pi, simplify, sin, sqrt, symbols, zeros

alpha, k, T, L, C, A, f = symbols("alpha k T L C A f", positive=True)
x, t, s = symbols("x t s", real=True)
j = symbols("j", integer=True, positive=True)
p_t, r_t, div_q, div_v, div_w = symbols("p_t r_t div_q div_v div_w")
current = -3*p_t+div_q+alpha*(r_t-div_q)
assert simplify(current.subs(r_t, -div_v).subs(div_v, div_w-div_q)
                +3*p_t-div_q+alpha*div_w) == 0
assert simplify((r_t-3*p_t).subs({r_t: div_q-div_w, p_t: (div_q-alpha*div_w)/3})
                -(alpha-1)*div_w) == 0

angle = k*t/sqrt(3)
w = Matrix([1, 0, 0])
longitudinal = Matrix([1, 0, 0])
transverse = Matrix([0, 1, 0])
assert longitudinal.dot(transverse) == 0
p = -I*alpha*sin(angle)/sqrt(3)
q = alpha*(1-cos(angle))
r = 3*p + I*alpha*k*t
assert simplify(3*diff(p,t)-I*k*(q-alpha)) == 0
assert simplify(diff(q,t)-I*k*p) == 0
assert simplify(diff(r,t)-I*k*q) == 0
assert simplify(3*abs(p)**2+(q-alpha)**2-alpha**2) == 0
assert simplify(r.series(t,0,4).removeO()-I*alpha*k**3*t**3/18) == 0
assert p.subs(t,0) == q.subs(t,0) == r.subs(t,0) == 0
assert p.subs(k,0) == q.subs(k,0) == r.subs(k,0) == 0

mode = j**(-s)*sin(k*x)
potential = -alpha*j**(-s)*cos(k*x)*(1-cos(angle))/k
rate = diff(potential,t)
gradient = diff(potential,x)
density_diff = 3*rate + alpha*t*diff(mode,x)
assert simplify(gradient-alpha*mode*(1-cos(angle))) == 0
assert simplify(diff(density_diff,t)-diff(gradient,x)) == 0
assert simplify(3*diff(rate,t)-diff(gradient-alpha*mode,x)) == 0
assert simplify(diff(potential,t,x)-diff(potential,x,t)) == 0
odd = symbols("n", integer=True, positive=True)
theta = (2*odd-1)*pi
assert sin(theta) == 0 and cos(theta) == -1
assert simplify((1-cos(angle)).subs(t, sqrt(3)*theta/k)) == 2
assert simplify(k*T).subs(k, j*pi*sqrt(3)/T) == j*pi*sqrt(3)
assert simplify(2*alpha*j/L).subs(alpha,1/j) == 2/L
assert simplify(alpha**2*j).subs(alpha,1/sqrt(j)) == 1
assert simplify(alpha**2*j).subs(alpha,1/j) == 1/j
assert (4*C*A**3*alpha/f).subs(alpha,0) == 0
assert density_diff.subs(alpha,1)-3*rate.subs(alpha,1) == t*diff(mode,x)
assert simplify((alpha*T*k).subs({alpha:1/j,k:pi*sqrt(3)/T})*j) == pi*sqrt(3)
print("PASS R408 F01-F05: forcing sign, shifted energy, modal bounds, density witness, dilute controls")
