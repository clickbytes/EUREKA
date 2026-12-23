"""R175. Exact controls for prescribed local scalar rates and low-speed probes."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left-right)
    if error != 0:
        raise AssertionError(error)


def slope(f, variable):
    return sp.diff(f, variable)/f


# F01. Check both derivatives, including an independently changing common scale.
z, t = sp.symbols("z t", real=True)
c, scale = sp.symbols("c scale", positive=True)
a, b, d, e = sp.symbols("a b d e", nonnegative=True)
L, x = [sp.Function(name, positive=True)(z, t) for name in ("L", "x")]
gA, gB = a+b*x, d+e*x  # assume both strictly positive
mA, mB = L*gA/c**2, L*gB/c**2
mu = b*x/gA-e*x/gB
for var in (z, t):
    equal(slope(mA, var), slope(L, var)+b*x/gA*slope(x, var))
    equal(slope(mA/mB, var), mu*slope(x, var))
equal(mu.subs({d: scale*a, e: scale*b}), 0)
equal(mu.subs({b: 0, e: 0}), 0)

# F02. q is the probe speed. Total derivative along its trajectory.
q, acc = sp.symbols("q acc", real=True)
m = sp.Function("m", positive=True)(z, t)


def along(expr):
    return expr.diff(t)+q*expr.diff(z)+acc*expr.diff(q)


lag = m*(q**2/2-c**2)
momentum = lag.diff(q)
EL = along(momentum)-lag.diff(z)
equal(EL, m*acc+q*m.diff(t)+(q**2/2+c**2)*m.diff(z))
on_shell = sp.solve(EL, acc)[0]
equal(on_shell.subs(q, 0), -c**2*slope(m, z))
equal(on_shell.subs(m, scale).doit(), 0)
energy = q*momentum-lag
equal(energy, m*(q**2/2+c**2))
power = along(energy).subs(acc, on_shell)
equal(power, -lag.diff(t))
equal(power.subs(m.diff(t), 0), 0)

# F03. Assume an independent positive ratio law S(x) with all else fixed.
S = sp.Function("S", positive=True)(x)
kappa = x*slope(S, x)
delta = -c**2*(slope(mA, z)-slope(mB, z))
equal(delta, -c**2*mu*slope(x, z))
equal(kappa*delta+c**2*mu*slope(S, z), 0)
equal(delta, -c**2*slope(scale*mA/mB, z))
equal(slope(x**2, z), 2*slope(x, z))  # mismatch when mA/mB=x
equal(slope(sp.S.One, z), 0)  # blind gap ratio

# F04. mA/mB=x, proportional rates. Gradients are taken before path sampling.
U, omega, lam = sp.symbols("U omega lam", real=True)
uniform = sp.exp(omega*t)
tilted = sp.exp(omega*t+lam*(z-U*t))
equal(tilted.subs(z, U*t), uniform)
equal(-c**2*slope(uniform, z), 0)
equal(-c**2*slope(tilted, z), -c**2*lam)
equal(slope(tilted, t)+U*slope(tilted, z), omega)
equal(slope(tilted, t).subs(omega, lam*U), 0)
equal(tilted.subs({omega: 0, U: 0, z: 0}), 1)

# F05. Two signed velocities at one event, common partial derivatives.
V, T, G = sp.symbols("V T G", real=True)
r, s = T+U*G, T+V*G
equal((s-r)/(V-U), G)  # distinct speeds only
equal((V*r-U*s)/(V-U), T)
equal((r-s.subs(V, -U))/(2*U), G)  # U != 0
equal(s.subs(V, U), r)
equal((T-U*lam)+U*(G+lam), r)  # repeated speed leaves G free
equal((s-r).subs(G, 0), 0)
eps1, eps2 = sp.symbols("eps1 eps2", nonnegative=True)
# Both endpoints of the independent additive slope-error budget.
for sign in (-1, 1):
    measured = ((s+sign*eps2)-(r-sign*eps1))/(V-U)
    equal(measured-G, sign*(eps1+eps2)/(V-U))

print("R175 F01–F05: common scale, action, response mismatch, path ambiguity and slopes PASS")
