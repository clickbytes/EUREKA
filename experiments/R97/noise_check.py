"""Exact and 50-digit central-difference/CDF controls for R97/T03."""
import mpmath as mp
import sympy as s

mu,beta=s.symbols('mu beta', real=True)
kernel=(mu-beta)*s.Abs(mu-beta)
assert s.simplify(s.diff(kernel,beta)+2*s.Abs(mu-beta))==0
assert s.simplify(s.diff(-2*s.Abs(mu-beta),beta)+2*s.sign(beta-mu))==0

# Uniform measure on [-1,1]: K=-beta-beta^3/3, K''=-2beta exactly.
Kuni=-beta-beta**3/3
step=s.symbols('h', positive=True)
second=s.simplify((Kuni.subs(beta,beta+step)-2*Kuni+Kuni.subs(beta,beta-step))/step**2)
assert s.simplify(second+2*beta)==0
Funi=(beta+1)/2
Fbaruni=s.simplify((2-second)/4)
assert s.simplify(Fbaruni-Funi)==0

mp.mp.dps=50
def Kdist(x, atoms):
    return sum(weight*(loc-x)*abs(loc-x) for weight,loc in atoms)
def Fdist(x, atoms):
    return sum(weight for weight,loc in atoms if loc<=x)
def Fbar(x,h,atoms):
    def tail(u):
        if u<=-h: return mp.mpf(1)
        if u>=h: return mp.mpf(0)
        if u>=0: return (h-u)**2/(2*h**2)
        return 1-(u+h)**2/(2*h**2)
    return sum(weight*tail(loc-x) for weight,loc in atoms)
def d2K(x,h,fun):
    return (fun(x+h)-2*fun(x)+fun(x-h))/h**2

atoms=[(mp.mpf(1)/3,mp.mpf('-.5')),(mp.mpf(2)/3,mp.mpf('.5'))]
for x0,h0 in ((mp.mpf('0'),mp.mpf('.2')),(mp.mpf('.4'),mp.mpf('.2')),(mp.mpf('.5'),mp.mpf('.1'))):
    measured=d2K(x0,h0,lambda x:Kdist(x,atoms))
    smooth=Fbar(x0,h0,atoms)
    predicted=2-4*smooth
    err=abs(measured-predicted)
    assert err<mp.mpf('1e-45')
    assert Fdist(x0-h0,atoms)<=smooth<=Fdist(x0+h0,atoms)
    print('two-atom center=',mp.nstr(x0,5),'h=',mp.nstr(h0,5),'Fbar=',mp.nstr(smooth,18),'abs identity residual=',mp.nstr(err,8))

# CDF at an interior center is enclosed by adjacent stencils.
center=mp.mpf('.5'); h0=mp.mpf('.1')
lower=Fbar(center-h0,h0,atoms); upper=Fbar(center+h0,h0,atoms)
assert lower<=Fdist(center,atoms)<=upper

# Independent 50-digit angular quadrature for a uniform directional measure.
for x0 in (mp.mpf('-.6'),mp.mpf('0'),mp.mpf('.7')):
    kquad=mp.quad(lambda u:(u-x0)*abs(u-x0)/2,[-1,x0,1])
    kanalytic=-x0-x0**3/3
    assert abs(kquad-kanalytic)<mp.mpf('1e-48')

# Sharp coefficient for independent point errors (eps,-eps,eps).
eps=mp.mpf('1e-6'); hh=mp.mpf('.02')
noise=(eps-2*(-eps)+eps)/hh**2
assert noise==4*eps/hh**2

# Bounded-density bias/noise width and balancing scale.
L=mp.mpf('1'); ep=mp.mpf('1e-4'); hs=(2*ep/L)**(mp.mpf(1)/3)
width=2*L*hs+2*ep/hs**2
left=2*L; right=4*ep/hs**3
assert abs(left-right)<mp.mpf('1e-45')
print('uniform exact triangular CDF: Fbar=F; atom-centered CDF enclosure =',
      mp.nstr(lower,12),mp.nstr(upper,12),'true=',Fdist(center,atoms))
print('noise coefficient test: observed=',mp.nstr(noise,12),'bound=',mp.nstr(4*eps/hh**2,12))
print('density-bound balance h=',mp.nstr(hs,12),'width bound=',mp.nstr(width,12))
print('PASS derivative kernel, triangular smoothing, atom and uniform controls')
