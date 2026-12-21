"""Exact and 50-digit scalar-shell traction checks for R89/T04."""
import mpmath as mp
import sympy as s

mu,a,alpha,S0,r=s.symbols('mu a alpha S0 r', positive=True)
x=mu*a
psi_plus=alpha*S0*(s.sinh(x)/x)*s.exp(-mu*r)/(4*s.pi*r)
psi_minus=alpha*S0*s.exp(-x)*s.sinh(mu*r)/(4*s.pi*x*r)
assert s.simplify(psi_plus.subs(r,a)-psi_minus.subs(r,a)) == 0
psi_a=alpha*S0*s.exp(-x)*s.sinh(x)/(4*s.pi*mu*a**2)
dplus=s.simplify(s.diff(psi_plus,r).subs(r,a))
dminus=s.simplify(s.diff(psi_minus,r).subs(r,a))
assert s.simplify(dplus+(mu+1/a)*psi_a) == 0
assert s.simplify(dminus-(mu*s.coth(x)-1/a)*psi_a) == 0
jumpr=dplus-dminus
jump=s.simplify(jumpr)
assert s.simplify(jump+alpha*S0/(4*s.pi*a**2)) == 0
avgr=(dplus+dminus)/2
avg=s.simplify(avgr)
assert s.simplify(avg-psi_a/2*(mu*(s.coth(x)-1)-2/a)) == 0
Tjump=(dplus**2-dminus**2)/2
assert s.simplify(Tjump-avgr*jumpr) == 0
Tjump=s.simplify(Tjump)
massless=s.simplify(s.limit(Tjump,mu,0))
assert s.simplify(massless-alpha**2*S0**2/(32*s.pi**2*a**4)) == 0
assert s.simplify(Tjump.subs(alpha,0)) == 0
assert s.simplify(Tjump.subs(S0,0)) == 0

# Matter-exchange and shell-balance order/sign identities.
dp,dpout,sigma,delta_sigma=s.symbols('dp dpout sigma delta_sigma', real=True)
assert s.simplify((dp-dpout-Tjump-2*(sigma+delta_sigma)/a).subs(delta_sigma,-a*Tjump/2)
                  -(dp-dpout-2*sigma/a)) == 0
Tr=s.symbols('Tr', real=True)
psi=s.Function('psi')(r)
assert s.simplify(s.diff(alpha*Tr*psi,r)-alpha*Tr*s.diff(psi,r)) == 0

mp.mp.dps=50
av=mp.mpf('1'); muv=mp.mpf('1'); alphav=mp.mpf('0.2'); Sv=mp.mpf('3')
xv=muv*av
psiv=alphav*Sv*mp.exp(-xv)*mp.sinh(xv)/(4*mp.pi*muv*av**2)
dpv=-(muv+1/av)*psiv
dmv=(muv/mp.tanh(xv)-1/av)*psiv
tv=(dpv**2-dmv**2)/2
fact=alphav**2*Sv**2/(32*mp.pi**2*av**4)
rel=abs(tv-( (dpv+dmv)/2)*(dpv-dmv))/max(mp.mpf(1),abs(tv))
assert rel < mp.mpf('1e-48')
assert mp.isfinite(tv) and tv > 0
print('PASS shell field continuity and derivative jump [psi\'] = -alpha*S0/(4pi*a^2)')
print('PASS averaged-derivative traction identity and massless limit:', s.sstr(massless))
print('PASS corrected tension sign; radiation/alpha-zero exchange controls are algebraic')
print('50-digit sample Trr jump =',mp.nstr(tv,24),'relative factorization residual =',mp.nstr(rel,8))
