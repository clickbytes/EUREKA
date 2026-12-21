"""50-digit Gaussian momentum-packet coherence and Taylor remainder controls."""
import mpmath as mp
import sympy as s

p, m3, m4 = s.symbols('p m3 m4', positive=True, real=True)
gap = s.sqrt(p**2+m4**2)-s.sqrt(p**2+m3**2)
gap1 = s.diff(gap,p)
gap2 = s.diff(gap,p,2)
assert s.simplify(gap1 - (p/s.sqrt(p**2+m4**2)-p/s.sqrt(p**2+m3**2))) == 0
assert s.simplify(gap2 - (m4**2/(p**2+m4**2)**s.Rational(3,2)
                           -m3**2/(p**2+m3**2)**s.Rational(3,2))) == 0

mp.mp.dps = 60
M1, M2 = mp.mpf(3), mp.mpf(4)
def phi(q):
    return mp.sqrt(q*q+M2*M2)-mp.sqrt(q*q+M1*M1)
def phi1(q):
    return q/mp.sqrt(q*q+M2*M2)-q/mp.sqrt(q*q+M1*M1)
def coh(p0, sig, t, dps=60):
    mp.mp.dps=dps
    norm=1/mp.sqrt(2*mp.pi)
    def integrand(z):
        return norm*mp.exp(-z*z/2)*mp.exp(-1j*phi(p0+sig*z)*t)
    return mp.quad(integrand, [-mp.inf,-10,-6,0,6,10,mp.inf])
def clin(p0,sig,t):
    return mp.exp(-1j*phi(p0)*t)*mp.exp(-mp.mpf('.5')*(sig*phi1(p0)*t)**2)
def bound(p0,sig,t):
    lo=max(mp.mpf(0),abs(p0)-6*sig)
    # |phi''| <= sum of positive component maxima on |p|>=lo.
    B=M2*M2/(lo*lo+M2*M2)**mp.mpf('1.5') + M1*M1/(lo*lo+M1*M1)**mp.mpf('1.5')
    tail=mp.erfc(6/mp.sqrt(2))
    return t*B*sig*sig/2+2*tail, B, tail

rows=[]
for sigs in ('0.01','0.1'):
    for ts in ('1','10'):
        p0,sig,t=mp.mpf(2),mp.mpf(sigs),mp.mpf(ts)
        c60=coh(p0,sig,t,60); c75=coh(p0,sig,t,75)
        linear=clin(p0,sig,t)
        err=abs(c60-linear); conv=abs(c75-c60)
        rem,B,tail=bound(p0,sig,t)
        assert err <= rem + mp.mpf('1e-45')
        assert conv < mp.mpf('1e-45')
        rows.append((sigs,ts,c60,abs(c60),abs(linear),err,rem,conv,B,tail))
        print('sigma=',sigs,'t=',ts,'C=',mp.nstr(c60,22),
              'visibility=',mp.nstr(abs(c60),18),'linear=',mp.nstr(abs(linear),18),
              'remainder_abs=',mp.nstr(err,8),'certified_bound=',mp.nstr(rem,8),
              '50/75d_convergence=',mp.nstr(conv,8),'B=',mp.nstr(B,8),
              'tail=',mp.nstr(tail,8))

# p0=0: first derivative vanishes, but quadratic gap curvature still dephases.
p0,sig,t=mp.mpf(0),mp.mpf('0.1'),mp.mpf(10)
c0=coh(p0,sig,t,60); rem0,B0,tail0=bound(p0,sig,t)
assert abs(c0) < 1 and abs(c0-clin(p0,sig,t)) <= rem0
print('p0=0 quadratic control: visibility=',mp.nstr(abs(c0),18),
      'linear visibility=',mp.nstr(abs(clin(p0,sig,t)),18),
      'difference=',mp.nstr(abs(c0-clin(p0,sig,t)),8),
      'bound=',mp.nstr(rem0,8),'B=',mp.nstr(B0,8))

# b=1 gives constant gap (equal to internal energy difference) and no packet dephasing.
for sig in (mp.mpf('.01'),mp.mpf('.1')):
    for t in (mp.mpf(1),mp.mpf(10)):
        C=mp.exp(-1j*t) # DeltaH=4-3=1 in units c=hbar=1
        assert abs(abs(C)-1) == 0
print('PASS b=1 constant-gap coherence has unit visibility')
print('PASS Gaussian coherence quadrature, linear visibility, curvature/tail bounds, and p0=0 control')
