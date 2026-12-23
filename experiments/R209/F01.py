"""R209/F01. Exact counterexamples, derivative branches and sensor controls."""
import sympy as s
Q=s.Rational
z,b=s.symbols('z beta',real=True)
# Normalized strictly convex smooth dispersion with isolated zero curvature.
h=z-2*z**3/3+z**5/5
speed=h/s.sqrt(1+h**2)
assert s.factor(s.diff(h,z))==(z-1)**2*(z+1)**2
assert s.diff(speed,z).subs(z,0)==1
assert s.diff(speed,z).subs(z,1)==s.diff(speed,z,2).subs(z,1)==0
assert s.diff(speed,z,3).subs(z,1)>0
assert s.limit(speed,z,s.oo)==1
# Exact stationary conditions and a compact-domain challenge.
r=s.sqrt(1-b**2)
l=1-s.log(1-b**2)/2-b*s.atanh(b)
assert s.simplify(s.diff(r,b)+b/r)==0
assert s.simplify(s.diff(l,b)+s.atanh(b))==0
assert s.series(l-r,b,0,6).removeO()==b**4/24
B=Q(4,5)
assert 1/s.sqrt(2)<B<1
assert 2/s.sqrt(5)>B
assert 2*B+r.subs(b,B)==Q(11,5)<s.sqrt(5)
# Share ambiguity without Newton curvature calibration.
g2=3*r/2-Q(1,2)
assert s.expand(Q(1,4)+3*r/4-Q(1,2)-g2/2)==0
assert s.diff(g2,b,2).subs(b,0)==-Q(3,2)
assert s.diff(s.sqrt(z**2+Q(9,4))-Q(1,2),z,2).subs(z,0)==Q(2,3)
# Coarse test and endpoint errors, using rational atanh bounds.
mean=Q(3,20)
assert 1/s.sqrt(99)<mean<mean/(1-Q(1,25))<1/s.sqrt(24)
x=Q(31,50)
upper=x+x**3/3+x**5/(5*(1-x**2))
eps=Q(1,1000)
assert 2*Q(1,100000)/(x-Q(3,5))==eps
assert upper+eps<Q(3,4)-eps
# Small rate perturbations preserving origin calibration need not have small derivative error uniformly.
n=s.symbols('n',integer=True,positive=True)
assert s.simplify(s.diff(b**(2*n)/(2*n),b).subs(b,1))==1
print("PASS F01 zero curvature, common domain, rate mixture, calibration and exact hybrid test")
