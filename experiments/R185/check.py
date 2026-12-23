"""R185. Exact radial controls at fixed entropy and fixed temperature."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


alpha, V, theta, R, A, sigma = sp.symbols("alpha V theta R A sigma", positive=True)
Cb, b = sp.symbols("Cb b", nonnegative=True)
U = alpha*V*theta**4
p = U/(3*V)
S = 4*alpha*V*theta**3/3
Cr = U.diff(theta)

# F01. First law dU=theta dS-p dV. The rigid bath adds no volume term.
equal(Cr, 4*alpha*V*theta**3)
equal(theta*S.diff(theta), Cr)
equal(theta*S.diff(V)-p, U.diff(V))
area = 4*sp.pi*R**2
volume = area*R/3
equal(volume.diff(R), area)
dtheta = -S.diff(V)*area/(S.diff(theta)+Cb/theta)
equal((U.diff(V)*area+(Cr+Cb)*dtheta), -p*area)
equal(sigma*area.diff(R)-p*area, area*(2*sigma/R-p))

# F02. Eliminate heat capacity locally. Its ratio need not be constant.
log_temp = (R*dtheta/theta).subs(Cb, b*Cr).subs(V, volume)
equal(log_temp, -1/(1+b))
log_pressure = theta*p.diff(theta)/p*log_temp
equal(log_pressure, -4/(1+b))
equal(log_pressure.subs(b, 0), -4)
equal(sp.limit(log_pressure, b, sp.oo), 0)
helmholtz = U-theta*S
equal(helmholtz, -p*V)
equal(helmholtz.subs(V, volume).diff(R), -p*area)

# F03. Stiffness is the derivative of the inward load at equilibrium.
chi = sp.symbols("chi", real=True)  # A W'' / sigma
tension = sp.Function("sigma")(R)
pressure = sp.Function("pressure")(R)
inward = area*(2*tension/R-pressure)
stiffness = inward.diff(R).subs({
    tension.diff(R): 2*chi*tension/R,
    pressure.diff(R): log_pressure*pressure/R,
}).subs(pressure, 2*tension/R)
Ueq = 3*volume*2*tension/R
factor = 2*chi-1+4/(1+b)
equal(stiffness, Ueq/R**2*factor)
equal(factor.subs(b, 0), 2*chi+3)
equal(sp.limit(factor, b, sp.oo), 2*chi-1)
equal(factor.diff(b), -4/(1+b)**2)
equal(factor.subs(chi, sp.S.Half-2/(1+b)), 0)
critical = (3+2*chi)/(1-2*chi)  # finite interior crossing for -3/2 < chi < 1/2
equal(factor.subs(b, critical), 0)
equal(factor.subs(chi, -sp.Rational(3, 2)), -4*b/(1+b))
equal(factor.subs(chi, sp.S.Half), 4/(1+b))

# F04. Saturation in a two-sided neighborhood fixes chi=0.
constant = factor.subs(chi, 0)
equal(constant.subs(b, 0), 3)
equal(constant.subs(b, 3), 0)
equal(constant.subs(b, 7), -sp.S.Half)
equal(sp.limit(constant, b, sp.oo), -1)
n, W0, A0 = sp.symbols("n W0 A0", positive=True)  # n <= 1 for the surface bound
wall = W0*(A/A0)**n
equal(A*wall.diff(A)/wall, n)
equal(A*wall.diff(A, 2)/wall.diff(A), n-1)
equal(critical.subs(chi, n-1), (2*n+1)/(3-2*n))

# F05. Photon bath volume 3V0, y=R/R0. Reference entropy S0 is at the
# marginal state. Temperatures scale as S_total^(1/3), loads as S_total^(4/3).
y, amp = sp.symbols("y amp", positive=True)
temp = (4/(y**3+3))**sp.Rational(1, 3)
equal((y**3+3)*temp**3, 4)
energy = amp*(y**3+3)*temp**4+y**2/2  # in units of cavity U0
load = y*temp**4
equal(energy.diff(y), y*(1-amp*load))
equal(load.subs(y, 1), 1)
equal(load.diff(y)/load, 3*(1-y**3)/(y*(y**3+3)))
equal(sp.limit(load, y, 0, dir="+"), 0)
equal(sp.limit(load, y, sp.oo), 0)
# Left branch has negative curvature, right branch positive.
equal(energy.diff(y, 2).subs(amp, 1/load), 3*(y**3-1)/(y**3+3))
equal(constant.subs(b, 3/y**3), 3*(y**3-1)/(y**3+3))
marginal = energy.subs(amp, 1)
equal(marginal.diff(y).subs(y, 1), 0)
equal(marginal.diff(y, 2).subs(y, 1), 0)
equal(marginal.diff(y, 3).subs(y, 1)/6, sp.Rational(3, 8))
equal(load.diff(y, 2).subs(y, 1)/2, -sp.Rational(9, 8))

print("R185 F01–F05: thermal boundaries, stiffness, power laws and photon fold PASS")
