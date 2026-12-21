"""Exact controls for R158."""
import sympy as s
r, M, J, S, b, Q, c, v = s.symbols('r M J S b Q c v', positive=True)
beta2 = 1-r**2
K = (1/r-1)*M + J*beta2/2 + beta2*S/r
pv = beta2*((M+S)/r+J)
def zero(expr):
    assert s.factor(expr)==0
zero(pv-(1+r)*K-beta2*(J*(1-r)/2-S))
W = s.cancel(K/(1/r-1))
zero(W-M-S*(1+r)-J*r*(1+r)/2)
x,y,z=s.symbols('x y z')
def slope(a,d):
    return (W.subs(r,d)-W.subs(r,a))/(d-a)
zero(2*(slope(y,z)-slope(x,y))/(z-x)-J)
heat=Q*(b+(1-b)/r)
impulse_work=Q*beta2*(1-b)/r
zero(heat-impulse_work-Q*(b+(1-b)*r))
zero(heat*(heat-impulse_work)-Q**2*(1+b*(1-b)*(r+1/r-2)))
zero((x-y)**2/(x*y)-(x/y+y/x-2))
zero(s.integrate(s.Rational(1,2)+y*(x/Q-s.Rational(1,2)),(x,0,Q))-Q/2)
print('PASS work residual, stress separation, quadratic recovery, heat product and share alias')
g=s.symbols('g',positive=True)
zero(1+r-g-r/g-(1-g)*(g-r)/g)
X=b+(1-b)*r
Y=b+(1-b)/r
zero(1+r-X-r*Y)
zero(Y-X-(1-b)*beta2/r)
# Exact three speeds with independent nonzero stress and inertia scales.
samples = [s.Rational(3,5),s.Rational(4,5),s.Rational(12,13)]
def work_ratio(t):
    return W.subs({r:t,M:10,J:2,S:3})
estimate = sum(2*work_ratio(t)/s.prod(t-u for u in samples if u!=t) for t in samples)
assert estimate==2
print('PASS one-speed chord, binary alias and three-work recovery')
t,k=s.symbols('t k',positive=True)
den=k+(1-k)*t**2
phi=t/s.sqrt(den)
zero(s.diff(phi,t,2)-3*k*(k-1)*t/den**s.Rational(5,2))
# beta1=3/5 and beta2=4/5, constant a=1/2 lies strictly below chord.
def fraction(beta):
    return (1/s.sqrt(1-beta**2/2)-1)/(1/s.sqrt(1-beta**2)-1)
assert fraction(s.Rational(4,5)) < fraction(s.Rational(3,5))
print('PASS two-energy strict convexity and interior witness')
