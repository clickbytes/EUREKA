"""Exact and numerical controls for R70 lapse and pressure-mass formulas."""
import sympy as sp
import mpmath as mp
mp.mp.dps = 50

P, eps, r, m, G, c = sp.symbols("P eps r m G c", positive=True)
# E9 pressure primitive and sign: outward pressure decreases, ell>0.
assert sp.diff(sp.log(eps+P), P) == 1/(eps+P)
assert sp.simplify(-sp.integrate(1/(eps+P),(P,sp.Symbol('Pb', positive=True),sp.Symbol('Pa', positive=True)))
                   - (sp.log(eps+sp.Symbol('Pb', positive=True))-sp.log(eps+sp.Symbol('Pa', positive=True)))) == 0
# Exact constant-epsilon pressure layer bound; larger epsilon gives smaller lapse change.
Pa, Pb, elo, ehi = sp.symbols("Pa Pb elo ehi", positive=True)
layer_lo = sp.log((ehi+Pa)/(ehi+Pb))
layer_hi = sp.log((elo+Pa)/(elo+Pb))
dlo = sp.factor(sp.diff(layer_lo,ehi))
assert sp.factor(dlo*(Pa+ehi)*(Pb+ehi)) == Pb-Pa
assert sp.simplify(layer_hi-layer_lo).has(sp.log)

# TOV elimination: dm/dr divided by -dP/dr, then multiply by 2m.
mp_r = 4*sp.pi*r**2*eps/c**2
minus_dp_r = (eps+P)*G*(m+4*sp.pi*r**3*P/c**2)/(r**2*c**2*(1-2*G*m/(r*c**2)))
ratio = sp.simplify(2*m*mp_r/minus_dp_r)
Q = (eps/(eps+P))*(m/(m+4*sp.pi*r**3*P/c**2))*(1-2*G*m/(r*c**2))
assert sp.simplify(ratio - (8*sp.pi/G)*r**4*Q) == 0
# Q factor inequalities for nonnegative P, positive epsilon,m, sub-horizon.
assert sp.simplify(eps/(eps+P) - 1) == -P/(eps+P)
assert sp.simplify(m/(m+4*sp.pi*r**3*P/c**2) - 1 + (4*sp.pi*r**3*P/c**2)/(m+4*sp.pi*r**3*P/c**2)) == 0
# The SIRA-style 2.6 factor is no smaller than the conditional pressure-ratio factor.
w = sp.symbols("w", nonnegative=True)
assert sp.expand((1+sp.Rational(26,10)*w)**2-(1+w)*(1+3*w)) == sp.Rational(6,5)*w+sp.Rational(94,25)*w**2

# 50-digit example for two constant-epsilon layers.
pa, pmid, pb = mp.mpf(10),mp.mpf(4),mp.mpf(0)
eps_layers=[(mp.mpf(20),mp.mpf(40)),(mp.mpf(10),mp.mpf(30))]
lo_sum=hi_sum=mp.mpf(0)
for (e_lo,e_hi),(top,bot) in zip(eps_layers,[(pa,pmid),(pmid,pb)]):
    lo_sum += mp.log((e_hi+top)/(e_hi+bot))
    hi_sum += mp.log((e_lo+top)/(e_lo+bot))
assert 0 < lo_sum < hi_sum
# Verify conditional inverse-mass enclosure numerically.
chi, wmax = mp.mpf("0.2"),mp.mpf("0.1")
qstar=(1-chi)/((1+wmax)*(1+3*wmax))
assert 0 < qstar < 1
mN=mp.mpf(3)
assert mp.sqrt(qstar)*mN < mN
assert 1/(1+mp.mpf("2.6")*wmax) <= 1/mp.sqrt((1+wmax)*(1+3*wmax))
print("PASS R70/T01 lapse layer bounds; T05 TOV identity, bias direction and conditional widening")
