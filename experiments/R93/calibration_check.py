"""Exact and 50-digit origin-curvature/share calibration controls."""
import mpmath as mp
import sympy as s

z,beta=s.symbols('z beta', real=True)
f1=s.sqrt(1+z**2)
f2=s.sqrt(z**2+s.Rational(9,4))-s.Rational(1,2)
assert s.simplify(s.diff(f1,z,2).subs(z,0)-1)==0
assert s.simplify(s.diff(f2,z,2).subs(z,0)-s.Rational(2,3))==0
assert s.simplify(f1.subs(z,0)-1)==0 and s.simplify(f2.subs(z,0)-1)==0
assert s.simplify(s.diff(f1,z).subs(z,0))==0 and s.simplify(s.diff(f2,z).subs(z,0))==0

g1=s.sqrt(1-beta**2)
g2=s.Rational(3,2)*g1-s.Rational(1,2)
assert s.simplify(f1-z*s.diff(f1,z)-1/s.sqrt(1+z**2))==0
assert s.simplify(f2-z*s.diff(f2,z)-(-s.Rational(1,2)+9/(2*s.sqrt(4*z**2+9))))==0
assert s.simplify(s.diff(g1,beta,2).subs(beta,0)+1)==0
assert s.simplify(s.diff(g2,beta,2).subs(beta,0)+s.Rational(3,2))==0

b1,b2=s.Rational(1,4),s.Rational(1,2)
R1=b1+(1-b1)*g1
R2=b2+(1-b2)*g2
assert s.simplify(R1-R2)==0
assert s.simplify(R1.subs(beta,0)-1)==0
assert s.simplify((1+(s.diff(R1,beta,2).subs(beta,0)))-b1)==0
assert s.simplify((1+(s.diff(R2,beta,2).subs(beta,0)))-b1)==0
assert s.simplify((1+(s.diff(R2,beta,2).subs(beta,0)))-b2)!=0
assert s.simplify((1+(1-1)*g1)-1)==0 # b=1 hides all dispersion

# Unknown horizontal calibration q=s*beta confounds share and scale.
scale,q,b=s.symbols('scale q b', positive=True)
Rq=b+(1-b)*s.sqrt(1-(q/scale)**2)
assert s.simplify(s.diff(Rq,q,2).subs(q,0)+(1-b)/scale**2)==0

mp.mp.dps=50
for bt in (mp.mpf('0'),mp.mpf('.2'),mp.mpf('.5'),mp.mpf('.8')):
    gg1=mp.sqrt(1-bt*bt); gg2=mp.mpf('1.5')*gg1-mp.mpf('.5')
    rr1=mp.mpf('.25')+mp.mpf('.75')*gg1
    rr2=mp.mpf('.5')+mp.mpf('.5')*gg2
    assert rr1==rr2
    z1v=bt/mp.sqrt(1-bt*bt)
    z2v=mp.mpf('1.5')*bt/mp.sqrt(1-bt*bt)
    f1v=mp.sqrt(1+z1v*z1v)
    f2v=mp.sqrt(z2v*z2v+mp.mpf('2.25'))-mp.mpf('.5')
    assert abs((f1v-z1v*bt)-gg1)<mp.mpf('1e-48')
    assert abs((f2v-z2v*bt)-gg2)<mp.mpf('1e-48')
print('PASS Legendre origin curvature and exact finite-record ambiguity pair')
print('PASS independent calibrated curvature recovers b=1+R\'\'(0); rest and b=1 degeneracies')
print('50-digit finite sensors beta=0,.2,.5,.8: both R records exactly agree')
