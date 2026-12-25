"""Recompute the dimensionless product from Botermann et al., Table I.
Quoted inputs are in MHz. Propagated value assumes diagonal covariance.
"""
from sympy import Rational, sqrt, symbols, simplify

b, f, g = symbols("b f g", positive=True)
a, p = f/(1+b), g/(1-b)
assert simplify(a*p*(1-b*b)-f*g) == 0
assert simplify((p/a).subs(g,f)*(1-b)-(1+b)) == 0
assert simplify((a*p).subs({g:1/f})*(1-b*b)) == 1
antiparallel, parallel, line1, line2 = map(Rational, (
    "384225534.98", "777210326.98", "546455143.0", "546474960.7"))
frequencies = (antiparallel, parallel, line1, line2)
uncertainties = list(map(Rational, ("1.6","1.25",".43",".43")))
product = sqrt(antiparallel*parallel/(line1*line2))
sigma = product*sqrt(sum((s/x)**2 for s,x in zip(uncertainties, frequencies)))/2
print("epsilon x 1e9", ((product-1)*10**9).evalf(12))
print("diagonal standard uncertainty x 1e9", (sigma*10**9).evalf(12))
assert abs((product-1)*10**9 - Rational(15,10)) < Rational(1,20)
assert abs(sigma*10**9 - Rational(23,10)) < Rational(1,20)
print("PASS R386 product, ratio, reciprocal alias and published rounding")
