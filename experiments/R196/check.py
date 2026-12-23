"""R196. Exact common-factor and independent-channel controls."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. A time fraction p at (high,b) and the complement at (low,a).
a, b, low, high, p, k = sp.symbols("a b low high p k", positive=True)
mean = p*b+(1-p)*a
mass = p*high+(1-p)*low
first = p*high*b+(1-p)*low*a
second = p*high*b**2+(1-p)*low*a**2
equal(high*b/high, b)
equal(first-mass*mean, p*(1-p)*(high-low)*(b-a))
equal(first/mass-mean, (first-mass*mean)/mass)
equal(first.subs(b, a)/mass, a)
equal(first.subs(high, low)/low, mean)

# F02. Change the dwell fraction to its weighted value. The three
# normalized signal ratios are unchanged under a constant common gain.
w = p*high/mass
equal(first/mass, w*b+(1-w)*a)
equal(second/mass, w*b**2+(1-w)*a**2)
equal(second/mass-(first/mass)**2, w*(1-w)*(b-a)**2)
equal((k*mass)*(k*second)/(k*first)**2, mass*second/first**2)

# F03. Chord gap on each side of the mean and exact optimizing square.
v, m, L, U = sp.symbols("v m L U", positive=True)
chord = (high-m)*(v-low)/(high-low)
equal(chord-(v-m), (m-low)*(high-v)/(high-low))
equal(chord.subs(v, low), 0)
equal(chord.subs(v, high), high-m)
# L and U are the positive square roots of the multiplier endpoints.
factor = (U-L)/(U+L)
bound = (U**2-m)*(m-L**2)/(m*(U**2-L**2))
equal(factor-bound, (m-U*L)**2/(m*(U**2-L**2)))
extremum = {p: L/(L+U), low: L**2, high: U**2}
equal(mass.subs(extremum), L*U)
equal((first/mass-mean).subs(extremum), (b-a)*factor)

# F04. Reversing the association reverses the bias.
R = sp.Rational
for sign in (1, -1):
    case = {a: 1-sign*sp.S.Half, b: 1+sign*sp.S.Half, low: 1, high: 4}
    equal((first/mass-mean).subs(case).subs(p, R(1, 3)), sign*R(1, 3))
    same = {**case, p: R(1, 5)}
    for signal, value in [(mass, R(8, 5)), (first, R(8, 5)), (second, 2)]:
        equal(signal.subs(same), value)
    equal((first/mass-mean).subs(same), sign*R(3, 10))
eps = sp.symbols("eps", positive=True)
drift = (sp.sqrt(1+eps)-1)/(sp.sqrt(1+eps)+1)
equal(sp.simplify(drift-eps/(sp.sqrt(1+eps)+1)**2), 0)
equal(sp.limit(drift/eps, eps, 0, dir="+"), sp.Rational(1, 4))

# F05. Independent gains in [1,4] can hide variation, or fake it at x=1.
for x in (sp.S.Half, sp.S.One):
    for power in (0, 1, 2):
        gain = x**(-power)
        require(1 <= gain <= 4)
        equal(gain*x**power, 1)
# Constant x=1 with scale factors (1,1,5/4) mimics equal dwells
# at x=1/2 and x=3/2 with shared unit multiplier.
for power, gain in enumerate((1, 1, R(5, 4))):
    equal(gain, (sp.S.Half**power+R(3, 2)**power)/2)
print("R196 F01–F05: common weighting, sharp bias, opposite signs and false variance PASS")
