"""R195. Exact reciprocal bounds with proper and laboratory dwell controls."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


# F01. Calibrated cycle ratios normalized to the power-one channel.
mu, V, a, b, z, E, c, T = sp.symbols("mu V a b z E c T", positive=True)
X, Y = 1/mu, (mu**2+V)/mu
equal(1/X, mu)
equal(Y/X-1/X**2, V)
mass = z*E/c**2
gamma = E/(mass*c**2)
equal(1/gamma, z)
equal(mass*c**2/gamma, E*z**2)  # trace per laboratory second

# F02. Band bound, contacts and constant cases.
equal((z-a)*(b-z), -z**2+(a+b)*z-a*b)
equal(-(mu**2+V)+(a+b)*mu-a*b, (mu-a)*(b-mu)-V)
vmax = (mu-a)*(b-mu)
upper_node = mu+V/(mu-a)
lower_node = mu-V/(b-mu)
equal(upper_node.subs(V, vmax), b)
equal(lower_node.subs(V, vmax), a)
equal(vmax.subs({mu: a, b: a}), 0)
equal(1/(1/mu), mu)

# F03. Sign of e-z gives the two opposite one-sided bounds.
e, t = sp.symbols("e t", positive=True)
poly = (z**2-(e+2*t)*z+2*e*t+t**2)/(e*t**2)
equal(1/z-poly, (e-z)*(z-t)**2/(e*t**2*z))
for edge, node in [(a, upper_node), (b, lower_node)]:
    average = (mu**2+V-(edge+2*node)*mu+2*edge*node+node**2)/(edge*node**2)
    equal(average, (edge+node-mu)/(edge*node))

l, h = sp.symbols("l h", positive=True)  # l < mu < h
wl, wh = (h-mu)/(h-l), (mu-l)/(h-l)
equal(wl+wh, 1)
equal(wl*l+wh*h, mu)
equal(wl*(l-mu)**2+wh*(h-mu)**2, (mu-l)*(h-mu))
H = wl/l+wh/h
equal(H, (l+h-mu)/(l*h))
r = 1/H
lab_l, lab_h = r*wl/l, r*wh/h
equal(lab_l+lab_h, 1)
equal(lab_l*l+lab_h*h, r)
equal(lab_l*l**2+lab_h*h**2, r*mu)
Hmax = sp.cancel(H.subs({l: a, h: upper_node}))
Hmin = sp.cancel(H.subs({l: lower_node, h: b}))
equal(Hmax.subs(V, vmax), Hmin.subs(V, vmax))
equal(Hmax.subs(V, 0), 1/mu)
equal(Hmin.subs(V, 0), 1/mu)
low, high, target = sp.symbols("low high target", positive=True)
mix = (target-low)/(high-low)  # strict interior variance only
equal(mix*high+(1-mix)*low, target)

# F04. Audited two-mass schedules, including the rest node z=1.
R = sp.Rational
case = {a: R(1, 4), b: 1, mu: R(5, 8), V: R(1, 16)}
equal(upper_node.subs(case), R(19, 24))
equal(lower_node.subs(case), R(11, 24))
for left, right, wp, tp, duration in [
        (R(1, 4), R(19, 24), 4, 38, R(19, 40)),
        (R(11, 24), 1, 9, 54, R(11, 20))]:
    pair = {l: left, h: right, mu: case[mu]}
    equal(((mu-l)*(h-mu)).subs(pair), case[V])
    equal(wl.subs(pair), R(wp, 13))
    equal(lab_l.subs(pair), R(tp, 65))
    equal(r.subs(pair), duration)
    trace = (lab_l*l**2+lab_h*h**2).subs(pair)
    equal(trace/case[mu], duration)
    minus_one_to_one = H.subs(pair)/case[mu]
    equal(X.subs(case)/minus_one_to_one, duration)

# F05. Same constant normalized signal for two different laboratory speeds
# if the response is independent of z, or if the fixed-E premise is dropped.
reference_mass = sp.symbols("reference_mass", positive=True)
for boost in (sp.S.One, sp.Integer(2)):
    proper = T/boost
    energy = boost*reference_mass*c**2
    equal(reference_mass*c**2/energy, proper/T)
    equal(proper/proper, 1)
require(T/2 < T)
print("R195 F01–F05: reciprocal bounds, dwell conversion and point trace controls PASS")
