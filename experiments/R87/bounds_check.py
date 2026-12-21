"""Exact and high precision controls for R87/T03 pressure contrast bounds."""
import mpmath as mp
import sympy as s

mu, a, Ei, Es, p = s.symbols("mu a Ei Es p", positive=True)
x = mu*a
V = 4*s.pi*a**3/3
h = s.sinh(x)/x
B = 4*s.pi*(a*s.cosh(x)/mu**2-s.sinh(x)/mu**3)
C = s.simplify(3*B-4*s.pi*a**3*h)
Cclosed = 4*s.pi*a**3*(3*x*s.cosh(x)-(x**2+3)*s.sinh(x))/x**3
assert s.simplify(C-Cclosed) == 0
z0 = s.symbols("z0", positive=True)
assert s.simplify(s.diff(z0*s.cosh(z0)-s.sinh(z0), z0)-z0*s.sinh(z0)) == 0

Qp = s.simplify((-Ei/V+3*p)*B+(-Es-4*s.pi*p*a**3)*h)
Qzero = s.simplify(Qp.subs(p, 0))
assert s.simplify(Qp-(Qzero+p*C)) == 0
assert s.simplify(s.limit(C, mu, 0)) == 0
assert s.simplify(s.limit(Qp, mu, 0)+(Ei+Es)) == 0
z = s.symbols("z", positive=True)
seriesC = s.series(C/(4*s.pi*a**3), mu, 0, 6).removeO().subs(mu, z/a)
assert s.simplify(seriesC-(-z**2/s.Integer(15)-z**4/s.Integer(210))) == 0

p_i = 3*Ei/(4*s.pi*a**3)
p_s = Es/(2*s.pi*a**3)
pstar = s.Min(p_i, p_s)
# At fixed E, the minimum of the two linear caps is maximized at equality.
E = s.symbols("E", positive=True)
Eistar, Esstar = 2*E/5, 3*E/5
assert s.simplify(p_i.subs(Ei, Eistar)-p_s.subs(Es, Esstar)) == 0
assert s.simplify(p_i.subs(Ei, Eistar)-3*E/(10*s.pi*a**3)) == 0

# Sharp endpoint difference, zero energy components, and zero range.
p1, p2 = s.symbols("p1 p2", nonnegative=True)
assert s.simplify((Qp.subs(p, p2)-Qp.subs(p, p1))-(p2-p1)*C) == 0
Q0limit = s.limit(Qp, mu, 0)
assert s.simplify(Q0limit.subs(p,p2)-Q0limit.subs(p,p1)) == 0
assert s.simplify((p_i.subs(Ei, 0))) == 0
assert s.simplify((p_s.subs(Es, 0))) == 0

# Large-range asymptotic of C and attenuated exterior field at r>a.
r, g, d = s.symbols("r g d", positive=True)
expanded_attenuated = -2*s.pi*a**2*s.exp(-mu*d)*(1-3/x+3/x**2-s.exp(-2*x)*(1+3/x+3/x**2))
assert s.simplify(s.expand(C*s.exp(-mu*(a+d))*mu).rewrite(s.exp)-expanded_attenuated)==0
assert s.limit(s.exp(-mu*d),mu,s.oo)==0
assert s.limit(1-3/x+3/x**2,mu,s.oo)==1

# Fifty-digit numerical cross-check for the energy split and attenuation.
mp.mp.dps = 50
av, Ev, muv, rv = map(mp.mpf, ("1", "1", "10", "2"))
xv = muv*av
Cv = 4*mp.pi*av**3*(3*xv*mp.cosh(xv)-(xv*xv+3)*mp.sinh(xv))/(xv**3)
pmax = 3*Ev/(10*mp.pi*av**3)
dpsi = pmax*abs(Cv)*mp.exp(-muv*rv)/(4*mp.pi*rv)
assert dpsi > 0 and dpsi < mp.mpf("1e-4")
print("PASS exact Yukawa ball/shell pressure coefficient and affine contrast")
print("PASS sharp p interval and maximizing fixed-energy split Ei/E=2/5, Es/E=3/5")
print("PASS mu=0, zero Ei/Es and small-range quadratic suppression")
print("50-digit sample: C(mu a=10)=", mp.nstr(Cv, 20), "attenuated |dpsi| at r=2a=", mp.nstr(dpsi, 12))

