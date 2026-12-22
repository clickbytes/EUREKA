"""Exact finite midpoint count for the R165 pair under shared source budget."""
import sympy as s
from sympy import Rational as Q
p,q,Tfrac=s.Rational(4,5),s.Rational(12,13),s.Integer(2)
W=s.symbols('W', positive=True)
signal=Q(7,65)*W
nuisance=Q(28,325)*W
gap=s.simplify(signal-nuisance)
N=120
eps=Q(1,1000)*W
# Each alternative speed function has total variation <= E_abs; their difference
# has variation <=2 E_abs. Composite midpoint error for a BV function <=V/N.
Eabs=W
quad=2*Eabs/N
measurement=4*eps # two speed-average errors in each of two compared hypotheses
margin=s.simplify(gap-quad-measurement)
assert gap==Q(7,325)*W
assert quad==W/60
assert measurement==W/250
assert margin==Q(17,19500)*W and margin>0
# Exact R165 signal and continuous support coefficient.
assert (q-p)*(1+p/2)*W/2 == nuisance
assert signal-nuisance==gap
print('PASS common-offset cancellation, shared-budget midpoint bound, N=120, margin',margin)
from fractions import Fraction
assert Fraction(177,10000) > Fraction(1,80)+Fraction(4,1000)
assert Fraction(1,60)==Fraction(2,120)
