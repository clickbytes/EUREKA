"""E-477. Closed-form interval tests, no phase grid."""
from fractions import Fraction as F
from itertools import product
import sympy as sp


def critical_range(k, b, e, o):
    """Minimum range width, four times the critical equal error for one phase."""
    K = max(map(abs,k))
    x, y = map(abs,b)
    if x+y == 0:
        return K*max(2*abs(o), abs(e)+abs(o))
    det = abs(b[1]*k[0]-b[0]*k[1])
    widths = [K*abs(e)]
    for i,j in product((0,1), repeat=2):
        numerator = det*abs(o)+(y*i*abs(k[0])+x*j*abs(k[1]))*abs(e)
        widths.append(F(2*numerator, y*(1+i)+x*(1+j)))
    return max(widths)


def feasible(k, b, e, o, W):
    """Independent pairwise inequalities from the three observations per channel."""
    lo, hi = [], []
    for ki,bi in zip(k,b):
        values = [ki*(e-o),0,ki*(e+o)]
        for i,j in ((0,1),(1,2),(0,2)):
            d, p = values[j]-values[i], (j-i)*bi
            if p:
                u, v = sorted([F(d-W,p), F(d+W,p)])
                lo.append(u)
                hi.append(v)
            elif abs(d) > W:
                return False
    return not lo or max(lo) <= min(hi)


for k,b in [((1,0),(1,1)), ((1,1),(1,0)), ((1,0),(0,1)), ((1,1),(0,0)),
            ((-2,3),(4,-1)), ((0,0),(1,1)), ((-3,3),(1,-1))]:
    for e,o in [(0,0),(1,0),(0,-1),(-1,2),(3,-1),(F(1,2),F(-1,4))]:
        W = critical_range(k,b,e,o)
        assert feasible(k,b,e,o,W)
        if W:
            assert not feasible(k,b,e,o,W*F(999,1000))
        assert critical_range(k,tuple(-2*x for x in b),e,o) == W
        assert critical_range(tuple(-3*x for x in k),b,e,o) == 3*W
print('PASS R1–R3 signed intervals and zero branches')
# At z=pi/4 normalize U=2 so |e|=cos psi and |o|=sin psi.
# In (k,b)=((1,0),(1,1)), W=max(c,d,2(c+d)/3) for c,d >= 0.
c,d = sp.symbols('c d', positive=True)
assert critical_range((1,0),(1,1),2,1) == 2
assert critical_range((1,0),(1,1),1,2) == 2
assert sp.simplify(2/sp.sqrt(5) - 2*(2+1)/(3*sp.sqrt(5))) == 0
assert 2/sp.sqrt(5) > sp.Rational(1,2)
assert critical_range((1,1),(1,0),1,0) == 1
# General lower bound on max(A cos psi, B sin psi).
a,b = sp.symbols('a b', positive=True)
assert sp.simplify((a*b/sp.sqrt(a*a+b*b))**2*(1/a**2+1/b**2)) == 1
print('PASS R4–R5 exact witness, false witness and asymptotic squeeze')
