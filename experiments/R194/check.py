"""R194. Exact finite-window, bin error and dense-reference controls."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


# F01. A unit grid cell after rescaling. Single, double and reversed cycles.
s = sp.symbols("s", real=True)
d, c, h, T = sp.symbols("d c h T", positive=True)  # 0 < d < 1 on unit baseline
one = 1+d*sp.sin(2*sp.pi*s)
two = one.subs(s, 2*s)
reverse = one.subs(s, 1-s)
equal(two.subs(s, s+sp.S.Half), two)
equal(reverse, 2-one)
equal(one.subs(s, sp.Rational(1, 4))-two.subs(s, sp.Rational(1, 4)), d)
for pulse in (one, two, reverse):
    equal(pulse.subs(s, 0), 1)
    equal(pulse.subs(s, 1), 1)
    equal(sp.integrate(pulse**2, (s, 0, 1)), 1+d**2/2)

equal(2*sp.integrate(one, (s, 0, sp.S.Half)), 1+2*d/sp.pi)
equal(2*sp.integrate(two, (s, 0, sp.S.Half)), 1)

# F02. F is a primitive of an arbitrary continuous response to one pulse.
# Each compressed copy spans [0,1] in its own local parameter.
F = sp.Function("F")
single = h*(F(1)-F(0))
double = 0
for j in (0, 1):
    local = 2*s-j
    part = h*(F(local.subs(s, sp.Rational(j+1, 2)))-
              F(local.subs(s, sp.Rational(j, 2))))/local.diff(s)
    equal(part, single/2)
    double += part
equal(double, single)

# F03. t is a fixed offset in [0,h] with both endpoints allowed.
K, t, v = sp.symbols("K t v", nonnegative=True)
mean_distance = (sp.integrate(t-v, (v, 0, t))+sp.integrate(v-t, (v, t, h)))/h
bound = K*(t**2+(h-t)**2)/(2*h)
equal(K*mean_distance, bound)
equal(K*h/2-bound, K*t*(h-t)/h)
equal(bound.subs(t, 0), K*h/2)
equal(bound.subs(t, h), K*h/2)
equal(bound.subs(t, h/2), K*h/4)
equal(bound.subs(K, 0), 0)
equal(sp.limit(bound.subs(t, s*h), h, 0, dir="+"), 0)
for sign in (-1, 1):
    mean = (sp.integrate(c+sign*K*(t-v), (v, 0, t)) +
            sp.integrate(c+sign*K*(v-t), (v, t, h)))/h
    equal(mean-c, sign*bound)

# Opposite ramps have equal means and differ by Kh at the right edge.
pair_difference = 2*K*(v-h/2)
equal(sp.integrate(pair_difference, (v, 0, h)), 0)
equal(pair_difference.subs(v, h), K*h)

# F04. Derivatives of paired cumulative readings versus the path label s.
g, relative = sp.symbols("g relative", positive=True)
A = g*T*s
B = g*T*sp.integrate(one, (s, 0, s))
equal(A.subs(s, 1)/T, g)
equal(B.diff(s)/A.diff(s), one)
equal((relative*B).diff(s)/A.diff(s), relative*one)
# Without labels, different positive histories can give the same unlabelled
# B range [0,T]. The reference A distinguishes their slopes.
phi = s+(s-s**2)/2
equal(phi.subs(s, 0), 0)
equal(phi.subs(s, 1), 1)
equal(phi.diff(s), sp.Rational(3, 2)-s)

# F05. Two different continuous branches produce identical local responses.
equal((one-1)**2, (reverse-1)**2)
plus = 1+d*sp.sin(sp.pi*s)**2
minus = 2-plus
equal(1+(plus-1)**2, 1+(minus-1)**2)
equal((plus-minus).subs(s, sp.S.Half), 2*d)
for endpoint in (0, 1):
    equal(plus.subs(s, endpoint), minus.subs(s, endpoint))

print("R194 F01–F05: grid ambiguity, compressed copies, sharp error and dense data PASS")

# Review correction. A single bin can conceal a difference even at K=8.
def average(n, j):
    angle = sp.pi*n/4
    return 1+(sp.cos(j*angle)-sp.cos((j+1)*angle))/(2*angle)


for n in (2, 4):
    equal(average(n, 0), 1+1/sp.pi)
equal(average(2, 1)-average(4, 1), 2/sp.pi)
print("R194 F01 eight-bin correction PASS")
