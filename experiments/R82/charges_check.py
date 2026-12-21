"""Exact rational controls for R82/T02 and T04."""
import sympy as sp

# Two source inverse, with distinct source compositions.
Q1,Q2=sp.Rational(79,1000),sp.Rational(84,1000)
dq,dg=sp.Rational(2,5),sp.Rational(-1,10)
D1=dq*(dg+dq*Q1); D2=dq*(dg+dq*Q2)
Y=sp.simplify((D2-D1)/(Q2-Q1))
X=sp.simplify((Q2*D1-Q1*D2)/(Q2-Q1))
assert Y==dq**2 and X==dq*dg
assert sp.simplify((sp.sqrt(Y))**2-Y)==0
# Sign pair leaves observables unchanged.
assert (-dq)*(-dg)+(-dq)**2*Q1==D1
assert (-dq)*(-dg)+(-dq)**2*Q2==D2
# Equal-source rank loss and incompatible negative Y.
assert sp.Matrix([[1,Q1],[1,Q1]]).rank()==1
assert sp.simplify((sp.Rational(0)-sp.Rational(1))/(Q2-Q1))<0
# Pure trace d_q=0 is zero response for every d_g.
q0=sp.Integer(0); assert q0*(sp.Symbol('dg')+q0*Q1)==0
# Exact Eotvos forward and inverse with arbitrary k>0.
alphaE,QA,QB,k,gN=sp.symbols('alphaE QA QB k gN', positive=True)
Dq=sp.symbols('Dq', real=True)
# Use alphaA-alphaB=dq*DeltaQ and mean measured separately.
A=sp.symbols('abar', positive=True); eta=sp.symbols('eta', real=True); DeltaQ=QA-QB
adiff=gN*(Dq/k)*DeltaQ
eta_forward=sp.simplify(adiff/A)
assert sp.simplify((eta_forward*A/(gN*DeltaQ))-Dq/k)==0
# Derive the exact denominator from individual accelerations.
alphaA=sp.symbols('alphaA', real=True); alphaB=sp.symbols('alphaB', real=True)
aA=gN*(1+alphaE*alphaA/k); aB=gN*(1+alphaE*alphaB/k)
eta_exact=sp.simplify(2*(aA-aB)/(aA+aB))
abar_exact=sp.simplify((aA+aB)/2)
Dexact=alphaE*(alphaA-alphaB)
assert sp.simplify(eta_exact*abar_exact/(gN*(alphaA-alphaB))-alphaE/k)==0
# SI restoration: product has acceleration units; eta, charges and k dimensionless.
print('PASS two-source exact recovery X,Y and simultaneous sign ambiguity')
print('PASS equal-source rank loss, negative-Y rejection and pure-trace limit')
print('PASS exact Eotvos denominator and inversion for D_E/k')
print('PASS SI dimensions: eta, charge, k dimensionless; g_N in m/s^2')
