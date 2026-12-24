"""Independent R294 reviewer checks. Exact symbolic/rational; no author code, no register."""
import sympy as sp

w, q, M, c, lam, tau, I0, mm, g = sp.symbols("omega q M c lambda tau I m g", positive=True)
th = sp.symbols("theta", real=True)
I = sp.I

def f_e1(d_over_E):                      # 4 pi eps0 f, electric dipole wave
    return sp.simplify(w**2*d_over_E/c**2)
thomson = -q**2/(M*c**2)
assert f_e1(-q**2/(M*w**2)) == thomson

# 1. Maxwell + Newton + isolation + bounded inside, but force = lambda q E (no momentum balance)
f1 = f_e1(-lam*q**2/(M*w**2))
assert f1 == lam*thomson and f1.subs(lam, 2) != thomson

# 2. free magnetic needle (moment mm, inertia I0, angle from mm perp B): I theta'' = mm B(t)
B = 1/c                                   # per unit E
dtheta = mm*B/(I0*(-w**2))
dm = mm*dtheta                            # induced transverse moment per unit E
f_m1 = sp.simplify(w**2*(dm/c)/c**2)      # magnetic dipole wave: d -> m/c
assert f_m1 == -mm**2/(I0*c**4) and w not in f_m1.free_symbols and f_m1 != 0

# 3. NWT broken with momentum still conserved: P = tau X'' (no constant inertia)
E = 1
X = q*E/((-I*w)*tau*(-w**2))              # dP/dt = qE, P = -w^2 tau X
assert sp.limit(sp.Abs(f_e1(q*X)), w, 0, "+") == sp.oo
assert sp.simplify((-I*w)*(tau*(-w**2)*X) - q*E) == 0

# 4. scalar waves instead of Maxwell: force -g grad phi, source rho = -g X.grad(delta)
k = sp.Matrix([0, 0, w/c]); kp = (w/c)*sp.Matrix([sp.sin(th), 0, sp.cos(th)])
Xs = -I*g*k/(-M*w**2)                     # M X'' = -g i k phi0
fs = sp.simplify(g*(-I*kp.dot(Xs)))
assert sp.simplify(fs - g**2*sp.cos(th)/(M*c**2)) == 0   # finite, but cos(theta): another law

# 5. free electric rotor (bounded charge, soft mode): extra constant at zero frequency
p = sp.symbols("p", positive=True)
f_rot = f_e1(-q**2/(M*w**2) - p**2/(I0*w**2))
assert sp.simplify(f_rot - thomson + p**2/(I0*c**2)) == 0

# 6. forward Compton with Pauli term, Weyl representation, rational kinematics
kap, m = sp.symbols("kappa m", positive=True)
Z = sp.zeros(2); one = sp.eye(2)
s = [sp.Matrix([[0,1],[1,0]]), sp.Matrix([[0,-I],[I,0]]), sp.Matrix([[1,0],[0,-1]])]
bl = lambda a,b,cc,d: sp.Matrix.vstack(sp.Matrix.hstack(a,b), sp.Matrix.hstack(cc,d))
G = [bl(Z,one,one,Z)] + [bl(Z,x,-x,Z) for x in s]
sl = lambda v: v[0]*G[0]-v[1]*G[1]-v[2]*G[2]-v[3]*G[3]
V = lambda e,k4: sl(e) + I*kap*(I*(sl(e)*sl(k4)-sl(k4)*sl(e))/2)/(2*m)
U = sp.Matrix.vstack(one, one)            # times sqrt(m)
ex, ey = [0,1,0,0], [0,0,1,0]
kk = [w,0,0,w]; mk = [-w,0,0,-w]; P = [m,0,0,0]
tot = sp.zeros(4)
for sg, a, b in ((1, V(ex,kk), V(ey,mk)), (-1, V(ey,mk), V(ex,kk))):
    Q = [P[i]+sg*kk[i] for i in range(4)]
    tot += b*(sl(Q)+m*sp.eye(4))*a/(sg*2*m*w)
T = (m*U.T*G[0]*tot*U).applyfunc(sp.cancel)
f = (-T/(2*m))                            # units of alpha
slope = f.applyfunc(lambda x: sp.cancel(sp.diff(x, w)).subs(w, 0))
cross = sp.Matrix([0,1,0]).cross(sp.Matrix([1,0,0]))
want = -I*kap**2/(2*m**2)*sum((cross[i]*s[i] for i in range(3)), Z)
assert (f.applyfunc(lambda x: sp.limit(x, w, 0))) == Z     # eps'.eps = 0 here
assert (slope - want).applyfunc(sp.simplify) == Z
assert slope.subs(kap, 1) != Z            # negative control: Pauli term changes linear value

# 7. proton number
sp_p = sp.Rational("6.6524587051e-29")/sp.Rational("1836.15267")**2
assert sp.Rational("1.97e-35") < sp_p < sp.Rational("1.98e-35")
# Second round. The lambda model satisfies conservation alone: take the field momentum as
# lambda times Maxwell's. Then M X'' + d(lambda P_field)/dt = 0, with dP_field/dt = -q E.
E0s, qs = sp.symbols("E q", real=True)
assert sp.expand(lam*qs*E0s + lam*(-qs*E0s)) == 0      # total momentum conserved
assert sp.expand(lam*qs*E0s + (-qs*E0s)) != 0          # not with Maxwell's stress as the flux
print("PASS R294 independent review checks")
