"""R424: linear modes of the finite clock. c = 1, medium P = C X^2 in a sphere, membrane tension = energy = sigma."""
import sympy as s
import mpmath as mp

R, sig, h, al, C, A = s.symbols("R sigma h alpha C A", positive=True)
t, th, r, eps = s.symbols("t theta r epsilon")
S, V = 4*s.pi*R**2, 4*s.pi*R**3/3
P = 2*sig/R                                             # static balance

# F01: sound speed and enthalpy
pt, q = s.symbols("pt q")
L2 = s.series(C*((A + eps*pt)**2 - (eps*q)**2)**2, eps, 0, 3).removeO().coeff(eps, 2)
assert s.expand(L2 - C*A**2*(6*pt**2 - 2*q**2)) == 0    # c_s^2 = 1/3
assert s.simplify((3*C*A**4 + C*A**4) - 4*C*A**4) == 0  # h = e + P = 4P

# F02: membrane equation from -sigma*area + P*volume (second order), sign of the curvature term
eta = s.Function("eta")(t, th)
rr = R + eps*eta
lag = -sig*rr**2*s.sin(th)*s.sqrt(1 - rr.diff(t)**2 + rr.diff(th)**2/rr**2) + P*rr**3*s.sin(th)/3
ser = s.series(lag, eps, 0, 3).removeO()
assert s.simplify(ser.coeff(eps, 1)) == 0
want = sig*s.sin(th)*(R**2*eta.diff(t)**2 - eta.diff(th)**2 + 2*eta**2)/2
assert s.simplify(ser.coeff(eps, 2) - want) == 0
for l in range(4):                                       # angular part of EL gives (l-1)(l+2)
    Y = s.legendre(l, s.cos(th))
    ang = -(s.sin(th)*Y.diff(th)).diff(th)/s.sin(th) - 2*Y
    assert s.simplify(ang - (l - 1)*(l + 2)*Y) == 0
hh = 4*P
# l = 0 static energy at fixed charge: 3 V theta_t + S eta = 0
e0 = s.symbols("e0")
tht = -S*e0/(3*V)
form = 3*hh*V*tht**2/2 - sig*S*e0**2/R**2
a = 3*P*V*R                                             # medium energy a/R
E = a.subs(R, R)/r + 4*s.pi*sig*r**2
assert s.simplify(form - E.diff(r, 2).subs(r, R)*e0**2/2) == 0      # E'' of R421
assert s.simplify(form - 12*s.pi*sig*e0**2) == 0
# l = 1 boost: fluid momentum h V v plus wall momentum sigma S v/3 equals E v
assert s.simplify(hh*V + sig*S/3 - (3*P*V + sig*S)) == 0

# mode condition from the two wall equations
w, k, j, jp, m, amp = s.symbols("omega k j jp m amp")
et = amp*k*jp/(s.I*w)                                   # -i w eta = -amp k j'
bal = sig*(-w**2 + m/R**2)*et - hh*(-s.I*w)*amp*j
x = s.symbols("x", positive=True)
red = bal.subs({w: x/(s.sqrt(3)*R), k: x/R, hh: hh})
assert s.simplify(red*s.I*3*R**3*(x/(s.sqrt(3)*R))/(sig*amp*x) - ((3*m - x**2)*jp - 8*x*j)) == 0

# numeric control of the mode condition
mp.mp.dps = 30
def sj(l, z):
    return mp.sqrt(mp.pi/(2*z))*mp.besselj(l + mp.mpf(1)/2, z)
def sjp(l, z):
    return -sj(1, z) if l == 0 else sj(l - 1, z) - (l + 1)/z*sj(l, z)
def F(l, z, kappa=8):                                   # kappa = h R / sigma
    return (3*(l - 1)*(l + 2) - z**2)*sjp(l, z) - kappa*z*sj(l, z)
def imag_roots(l, kappa):                               # sign changes on omega^2 < 0
    vals = [mp.re(F(l, mp.mpc(0, y/mp.mpf(20)), kappa)/mp.mpc(0, 1)**(l - 1)) for y in range(1, 601)]
    return sum(1 for u, v in zip(vals, vals[1:]) if u*v < 0)
for l in range(6):
    assert imag_roots(l, 8) == 0
assert imag_roots(0, 1) == 1        # control: too little compressibility (needs kappa > 2)
assert imag_roots(0, -8) == 1       # control: wrong sign of the wall kinematics/pressure
first = {}
for l in range(3):
    xs = [mp.mpf(i)/20 for i in range(1, 200)]
    for u, v in zip(xs, xs[1:]):
        if F(l, u)*F(l, v) < 0:
            first[l] = mp.findroot(lambda z: F(l, z), (u, v), solver="anderson")
            break
assert len(first) == 3
print("first x = kR:", {l: mp.nstr(v, 8) for l, v in first.items()})

# F03: quadratic line action from -W H ds, field equations, secular density
tt, gx, v = s.symbols("thetat gradtheta v")
line = -s.sqrt((1 + eps*tt)**2 - (eps*gx)**2)*s.sqrt(1 - (eps*v)**2)
dth = s.symbols("dtheta_dt")                            # theta_t = dtheta/dt - v gradtheta on the line
ser = s.series(line, eps, 0, 3).removeO()
full = ser.coeff(eps, 1).subs(tt, dth - v*gx) + ser.coeff(eps, 2)
assert s.expand(full - (-dth + (v + gx)**2/2)) == 0
f = s.sin(s.pi*r)**2                                    # support data: f'(0) = f'(1) = 0, ball R = 1
lap = lambda u: (r**2*u.diff(r)).diff(r)/r**2
thS = al*f                                              # static field response to w = grad f
divw = lap(f)
dens = (al - 1)*t*divw
assert s.simplify(3*thS.diff(t, 2) - lap(thS) + al*divw) == 0
assert s.simplify(dens.diff(t) - (lap(thS) - divw)) == 0
assert thS.diff(r).subs(r, 1) == 0 and f.diff(r).subs(r, 1) == 0     # wall stays still, lines stay in
assert dens.diff(t).subs(al, 1) == 0 and dens.diff(t).subs({al: 0, r: s.Rational(1, 3)}) != 0
assert s.simplify(dens.diff(t) - (lap(thS) + divw)) != 0            # control: flipped continuity sign fails

# F04: added conformal pressure F = f z + lam z^(4/3) (R411 coefficients)
z, f0, lam = s.symbols("z f lambda", positive=True)
Fz = f0*z + lam*z**s.Rational(4, 3)
hz = z*Fz.diff(z); K = C - Fz + hz; G = 4*K - hz; b = z*Fz.diff(z, 2)/Fz.diff(z); D = 4*K - 3*b*hz
assert s.simplify(D - 4*C) == 0 and s.simplify(G - (4*C - f0*z)) == 0
assert s.simplify(b*G/D - b*(1 - f0*z/(4*C))) == 0
print("PASS R424")
