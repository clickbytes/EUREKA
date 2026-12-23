"""R180. Exact moving-volume balances in a planar cut and static sphere."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left-right)
    if error != 0:
        raise AssertionError(error)


# F01. A planar region 0 <= x <= l(t), area A. Only axial fluxes and
# axial momentum stress are nonzero, so there is no lateral traction.
x, t = sp.symbols("x t", real=True)
c, A = sp.symbols("c A", positive=True)
ell = sp.Function("ell", positive=True)(t)
X, shift = [sp.Function(name)(t) for name in ("X", "shift")]
e0, e1, g0, g1, p0, p1 = [sp.Function(name)(t) for name in
                           ("e0", "e1", "g0", "g1", "p0", "p1")]
e, g, stress = e0+e1*x, g0+g1*x, p0+p1*x
S = c**2*g
s, f = e.diff(t)+S.diff(x), g.diff(t)+stress.diff(x)


def volume(expr):
    return A*sp.integrate(expr, (x, 0, ell))


def outward(weight, flux, density):
    # Left face has n=-1, w=0. Right face has n=+1, w=ell'.
    right = (weight*(flux-ell.diff(t)*density)).subs(x, ell)
    left = (weight*flux).subs(x, 0)
    return A*(right-left)


E, P = volume(e), volume(g)
equal(E.diff(t), volume(s)-outward(1, S, e))
equal(P.diff(t), volume(f)-outward(1, stress, g))

# F02. Changing the moving origin must not change the trace.
G = volume((x-X)*g)
source = volume((x-X)*f)
boundary = outward(x-X, stress, g)
trace = E-X.diff(t)*P-G.diff(t)+source-boundary
equal(trace, volume(e-stress))
equal(trace.subs(X, X+shift).doit(), trace)
equal(trace.subs(ell.diff(t), 0),
      (E-X.diff(t)*P-G.diff(t)+source-outward(x-X, stress, 0)).subs(ell.diff(t), 0))

# F03. Assume E nonzero. The quotient rule keeps both weighted terms.
Z = volume(x*e)/E
moment = volume(x*s)-outward(x, S, e)
equal(E*Z.diff(t), c**2*P+moment-Z*E.diff(t))
uniform = {e1: 0, g1: 0, p1: 0}
equal(Z.subs(uniform), ell/2)
equal(outward(x-ell/2, S, e).subs(uniform),
      A*ell*(c**2*g0-e0*ell.diff(t)/2))

# F04. Isolated whole, constant total energy H, signed momentum J along
# one axis. Positive rest mass branch and the null branch are separate.
H, M, dt = sp.symbols("H M dt", positive=True)
J, dG = sp.symbols("J dG", real=True)
V = c**2*J/H
window = (H-V*J)*dt-dG
equal(window+dG, (H**2-c**2*J**2)*dt/H)
equal((window+dG).subs(J**2, (H**2-M**2*c**4)/c**2), M**2*c**4*dt/H)
equal(window.subs({J: 0, dG: 0}), H*dt)
equal(window.subs(J, H/c), -dG)

# F05. Uniform fixed fields and a growing cut. The nonzero momentum
# control keeps all transport terms, including the moment at the moving face.
density, speed = sp.symbols("density speed", positive=True)
fixed = {**uniform, e0: density, g0: density*speed/c**2, p0: density*speed**2/c**2}
equal(E.diff(t).subs(fixed).doit(), A*density*ell.diff(t))
equal(P.diff(t).subs(fixed).doit(), A*density*speed*ell.diff(t)/c**2)
equal(trace.subs(fixed).doit(), A*ell*density*(1-speed**2/c**2))
equal(trace.subs(fixed).subs(speed, 0).doit(), A*ell*density)
equal((Z.diff(t)-c**2*P/E).subs(fixed).doit(), ell.diff(t)/2-speed)

# Static sphere. The ideal shell is a separate surface integral; its
# tangential stress is negative. Its energy W remains unspecified.
R, W = sp.symbols("R W", positive=True)
pressure = sp.symbols("pressure", nonnegative=True)
area = 4*sp.pi*R**2
vol = area*R/3
tension = pressure*R/2
equal(pressure*sp.pi*R**2, 2*sp.pi*R*tension)
equal(pressure*R*area, 3*pressure*vol)
interior = density*vol-pressure*R*area
equal(interior.subs(pressure, density/3), 0)
equal(interior+W+2*area*tension, density*vol+W)
equal(tension.subs(pressure, 0), 0)

print("R180 F01–F05: moving flux, trace, centroid, finite window and cavity PASS")
