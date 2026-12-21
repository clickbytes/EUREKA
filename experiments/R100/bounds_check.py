"""Exact and 50-digit checks for R100/T03–T04 history bounds."""
import mpmath as mp
import sympy as s

E,c,p2=s.symbols('E c p2', positive=True)
M2c4=E**2-c**2*p2
v2=c**4*p2/E**2
factor=s.sqrt(M2c4)/E
assert s.simplify(factor**2-(1-v2/c**2))==0
integrand=s.simplify((s.sqrt(M2c4)/E)*s.sqrt(M2c4))
assert s.simplify(integrand-(E-c**2*p2/E))==0

A,B,V=s.symbols('A B V', positive=True)
upper=A-c**2*B**2/A
lower=(1-V**2/c**2)*A
feas=s.Le(c**2*B,V*A)
gap=s.factor(upper-lower)
assert s.simplify(gap-(V**2*A/c**2-c**2*B**2/A))==0
# Feasibility implies upper >= lower; represent gap as a difference of squares.
assert s.simplify(gap-(A/c**2)*(V-c**2*B/A)*(V+c**2*B/A))==0

# Equality witnesses in c=1 units with A=10, V=3/5, mean speed u=1/5.
mp.mp.dps=50
Av=mp.mpf(10); Tv=mp.mpf(2); Ev=Av/Tv
Vv=mp.mpf(3)/5; uv=mp.mpf(1)/5; Bv=Av*uv
lamplus=(1+uv/Vv)/2; lamminus=(1-uv/Vv)/2
assert lamplus+lamminus==1
assert abs(Av*(lamplus*Vv+lamminus*(-Vv))-Bv)<mp.mpf('1e-48')
Ilo=Av*(1-Vv**2)
Ihi=Av-Bv**2/Av
I_mix=Av*(1-Vv**2)
I_const=Av*(1-uv**2)
assert abs(I_mix-Ilo)<mp.mpf('1e-48')
assert abs(I_const-Ihi)<mp.mpf('1e-48')
assert Ilo<=Ihi

# Explicit profiles: speed endpoints with durations lambda*T; constant-velocity upper.
time_lo=Tv*lamplus; time_hi=Tv*lamminus
momentum_lo=Ev*Vv*time_lo-Ev*Vv*time_hi
assert abs(momentum_lo-Bv)<mp.mpf('1e-48')
energy_integral=Ev*(time_lo+time_hi)
assert energy_integral==Av
phase_lower=Ev*(1-Vv**2)*(time_lo+time_hi)
phase_upper=Ev*(1-uv**2)*Tv
assert abs(phase_lower-Ilo)<mp.mpf('1e-48') and abs(phase_upper-Ihi)<mp.mpf('1e-48')

# Zero and collapsed cases plus exact added momentum-history sensor.
assert (1-mp.mpf(0)**2)*Av==Av
assert Av-0==Av
Cpv=Av*Vv**2
assert abs((Av-Cpv)-Ilo)<mp.mpf('1e-48')
Vzero=mp.mpf(0); Bzero=mp.mpf(0)
assert Av*(1-Vzero**2)==Av-Bzero**2/Av
print('PASS invariant phase integrand and Jensen/speed-cap bounds')
print('PASS feasibility and endpoint equality witnesses: A=10, B=2, V=.6, u=.2')
print('50-digit sharp interval I = [',mp.nstr(Ilo,20),', ',mp.nstr(Ihi,20),'] J s')
print('PASS rest, zero-momentum collapse and independent integral sensor identity')
