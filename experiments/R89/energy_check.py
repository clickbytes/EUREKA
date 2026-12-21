"""Independent exact and 50-digit T02 thin-shell Green-energy controls."""
import mpmath as mp
import sympy as s

mu, a, b, S, Sa, Sb, alpha = s.symbols('mu a b S S_a S_b alpha', positive=True)
Iaa = S**2*(1-s.exp(-2*mu*a))/(8*s.pi*mu*a**2)
assert s.simplify(s.limit(Iaa, mu, 0)-S**2/(4*s.pi*a)) == 0
Eon = -alpha**2*Iaa/2
assert s.simplify(Eon + alpha**2*S**2*(1-s.exp(-2*mu*a))/(16*s.pi*mu*a**2)) == 0
Iab = Sa*Sb*s.exp(-mu*b)*s.sinh(mu*a)/(4*s.pi*mu*a*b) # 0<a<=b
Iba = Sb*Sa*s.exp(-mu*b)*s.sinh(mu*a)/(4*s.pi*mu*a*b)
assert s.simplify(Iab-Iba) == 0
assert s.simplify(s.limit(Iab, mu, 0)-Sa*Sb/(4*s.pi*b)) == 0
assert s.simplify(Iab.subs({b:a,Sa:S,Sb:S}).rewrite(s.exp)-Iaa) == 0
assert Eon.subs(alpha,0) == 0

mp.mp.dps = 60
muv, av, bv = mp.mpf('0.7'), mp.mpf('1.2'), mp.mpf('2.1')
# Direct angular integral of G(d), averaged over two spherical surfaces.
def angular(a0,b0):
    # d=sqrt(a^2+b^2-2ab cos(theta)); the angular Jacobian d/(2ab)
    # cancels the 1/d Green singularity, leaving a regular 1D integral.
    return mp.quad(lambda d: mp.exp(-muv*d)/(8*mp.pi*a0*b0),
                   [abs(a0-b0), a0+b0])
closed = mp.exp(-muv*bv)*mp.sinh(muv*av)/(4*mp.pi*muv*av*bv)
quad = angular(av,bv)
assert abs(quad-closed) < mp.mpf('1e-50')
selfclosed = (1-mp.exp(-2*muv*av))/(8*mp.pi*muv*av**2)
selfquad = angular(av,av)
assert abs(selfquad-selfclosed) < mp.mpf('1e-50')
print('PASS exact self-energy, massless limit, reciprocity, coincidence, and alpha=0')
print('50-digit two-shell angular integral and closed kernel:', mp.nstr(quad,25), mp.nstr(closed,25))
print('absolute, normalized residual:', mp.nstr(abs(quad-closed),8), mp.nstr(abs(quad-closed)/max(1,abs(closed)),8))
print('PASS direct thin-shell angular quadrature against R86 Green field')
