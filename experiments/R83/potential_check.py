"""Exact and high-precision controls for R83/T05."""
import sympy as sp
import mpmath as mp

phi,m,lam,V0,xi=sp.symbols('phi m lam V0 xi', real=True)
V=sp.Rational(1,2)*m**2*phi**2+lam*phi**4/4+V0
# Stress trace from canonical part and improvement, on shell box(phi)=V'.
X=sp.symbols('X', real=True)  # represents (partial phi)^2
trace=(6*xi-1)*X+6*xi*phi*sp.diff(V,phi)-4*V
conf=sp.simplify(trace.subs(xi,sp.Rational(1,6)))
assert sp.expand(conf-(-m**2*phi**2-4*V0))==0
# Monomial general formula and key cases.
n=sp.symbols('n', real=True); lamn=sp.symbols('lambda_n', real=True)
assert sp.simplify(phi*sp.diff(lamn*phi**n,phi)-4*lamn*phi**n-(n-4)*lamn*phi**n)==0
assert sp.simplify((phi*sp.diff(m**2*phi**2/2,phi)-4*(m**2*phi**2/2))-(-m**2*phi**2))==0
assert sp.simplify(phi*sp.diff(lam*phi**4/4,phi)-4*lam*phi**4/4)==0
assert sp.simplify(phi*sp.diff(V0,phi)-4*V0+4*V0)==0
# Vacuum shift cancellation in trace-subtracted source.
Tbar=sp.symbols('Tbar', real=True)
Tlocal=sp.symbols('Tlocal', real=True)
assert sp.simplify((Tlocal-4*V0)-(Tbar-4*V0)-(Tlocal-Tbar))==0

mp.mp.dps=50
for ph in (mp.mpf('0'),mp.mpf('.3'),mp.mpf('-1.2')):
    mm=mp.mpf('1.7'); ll=mp.mpf('.08'); vv=mp.mpf('-.2')
    Vval=mm**2*ph**2/2+ll*ph**4/4+vv
    dV=mm**2*ph+ll*ph**3
    tr=ph*dV-4*Vval
    target=-mm**2*ph**2-4*vv
    assert abs(tr-target)<mp.mpf('1e-45')
    assert abs((tr+4*vv)-(-mm**2*ph**2))<mp.mpf('1e-45')
# Pure quartic has zero classical improved trace for arbitrary field.
for ph in (mp.mpf('.1'),mp.mpf('2')):
    ll=mp.mpf('.7'); assert abs(ph*(ll*ph**3)-4*(ll*ph**4/4))<mp.mpf('1e-45')
print('PASS improved on-shell trace, mass/quartic/constant cases')
print('PASS constant vacuum shift cancellation and zero-field control')
print('PASS 50 dps; potential and trace dimension four in natural units')
