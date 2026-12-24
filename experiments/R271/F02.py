"""F02: incoming waves, absorption, and a charge that accelerates without radiating."""
import sympy as sp

k, R = sp.symbols("k R", positive=True)
ret, adv = sp.exp(sp.I*k*R)/R, sp.exp(-sp.I*k*R)/R
diss = lambda g: sp.simplify(sp.im(g.rewrite(sp.cos)))    # dissipative part
assert sp.simplify(diss(ret) - sp.sin(k*R)/R) == 0
assert sp.simplify(diss((ret + adv)/2)) == 0              # time-symmetric: no net loss
assert sp.simplify(diss(adv) + diss(ret)) == 0            # advanced: gain
assert diss(ret) != 0

# driven dipole in a standing wave
t, w, d0, E0, e0, c = sp.symbols("t omega d0 E0 epsilon0 c", positive=True)
d = d0*sp.cos(w*t)
T = 2*sp.pi/w
prad = sp.integrate(sp.diff(d, t, 2)**2/(6*sp.pi*e0*c**3), (t, 0, T))/T
pin = sp.integrate(sp.diff(d, t)*(-E0*sp.sin(w*t)), (t, 0, T))/T
assert sp.simplify(pin - w*d0*E0/2) == 0
assert sp.simplify(prad - w**4*d0**2/(12*sp.pi*e0*c**3)) == 0
thr = sp.solve(sp.Eq(prad, pin), E0)[0]
assert sp.simplify(thr - w**3*d0/(6*sp.pi*e0*c**3)) == 0
assert sp.simplify((prad - pin).subs(E0, 2*thr)) != 0 and sp.simplify((prad - pin).subs(E0, 2*thr)/prad) == -1

# rigid shell: form factor is the sphere mean of exp(-i k.x)
u = sp.symbols("u")
F = sp.integrate(sp.cos(k*R*u), (u, -1, 1))/2
assert sp.simplify(F - sp.sin(k*R)/(k*R)) == 0
# R = m c T/2 and omega_n = 2 pi n/T give k_n R = pi n m
n, m, T_, cc = sp.symbols("n m T c", positive=True, integer=True)
knR = sp.simplify((2*sp.pi*n/T_/cc)*(m*cc*T_/2))
assert knR == sp.pi*n*m
assert all(sp.sin(knR.subs({n: i, m: j})) == 0 for i in range(1, 6) for j in range(1, 4))
# negative control on the model itself: first-order linear oscillation of amplitude a0.
# J = Re(J1 exp(-i w t)); flux from dP/dOmega = mu0 w^2 |n x J1|^2/(32 pi^2 c)
w_, a0, e0, q, c_, rad, th, ph = sp.symbols("w a0 epsilon0 q c R theta phi", positive=True)
J1 = -sp.I*w_*a0*q*sp.sin(w_*rad/c_)/(w_*rad/c_)*sp.Matrix([1, 0, 0])
nv = sp.Matrix([sp.sin(th)*sp.cos(ph), sp.sin(th)*sp.sin(ph), sp.cos(th)])
cr = nv.cross(J1)
dens = sp.expand(sum(sp.Abs(z)**2 for z in cr))
tot = sp.integrate(sp.integrate(dens*sp.sin(th), (ph, 0, 2*sp.pi)), (th, 0, sp.pi))
P = sp.simplify(w_**2*tot/(32*sp.pi**2*e0*c_**3))           # mu0/c = 1/(e0 c^3)
PL = q**2*w_**4*a0**2/(12*sp.pi*e0*c_**3)                  # mean Larmor power of a point
assert sp.simplify(sp.limit(P, rad, 0) - PL) == 0          # a small shell radiates fully
T2 = 2*sp.pi/w_
assert sp.simplify(P.subs(rad, c_*T2/4) - PL*4/sp.pi**2) == 0   # half the special size: radiates
assert sp.simplify(P.subs(rad, c_*T2/2)) == 0              # the special size: does not
# speed bound: A < c T/(2 pi) = R/(pi m)
assert sp.simplify(cc*T_/(2*sp.pi) - (m*cc*T_/2)/(sp.pi*m)) == 0
print("PASS F02")
