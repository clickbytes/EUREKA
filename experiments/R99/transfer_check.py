"""Exact marginal transportation and 50-digit selective-transfer controls."""
from fractions import Fraction as Q
import mpmath as mp
import sympy as s

t=s.symbols('t', real=True)
W=s.Matrix([[t,s.Rational(1,2)-t],[s.Rational(1,2)-t,t]])
one=s.ones(2,1)
assert W*one==one/2 and W.T*one==one/2

# General direction-frequency absorption efficiencies a_ij in [0,1].
a11,a12,a21,a22=s.symbols('a11 a12 a21 a22', real=True)
A=s.Matrix([[a11,a12],[a21,a22]])
energy=s.expand(sum(A[i,j]*W[i,j] for i in range(2) for j in range(2)))
force=s.expand(sum((1 if i==0 else -1)*A[i,j]*W[i,j] for i in range(2) for j in range(2)))
qH,qL=s.symbols('qH qL', positive=True)
count=s.expand(A[0,0]*W[0,0]/qH+A[0,1]*W[0,1]/qL+
               A[1,0]*W[1,0]/qH+A[1,1]*W[1,1]/qL)
assert s.diff(energy,t)==a11-a12-a21+a22
assert s.diff(force,t)==a11-a12+a21-a22
assert s.simplify(s.diff(count,t)-((a11-a21)/qH-(a12-a22)/qL))==0

# Grey response, frequency-only, direction-only, and joint selectivity.
grey={a11:1,a12:1,a21:1,a22:1}
spectral={a11:1,a12:0,a21:1,a22:0}
angular={a11:1,a12:1,a21:0,a22:0}
joint={a11:1,a12:0,a21:0,a22:0}
assert s.simplify(energy.subs(grey)-1)==0 and s.simplify(force.subs(grey))==0
assert s.simplify(energy.subs(spectral)-s.Rational(1,2))==0
assert s.simplify(force.subs(spectral)-(2*t-s.Rational(1,2)))==0
assert s.simplify(energy.subs(angular)-s.Rational(1,2))==0
assert s.simplify(force.subs(angular)-s.Rational(1,2))==0
assert s.simplify(energy.subs(joint)-t)==0
assert s.simplify(force.subs(joint)-t)==0
assert s.simplify(count.subs(spectral)-s.Rational(1,2)/qH)==0

# Exact response intervals for 0<=t<=1/2 and propagation of |delta t|<=eps.
eps=s.symbols('eps', nonnegative=True)
assert s.simplify((2*t-s.Rational(1,2)).subs(t,0)+s.Rational(1,2))==0
assert s.simplify((2*t-s.Rational(1,2)).subs(t,s.Rational(1,2))-s.Rational(1,2))==0
assert s.simplify(s.diff(force.subs(spectral),t)*eps-2*eps)==0

# 50-digit numeric check of energy-per-photon comparisons.
mp.mp.dps=60
nuH=mp.mpf('4e14'); nuL=mp.mpf('2e14'); E=mp.mpf('3'); c=mp.mpf('299792458'); h=mp.mpf('6.62607015e-34')
for tv in (mp.mpf(0),mp.mpf('.125'),mp.mpf('.25'),mp.mpf('.5')):
    # Pure spectral: high-frequency only, total absorbed energy fraction = 1/2.
    en=c*E/2
    number=c*E/(2*h*nuH)
    mean=en/number
    assert abs(mean-h*nuH)<mp.mpf('1e-45')
    fr=E*(2*tv-mp.mpf('.5'))
    assert -E/2<=fr<=E/2
    # Joint selector absorbs only + direction/high frequency, hence fraction t.
    jenergy=c*E*tv; jcount=c*E*tv/(h*nuH)
    if tv>0: assert abs(jenergy/jcount-h*nuH)<mp.mpf('1e-45')
# Angular-only energy stays E/2, but its photon count depends on spectral
# composition within the selected direction.
acounts=[c*E*(tv/nuH+(mp.mpf('.5')-tv)/nuL)/h for tv in (mp.mpf(0),mp.mpf('.5'))]
assert acounts[0]>acounts[1] and abs(acounts[0]-c*E/(2*h*nuL))<mp.mpf('1e-45')
assert abs(acounts[1]-c*E/(2*h*nuH))<mp.mpf('1e-45')
# Grey total count over equal energy marginals at both frequencies.
grey_count=c*E/(2*h*nuH)+c*E/(2*h*nuL)
grey_mean=c*E/grey_count
expected=2/(1/nuH+1/nuL)*h
assert abs(grey_mean-expected)<mp.mpf('1e-45')
print('PASS fixed-marginal transport interval and affine response coefficients')
print('grey: absorbed-energy fraction=1, force/E=0; spectral-only: energy fraction=1/2, force/E in [-1/2,1/2]')
print('angular-only: energy fraction=1/2, force/E=1/2, photon rate varies with t; joint positive/high selector: fraction t in [0,1/2]')
print('spectral-only absorbed photons = E/(2 h nu_H); mean photon energy = h nu_H')
print('grey photon rate = cE/(2h nu_H)+cE/(2h nu_L); mean energy=',mp.nstr(grey_mean,18),'J')
print('bounded |delta t|<=eps gives spectral force error <=2 E eps; energy/count error follows respective slopes')
print('PASS 50-digit energy and photon-count controls')
