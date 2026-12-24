from sympy import (Function, symbols, diff, simplify, sqrt, cos, sin, pi, integrate, Rational as R)

x, t, c, g, W0, a = symbols('x t c g Omega a', positive=True)
w, k = symbols('omega k', positive=True)
u, q = Function('u')(x, t), Function('q')(x, t)

# Noether identity off shell, uniform medium
L = diff(u, t)**2/2 - c**2*diff(u, x)**2/2 + (diff(q, t)**2 - W0**2*q**2)/2 + g*q*diff(u, t)
pu, pq = diff(u, t) + g*q, diff(q, t)
ELu = diff(pu, t) - c**2*diff(u, x, 2)
ELq = diff(q, t, 2) + W0**2*q - g*diff(u, t)
kd = -(pu*diff(u, x) + pq*diff(q, x))
T = L + c**2*diff(u, x)**2
assert simplify(diff(kd, t) + diff(T, x) + ELu*diff(u, x) + ELq*diff(q, x)) == 0

# negative control: non-uniform medium leaves a source term n n' u_t^2
n = Function('n')(x)
Ln = n**2*diff(u, t)**2/2 - diff(u, x)**2/2
ELn = diff(n**2*diff(u, t), t) - diff(u, x, 2)
src = simplify(diff(-n**2*diff(u, t)*diff(u, x), t) + diff(Ln + diff(u, x)**2, x) + ELn*diff(u, x))
assert simplify(src - n*diff(n, x)*diff(u, t)**2) == 0 and src != 0

# repaired graded-index countermodel: n is a property of the material point
X = Function('X')(x, t)
nX = Function('n')
rho, kap = symbols('rho kappa', positive=True)
Lr = nX(X)**2*diff(u, t)**2/2 - diff(u, x)**2/2 + rho*diff(X, t)**2/2 - kap*(diff(X, x) - 1)**2/2
def el(f):
    return diff(Lr.diff(diff(f, t)), t) + diff(Lr.diff(diff(f, x)), x) - Lr.diff(f)
dP = -sum(Lr.diff(diff(f, t))*diff(f, x) for f in (u, X))
fP = Lr - sum(Lr.diff(diff(f, x))*diff(f, x) for f in (u, X))
assert simplify((diff(dP, t) + diff(fP, x) + sum(el(f)*diff(f, x) for f in (u, X))).doit()) == 0
# shifting only u and xi = x - X: at rest the source of K is n n' u_t^2
src_K = Lr.diff(X).doit().subs(X, x).doit()
assert src_K != 0

# unlisted participant: listed momentum changes, listed plus unlisted does not
x1, x2 = symbols('x1 x2')
V = (x1 - x2)**2/2
f1, f2 = -V.diff(x1), -V.diff(x2)
assert f1 != 0 and simplify(f1 + f2) == 0

# P = K + M
pf, pX, fx, xix = symbols('pf pX fx xix')
P = -(pf*fx + pX*(1 - xix))
pxi = -pX
K = -(pf*fx + pxi*xix)
assert simplify(P - K - pxi) == 0

# plane wave in the dispersive model
ph = k*x - w*t
amp_q = g*w*a/(w**2 - W0**2)           # q = amp_q cos(ph), u = a sin(ph)
U, Q = a*sin(ph), amp_q*cos(ph)
disp = c**2*k**2 - w**2*(1 + g**2/(W0**2 - w**2))
e_u = diff(diff(U, t) + g*Q, t) - c**2*diff(U, x, 2)
e_q = diff(Q, t, 2) + W0**2*Q - g*diff(U, t)
assert simplify(e_q) == 0
assert simplify(e_u - a*sin(ph)*disp) == 0
avg = lambda f: simplify(integrate(f.subs(x, 0).expand(), (t, 0, 2*pi/w))*w/(2*pi))
W = avg((diff(U, t)**2 + c**2*diff(U, x)**2 + diff(Q, t)**2 + W0**2*Q**2)/2)
S = avg(-c**2*diff(U, t)*diff(U, x))
KD = avg(-((diff(U, t) + g*Q)*diff(U, x) + diff(Q, t)*diff(Q, x)))
ksq = w**2*(1 + g**2/(W0**2 - w**2))/c**2
kk = sqrt(ksq)
W, S, KD = [e.subs(k, kk) for e in (W, S, KD)]
vg = 1/diff(kk, w)
pt = {c: 3, g: 2, W0: 5, w: 3, a: 1}      # exact point: n^2 = 5/4
assert simplify((KD/W - kk/w).subs(pt)) == 0
assert simplify((S/W - vg).subs(pt)) == 0
assert simplify((S/W - w/kk).subs(pt)) != 0   # group speed is not phase speed

# averaged-action identities
Dw = diff((w**2*(1 + g**2/(W0**2 - w**2)) - c**2*k**2), w)
Dk = -2*c**2*k
assert simplify((-Dk/Dw).subs(k, kk).subs(pt) - vg.subs(pt)) == 0
print('F01 ok')
