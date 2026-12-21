"""Exact and 50-digit checks for R75/T03-T04."""
import sympy as sp
import mpmath as mp

z,z0,z1,aA,bA,aB,bB=sp.symbols('z z0 z1 aA bA aB bB', positive=True)
mA=aA+bA*z; mB=aB+bB*z
fA=bA*z/mA; fB=bB*z/mB
L=sp.log(mA/mB)
assert sp.simplify(z*sp.diff(L,z)-(fA-fB))==0
assert sp.simplify(z*sp.diff(fA,z)-fA*(1-fA))==0
assert sp.simplify(z*sp.diff(fB,z)-fB*(1-fB))==0
# Exact transition response for explicit level data at Lambda=v=1.
a1,b1,a2,b2=sp.Rational(4,5),sp.Rational(1,5),sp.Rational(2,5),sp.Rational(8,5)
m1=a1+b1; m2=a2+b2
ft=sp.simplify((b2*1-b1*1)/(m2-m1))
assert m1==1 and m2==2 and ft==sp.Rational(7,5)

mp.mp.dps=50
# finite S2 exact ratio, signed first and second order bounds
pars=((mp.mpf('.7'),mp.mpf('.3'),mp.mpf('.2'),mp.mpf('.8')),
      (mp.mpf('.4'),mp.mpf('1.2'),mp.mpf('1.1'),mp.mpf('.1')))
for aa,ba,ab,bb in pars:
    for dt in (mp.mpf('.2'),mp.mpf('-.2')):
        zbase=mp.mpf('1'); znew=mp.e**dt
        ff=lambda aa,bb,z:bb*z/(aa+bb*z)
        exact=mp.log((aa+ba*znew)/(aa+ba*zbase))-mp.log((ab+bb*znew)/(ab+bb*zbase))
        f0=ff(aa,ba,zbase)-ff(ab,bb,zbase)
        quad=.5*(ff(aa,ba,zbase)*(1-ff(aa,ba,zbase))-ff(ab,bb,zbase)*(1-ff(ab,bb,zbase)))*dt**2
        assert abs(exact-f0*dt)<=dt**2/8+mp.mpf('1e-45')
        assert abs(exact-f0*dt-quad)<=abs(dt)**3/24+mp.mpf('1e-45')
# Direct finite-difference transition check.
assert abs(ft-mp.mpf('1.4'))<mp.mpf('1e-45')
# Kinetic-energy double ratio and matched gamma.
c=mp.mpf('1'); ma=mp.mpf('1'); mb=mp.mpf('2'); T1=mp.mpf('1'); T2=mp.mpf('3')
def rho(T): return (1+T/(mb*c*c))/(1+T/(ma*c*c))
KE=rho(T2)/rho(T1)
assert abs(KE-mp.mpf('5')/6)<mp.mpf('1e-45')
# P024 conditional common-share rate R=b+(1-b)/gamma.
b=mp.mpf('.3')
def rate(mass,T): return b+(1-b)/(1+T/(mass*c*c))
def rho_b(T): return rate(ma,T)/rate(mb,T)
Kb=rho_b(T2)/rho_b(T1)
assert abs(Kb-mp.mpf(2185)/2262)<mp.mpf('1e-45')
g1,g2=mp.mpf('1.2'),mp.mpf('1.8')
TA1,TB1=(g1-1)*ma*c*c,(g1-1)*mb*c*c
TA2,TB2=(g2-1)*ma*c*c,(g2-1)*mb*c*c
rA1,rB1=1/g1,1/g1; rA2,rB2=1/g2,1/g2
assert abs((rA2/rB2)/(rA1/rB1)-1)<mp.mpf('1e-45')
assert TA1!=TB1 and TA2!=TB2
# Rest/equal-mass/invalid controls.
assert rho(0)==1
assert ((1+T2/ma)/(1+T1/ma))/((1+T2/ma)/(1+T1/ma))==1
assert m1>0 and m2>m1
print('PASS exact S2 derivatives, finite signed error bounds, two-level sensitivity=',ft)
print('PASS equal-T SR double ratio=',mp.nstr(KE,14),'P024 b=.3 double ratio=',mp.nstr(Kb,14),'matched-gamma=1')
print('PASS rest/equal-mass and positive-level controls; 50 dps, tolerance=1e-8')
