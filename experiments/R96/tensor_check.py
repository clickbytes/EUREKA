"""Exact R96/T02/T04 moment extrema and axial stress-tensor lift controls."""
from fractions import Fraction as Q
import mpmath as mp
import sympy as s

x,q=s.symbols('x q', real=True)
A=2*q**2/(1+q)**2
B=4*q/(1+q)**2
C=(1-2*q-q**2)/(1+q)**2
poly=A+B*x+C*x**2
assert s.factor(poly-x**2) == -2*q*(x-1)*(q*x+q+2*x)/(q+1)**2
assert s.factor(poly+x**2) == 2*(q+x)**2/(q+1)**2
upper=s.simplify(A+C*q)
assert s.simplify(upper-q*(1-q)/(1+q))==0
svar=s.symbols('svar', real=True)
phi=svar*(1-svar)/(1+svar)
roots=s.solve(s.diff(phi,svar),svar)
assert -1+s.sqrt(2) in roots and not (-1-s.sqrt(2) > 0)
assert s.simplify(phi.subs(svar,s.sqrt(2)-1)-(3-2*s.sqrt(2)))==0

# Extremal two-direction distributions for s=1/3 and 1/2 and their mirrors.
def dist_plus(ss):
    return [(ss/(1+ss),Q(1)),(Q(1,1+ss),-ss)]
def mirror(dist): return [(w,-mu) for w,mu in dist]
def moments(dist):
    m0=sum(w for w,x in dist); m1=sum(w*x for w,x in dist)
    m2=sum(w*x*x for w,x in dist); h=sum(w*x*abs(x) for w,x in dist)
    return m0,m1,m2,h
for sr in (Q(1,3),Q(1,2)):
    dp=dist_plus(sr); dm=mirror(dp)
    mpair= moments(dp); mmirror=moments(dm)
    expected_h=sr*(1-sr)/(1+sr)
    assert mpair==(Q(1),Q(0),sr,expected_h)
    assert mmirror==(Q(1),Q(0),sr,-expected_h)
    assert 2*expected_h==Q(1,3)

# Axial 3D lift: azimuthal averaging gives the full contravariant tensor.
# T/E=diag(1,(1-s)/2,(1-s)/2,s), with no momentum flux for m1=0.
def axial_tensor(dist):
    m0,m1,m2,h=moments(dist)
    transverse=(m0-m2)/2
    return s.Matrix([[m0,0,0,m1],[0,transverse,0,0],
                     [0,0,transverse,0],[m1,0,0,m2]])

for sr in (Q(1,3),Q(1,2)):
    dp=dist_plus(sr); dm=mirror(dp)
    Tp=axial_tensor(dp); Tm=axial_tensor(dm)
    assert Tp==Tm
    assert s.trace(s.diag(-1,1,1,1)*Tp)==0
    assert Tp[0,1]==Tp[0,2]==Tp[0,3]==0

# Tensor transformation: equal local tensors remain equal after a shared boost.
u=Q(3,5); gamma=Q(5,4)
Lam=s.Matrix([[gamma,0,0,-gamma*u],[0,1,0,0],[0,0,1,0],[-gamma*u,0,0,gamma]])
for sr in (Q(1,3),Q(1,2)):
    Tp=axial_tensor(dist_plus(sr)); Tm=axial_tensor(mirror(dist_plus(sr)))
    assert s.simplify(Lam*Tp*Lam.T-Lam*Tm*Lam.T)==s.zeros(4)

# Independent 50-digit evaluation of force ranges and global maximum.
mp.mp.dps=60
for sv in (mp.mpf(1)/3,mp.mpf(1)/2):
    hv=sv*(1-sv)/(1+sv)
    force_diff=2*hv
    assert abs(force_diff-mp.mpf(1)/3)<mp.mpf('1e-55')
    print('s=',mp.nstr(sv,8),'h_max=',mp.nstr(hv,18),
          'force extrema/E=',mp.nstr(-hv,18),mp.nstr(hv,18),
          'force difference/E=',mp.nstr(force_diff,18))
sm=mp.sqrt(2)-1
worst=sm*(1-sm)/(1+sm)
assert abs(worst-(3-2*mp.sqrt(2)))<mp.mpf('1e-55')
print('global T02 worst |h|=',mp.nstr(worst,18),'at s=',mp.nstr(sm,18),
      'N13 m1-only minimax=',mp.nstr(3-2*mp.sqrt(2),18))
print('PASS sharp moment envelope, extremal two-atom laws, axial full-tensor lift and boost equality')
