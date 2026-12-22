"""Exact interval-speed and wrong-normalization controls for R168 arm 5."""
import sympy as s
from sympy import Rational as Q

p0, q0, d = Q(4,5), Q(12,13), Q(1,1000)
pmin, pmax, qmin, qmax = p0-d, p0+d, q0-d, q0+d
assert 0 < pmin < pmax < qmin < qmax < 1

def r(b):
    return s.sqrt(1-b**2)

def F(b):
    return (1-b**2/2)/r(b)

W, J = s.symbols('W J', positive=True)
# R162 common-history support for C=A(q)-A(p), maximized over the
# independent speed intervals: decrease p and increase q.
split_factor = (qmax-pmin)*(1+pmin/2)
split_bound = W*split_factor/2  # T=2R/c, tau_w <= WR/c
candidate_min = J*(F(qmin)-F(pmax))
assert s.N(candidate_min.subs({J:Q(3,10)})) > s.N(split_bound.subs({W:1}))

# Correct normalization uses true r. Bound the observed setting uncertainty
# by monotonicity of F on (0,1): F'(b)=b^3/[2(1-b^2)^(3/2)] > 0.
assert s.simplify(s.diff(F(s.Symbol('b', positive=True)), s.Symbol('b', positive=True))) == s.Symbol('b', positive=True)**3/(2*(1-s.Symbol('b', positive=True)**2)**s.Rational(3,2))

# Wrong divisor r_nom on a raw true-speed Y=r_true A makes a multiplicative
# scale error. Compute exact one-sided worst deviations of r on each interval.
rp, rq = r(p0), r(q0)
drp = max(abs(r(pmin)-rp), abs(r(pmax)-rp))
drq = max(abs(r(qmin)-rq), abs(r(qmax)-rq))
assert drp > 0 and drq > 0
wrong_divisor_radius = W*((1+pmax/4)*drp/rp + (1+qmax/4)*drq/rq)
raw_numerator_radius = W*(d/(r(pmax)*rp) + d/(r(qmax)*rq))

# Negative control: constant A=U at both speeds gives zero true contrast,
# but nominal normalization of raw Y produces a nonzero contrast.
U = Q(1,2)
ptrue, qtrue = pmax, qmin
wrong_control = U*(r(qtrue)/rq-r(ptrue)/rp)
assert wrong_control != 0

# Print numerical controls for review; no grid or fitting.
print('split upper / W:', s.N(split_factor/2, 12))
print('candidate lower (J=0.3 W, W=1):', s.N(candidate_min.subs({J:Q(3,10),W:1}), 12))
print('wrong-normalized constant-A control (J):', s.N(wrong_control, 12))
print('r deviations:', s.N(drp,10), s.N(drq,10))
print('contrast error bound, wrong divisor only / W:', s.N(wrong_divisor_radius.subs(W,1),12))
print('extra bound if nominal beta also forms numerator / W:', s.N(raw_numerator_radius.subs(W,1),12))

# One nominal tilt in numerator and denominator. No independent copies of its error.
x,y=s.symbols('x y',real=True)
assert s.expand((1-x*y)**2-(1-x*x)*(1-y*y)-(x-y)**2)==0
hp,hq=Q(28,10000),Q(69,10000)
assert d/(r(pmax)*rp)<hp and d/(r(qmax)*rq)<hq
assert Q(1,5)+Q(3,10)*F(qmax)<1
assert Q(3,10)*qmax**3/(2*r(qmax))<Q(1,2)
assert (hp+hq+hp**2+hq**2)/2<Q(49,10000)
assert Q(3,10)*(F(qmin)-F(pmax))-split_factor/2>Q(177,10000)
margin=Q(177,10000)-2*Q(49,10000)-Q(4,1000)-Q(1,300)
assert margin==Q(17,30000)>0
print("PASS shared raw-speed and midpoint budgets, N=300, gap >",margin,"times W")
