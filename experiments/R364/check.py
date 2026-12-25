"""R364 exact controls. No data are fitted."""
from sympy import symbols, simplify, diff, cosh, sinh, Rational, exp

fa, fb, fc, drift = symbols("fa fb fc drift")
dab, dac = (fa-fb)*drift, (fa-fc)*drift
assert simplify((fa-fc)*dab - (fa-fb)*dac) == 0
x, g, bulk, rate, time = symbols("x g bulk rate time", positive=True)
terms = [(1+sign*x, 1/(bulk*g*(1+sign*x))) for sign in (-1, 1)]
mean = sum(weight*r/2 for weight, r in terms)
assert simplify(bulk*mean - 1/g) == 0
biased = sum(r/2 for _, r in terms)
assert simplify(biased/mean - 1/(1-x*x)) == 0
assert (biased/mean).subs(x, Rational(1,2)).simplify() == Rational(4,3)
eta, reading = symbols("eta reading", real=True)
assert diff(cosh(eta)*reading, eta) == sinh(eta)*reading
survivors = sum(weight*exp(-rate*r*time)/2 for weight, r in terms)
assert simplify(diff(survivors,time).subs(time,0)+rate*mean) == 0
print("PASS R364 scale elimination, census, rejected weights, sensitivity and initial losses")
