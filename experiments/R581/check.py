"""Exact finite S2 controls on the positive fractional branch."""
from fractions import Fraction as Q

import sympy as sp


p, q, s, u, z = sp.symbols("p q s u z", nonnegative=True)
d = p - q
ratio = (1 + p*s)/(1 + q*s)
fp = p*(1+s)/(1+p*s)
fq = q*(1+s)/(1+q*s)
assert sp.cancel((1+s)*ratio.diff(s)/ratio - (fp-fq)) == 0
assert sp.cancel(ratio.diff(s) - d/(1+q*s)**2) == 0
assert sp.cancel(ratio.subs(q, p) - 1) == 0
print("PASS BZ1 reference shares and running S2 response")

F = (sp.log(1+p*s)-sp.log(1+q*s))/d
D = (1+p*s)*(1+q*s)
assert sp.cancel(F.diff(s) - 1/D) == 0
assert sp.cancel(F.diff(s, 2) + (p+q+2*p*q*s)/D**2) == 0
assert sp.cancel((F.diff(s)-1/(1+s)**2)*D*(1+s)**2
                 - ((2-p-q)*s+(1-p*q)*s**2)) == 0
assert sp.limit(F, p, q) == s/(1+q*s)
assert sp.simplify(F.subs({p: 1, q: 0}) - sp.log(1+s)) == 0
print("PASS BZ2 normalized jet, lower envelope and diagonal continuation")

def recover(value):
    return (value-1)/(p-q*value)


assert sp.cancel(recover(ratio)-s) == 0
assert sp.cancel(recover(z).diff(z)-d/(p-q*z)**2) == 0
assert sp.cancel(recover(z)-recover(u)-d*(z-u)/((p-q*z)*(p-q*u))) == 0
assert sp.cancel((z*recover(z).diff(z)).subs(z,ratio)-D/d) == 0
assert sp.cancel(p-q*ratio-d/(1+q*s)) == 0
print("PASS BZ3 signed inverse, finite secant and log amplification")


def level(x, a, b):
    return (1+a*x)/(1+b*x)


a, b = Q(3,4), Q(1,4)
levels = [level(x, a, b) for x in (0, 4)]
assert levels == [1, 2]
assert [level(x, b, a) for x in (0, 4)] == [1, Q(1,2)]
avg = sum(levels, Q(0))/2
assert (avg-1)/(a-b*avg) == Q(4,3) < 2
assert sp.sqrt(2) < sp.Rational(3,2) < sp.Rational(5,3)
assert Q(1,2)*sum([1+a*x for x in (0, 4)])/(
    Q(1,2)*sum([1+b*x for x in (0, 4)])) == Q(5,3)
assert (1+3*Q(2))/(1+3) == Q(7,4)
assert level(2,Q(1,2),b) == Q(4,3) < level(1,a,b)
assert level(2,Q(11,20),b) == Q(7,5) == level(1,a,b)
print("PASS BZ4 two gate orders, ratio of means, drift tilt and varying-share alias")

scale, C, field, phase = sp.symbols("scale C field phase", positive=True)
driver = C*field**2*(sp.sin(phase)/phase)**2/2
assert sp.cancel(driver.subs({field: scale*field, C: C/scale**2},
                             simultaneous=True)-driver) == 0
assert driver.subs(C,0)==driver.subs(field,0)==driver.subs(phase,sp.pi)==0
assert sp.cancel(ratio.subs({p:p/scale, q:q/scale, s:s*scale},
                            simultaneous=True)-ratio) == 0
print("PASS BZ5 full-phase scaling, dark controls and uncalibrated-share alias")
