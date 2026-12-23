"""R186. Exact checks for a receiver absorbing a cap-limited photon packet."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


def require(condition):
    if not condition:
        raise AssertionError("failed exact comparison")


U, W = sp.symbols("U W", positive=True)
P, Q = sp.symbols("P Q", nonnegative=True)
E = sp.sqrt(U**2+P**2)
mu, t, rho = sp.symbols("mu t rho", real=True)
D = Q*(2*U+Q)

# F01. rho is the magnitude of the transverse mean. All momenta include c.
gain = (E+W)**2-(P+W*t)**2-W**2*rho**2-U**2
equal(gain, 2*W*(E-P*t)+W**2*(1-t**2-rho**2))
equal((U+Q)**2-U**2, D)
equal(gain.subs(W, 0), 0)
equal(gain.subs({P: 0, t: 0, rho: 0}), 2*W*U+W**2)
equal(gain.subs({P: 0, t: 1, rho: 0}), 2*W*U)
equal((E-P)*(E+P), U**2)

# F02. At fixed t, two opposite transverse components span 0<=rho<=h.
# h=0 is an axial ray. The nonnegative terms below prove the lower bound.
h = sp.sqrt(1-t**2)
weight = (1+rho/h)/2
equal(weight*h-(1-weight)*h, rho)
equal(h**2+t**2, 1)
low = 2*W*(E-P)
equal(gain-low, 2*P*W*(1-t)+W**2*(1-t**2-rho**2))
equal(gain.subs({rho: 0, t: 1}), low)
equal(gain.subs({rho: 0, t: -1}), 2*W*(E+P))

# F03. Axial means from t_star to 1 interpolate all gains.
axial = gain.subs(rho, 0)
recoil = 2*W*(E-P*mu)+(1-mu**2)*W**2
stop = (E+W)**2-U**2
equal(axial.subs(t, mu), recoil)
equal(axial.subs(t, -P/W), stop)
equal(stop-gain, (P+W*t)**2+W**2*rho**2)
equal(recoil-gain, W*(t-mu)*(2*P+W*(t+mu))+W**2*rho**2)
equal(axial.diff(t), -2*W*(P+W*t))
target = (sp.sqrt((E+W)**2-(U+Q)**2)-P)/W
equal(axial.subs(t, target), D)
tstar = sp.symbols("tstar", real=True)
forward = (t-tstar)/(1-tstar)  # tstar < 1, otherwise only a forward ray
equal(forward+(1-forward)*tstar, t)

# F04. Stable positive root. The unconstrained stop inverse requires
# positive W and P+mu*W<=0, not just a real radical.
B, C = sp.symbols("B C", positive=True)
root = D/(B+sp.sqrt(B**2+C*D))
equal(2*B*root+C*root**2, D)
equal(root.subs(C, 0), D/(2*B))
equal(root.subs(Q, 0), 0)
equal(root.diff(Q), (U+Q)/sp.sqrt(B**2+C*D))
equal(low.subs(W, D/(2*(E-P))), D)
equal(stop.subs(W, U+Q-E), D)
equal(recoil.subs(mu, 1), low)
equal(recoil.subs(mu, -1), 2*W*(E+P))
equal(stop.subs(P, 0).subs(W, Q), D)
equal(recoil.subs({mu: 0, P: 0}).subs(W, Q), D)
# For mu<0 and P>0, the envelope and its slope agree at the switch.
switch = -P/mu
equal((stop-recoil).subs(W, switch), 0)
equal((stop.diff(W)-recoil.diff(W)).subs(W, switch), 0)

# F05. W in joules. Fixed momentum requires t=0; matching speed requires
# t=P/E. For a single head-on photon the cap must include mu=-1.
same_p = sp.sqrt((U+Q)**2+P**2)-E
same_v = E*Q/U
head = D/(2*(E+P))
equal(axial.subs({t: 0, W: same_p}), D)
equal(axial.subs({t: P/E, W: same_v}), D)
equal(axial.subs({t: -1, W: head}), D)
equal((P+same_v*P/E)/(E+same_v), P/E)
example = {U: 4, P: 3, Q: 1}
equal(E.subs(example), 5)
equal(D.subs(example), 9)
equal(head.subs(example), sp.Rational(9, 16))
equal(same_p.subs(example), sp.sqrt(34)-5)
equal(same_v.subs(example), sp.Rational(5, 4))
require(head.subs(example) < same_p.subs(example) < same_v.subs(example))
equal((D/(2*(E-P))).subs(example), sp.Rational(9, 4))
# Concrete switch for unrestricted directions: W=3, Q=4, then W=4, Q=5.
for w, q in [(3, 4), (4, 5)]:
    controls = {U: 4, P: 3, W: w, Q: q, mu: -1}
    equal((stop-D).subs(controls), 0)
    require((P+mu*W).subs(controls) <= 0)

print("R186 F01–F05: packet invariant, cap extrema, inverse and transfer controls PASS")
