"""R178. Exact controls for the trace of prescribed timelike point sources."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


# F01. A complete spatial slice removes the unit-normalized spatial delta.
m, c, T, E, hbar, tau, I = sp.symbols("m c T E hbar tau I", positive=True)
v = sp.Matrix(sp.symbols("v1:4", real=True))
gamma = 1/sp.sqrt(1-v.dot(v)/c**2)  # v.v < c^2
U = gamma*sp.Matrix([c, *v])
metric = sp.diag(-1, 1, 1, 1)
tensor = m*c*U*U.T/U[0]
rate = -sp.trace(metric*tensor)
equal(tensor[0, 0], gamma*m*c**2)
equal(rate, m*c**2/gamma)
equal(rate.subs(dict.fromkeys(v, 0)), m*c**2)
# Constant velocity and mass, d^4x=c dt d^3r.
equal(rate*c*T, c*(m*c**2*T/gamma))

# F02. Positive angular phase magnitude. A fixed gap multiplier is a premise.
h = 2*sp.pi*hbar
q = sp.symbols("q", positive=True)
equal(I/hbar, 2*sp.pi*I/h)
equal(q*m*c**2*tau/h, q*(m*c**2*tau/hbar)/(2*sp.pi))
m2, tau2 = sp.symbols("m2 tau2", positive=True)
total = c**2*(m*tau + m2*tau2)
equal(total/h, m*c**2*tau/h + m2*c**2*tau2/h)
equal(total/(c**2*(m+m2))-tau, m2*(tau2-tau)/(m+m2))

# F03. Fixed lab energy and direction, 0 < mc^2 <= E.
mu = m*c**2/E
speed = c*sp.sqrt(1-mu**2)
momentum = E*speed/c**2
P = sp.Matrix([E/c, momentum, 0, 0])
fixed = c**2*P*P.T/E
equal(fixed[0, 0], E)
equal(-sp.trace(metric*fixed), E*mu**2)
equal(sp.sqrt(1-speed**2/c**2), mu)
equal(sp.limit(speed, m, 0, dir="+"), c)
equal(sp.limit(mu, m, 0, dir="+"), 0)
equal(sp.limit(E*mu**2, m, 0, dir="+"), 0)
equal((E-momentum*speed).subs(m, 0), 0)  # phase derivative on the ray
equal(sp.limit(gamma*m*c**2, m, 0, dir="+"), 0)  # fixed timelike v
equal(sp.limit(rate/m, m, 0, dir="+"), c**2/gamma)

# F04. The bounding constant masses realize both uncapped durations.
lo, hi = sp.symbols("lo hi", positive=True)  # lo <= hi
for mass in (lo, hi):
    duration = I/(mass*c**2)
    equal(mass*c**2*duration, I)
# For an admissible tau <= T, these controls realize I with no fixed endpoint.
mass = I/(c**2*tau)
speed2 = c**2*(1-tau**2/T**2)
equal(T*sp.sqrt(1-speed2/c**2), tau)
equal(mass*c**2*tau, I)
equal(speed2.subs(tau, T), 0)

# F05. D = displacement magnitude, D < cT, tau <= straight duration.
D = sp.symbols("D", nonnegative=True)
cap2 = T**2-D**2/c**2
transverse2 = c**2*(cap2-tau**2)/T**2
plus = sp.Matrix([D/T, sp.sqrt(transverse2), 0])
minus = sp.Matrix([D/T, -sp.sqrt(transverse2), 0])
for leg in (plus, minus):
    equal(leg.dot(leg), speed2)
    equal(T*sp.sqrt(1-leg.dot(leg)/c**2)/2, tau/2)
for component in ((plus+minus)*T/2-sp.Matrix([D, 0, 0])):
    equal(component, 0)
equal(transverse2.subs(tau, sp.sqrt(cap2)), 0)
equal(cap2.subs(D, c*T), 0)
equal(cap2.subs(D, 2*c*T), -3*T**2)

# Same I and T at D=0 with two distinct constant masses: rest versus
# two opposite legs with speed sqrt(3)c/2 and twice the rest mass.
equal(2*m*c**2*T*sp.sqrt(1-sp.Rational(3, 4)), m*c**2*T)

# Constant E and m fix tau from I,T,E. Prescribed mass changes break this.
equal((mu*T)**2, (E*mu**2*T)*T/E)
# Reversed equal-duration legs give zero displacement. mu is now mc^2/E
# per leg. Both schedules below use the same T,E and mass interval.
for halves, expected in [((5, 5), 5), ((1, 7), 4)]:
    fractions = [sp.Rational(n, 7) for n in halves]
    equal(sum(fractions)*T/2, expected*T/7)
    equal(sum(r**2 for r in fractions)*E*T/2, 25*E*T/49)

print("R178 F01–F05: point trace, phase, null limit, duration and endpoint controls PASS")
