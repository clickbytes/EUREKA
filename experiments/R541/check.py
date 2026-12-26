"""Exact vertex certificate, plus high precision evaluations of closed forms."""
from itertools import product
import sympy as s
import mpmath as mp

c,d,t,X,Y = s.symbols("c d t X Y", real=True)
row = s.Matrix([[s.Rational(1,2),-1-d,1+2*d,-1-d,s.Rational(1,2)],
                [-s.Rational(1,2),d,0,-d,s.Rational(1,2)]])
data = s.Matrix([(2*c*c-1)*X-2*c*t*Y,c*X-t*Y,X,c*X+t*Y,(2*c*c-1)*X+2*c*t*Y])
assert row*s.ones(5,1) == s.zeros(2,1)
assert (row*data-2*(c-d)*s.Matrix([(c-1)*X,t*Y])).applyfunc(s.expand)==s.zeros(2,1)
print("PASS AL1-AL2 even and odd residuals")
vertices = [row*s.Matrix(v) for v in product((-1,1), repeat=5)]
for E,O in vertices:
    # Each absolute-value sum is convex in d on [0,1].
    for v in (0,1):
        assert abs(E.subs(d,v))+abs(O.subs(d,v)) <= 4*(1+v)
assert s.Matrix([4*(1+d),0]) in vertices
print("PASS AL3-AL4 all 32 cube corners, positive-cosine sharp case")
# A negative alternative cosine outside the simplified regime.
rho2 = max((E.subs(d,-s.Rational(1,2)))**2 + (O.subs(d,-s.Rational(1,2)))**2 for E,O in vertices)
assert rho2 == 4
print("PASS AL3 general control c=0, d=-1/2, squared inverse-image radius",rho2)
mp.mp.dps = 60
N = 6*(mp.mpf("67.4")/mp.mpf("977.8e9"))**2*mp.mpf(".315")*mp.mpf(".0085")
masses = [mp.mpf("7.4e-30"),mp.mpf("5.08e-29")]
freq = [m*mp.mpf("3.15576e7")/mp.mpf("6.582119569e-16") for m in masses]
print("true mass eV, alternative eV, R513 constant, ratio, point threshold, ten-year gate threshold")
for j,w in enumerate(freq):
    z,u = 10*w,10*freq[1-j]
    V = N/(4*w**2)
    ratio = abs(mp.cos(2*z)-mp.cos(2*u))/(1+mp.cos(2*u))
    control = V*mp.sin(z)**2/2
    threshold = control*ratio
    assert abs(ratio/abs(z**2-u**2)-1) < mp.mpf("1e-8")
    print(*(mp.nstr(value,14) for value in (masses[j],masses[1-j],control,ratio,threshold,threshold*mp.sin(z)/z)))
print("PASS AL5")
