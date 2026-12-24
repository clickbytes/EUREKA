"""Exact checks for R222/F01."""
import sympy as sp

t, th, X, P, J, v, K = sp.symbols('theta_t theta X P J v K', real=True)
A = sp.Function('A')(J)

def pb(f, g):
    return (sp.diff(f, th)*sp.diff(g, J) - sp.diff(f, J)*sp.diff(g, th)
            + sp.diff(f, X)*sp.diff(g, P) - sp.diff(f, P)*sp.diff(g, X))

def zero(e):
    assert sp.simplify(e) == 0, sp.simplify(e)

# K != 0: realization of the boost algebra and the rate law.
H = sp.sqrt(A**2 + P**2/K)
G = K*X*H
zero(pb(G, H) - P)
zero(pb(G, P) - K*H)
zero(pb(G, J))                       # J is boost invariant
rate = sp.diff(H, J)
vel = sp.diff(H, P)
zero(rate - sp.diff(A, J)*A/H)
zero(rate**2 - sp.diff(A, J)**2*(1 - K*vel**2))   # squared: holds for both signs of K
for k in (sp.Rational(1, 4), sp.Rational(-1, 4)):
    vals = {K: k, P: sp.Rational(1, 3)}
    a = sp.Integer(2)
    h = sp.sqrt(a**2 + vals[P]**2/k)
    w = vals[P]/(k*h)
    zero(a/h - sp.sqrt(1 - k*w**2))
    assert bool(a/h < 1) == (k > 0)   # K>0 slow, K<0 fast

# affine P2: a constant energy zero B0 keeps both brackets and the rate
B0 = sp.symbols('B0', real=True)
Hb = B0 + H
zero(pb(G, Hb) - P)
zero(pb(G, P) - K*(Hb - B0))
zero(sp.diff(Hb, J) - rate)

# averaging step: G = K X Ht + g(P,J,theta) forces the stated theta derivative
Hf = sp.Function('H')(P, J)
gf = sp.Function('g')(P, J, th)
res = pb(K*X*Hf + gf, Hf) - P
sol = sp.solve(res, sp.diff(gf, th))[0]
zero(sol + K*sp.diff(Hf**2 - P**2/K, P)/(2*sp.diff(Hf, J)))

# single-valued G is needed: a multivalued G exists for a non-Lorentzian H (K=1)
Hm = J*(1 + P**2)
Gm = X*Hm + th*(P - Hm*sp.diff(Hm, P))/sp.diff(Hm, J)
zero(pb(Gm, Hm) - P)
zero(pb(Gm, P) - Hm)
assert sp.diff(sp.diff(Hm, J).subs(P, v/(2*J)), J) != 0

# timelike branch is needed (K=1)
a_ = sp.Function('a', positive=True)(J)
Hs = sp.sqrt(P**2 - a_**2)
zero(pb(X*Hs, Hs) - P)
zero(pb(X*Hs, P) - Hs)
zero(sp.diff(Hs, J)**2 - sp.diff(a_, J)**2*(sp.diff(Hs, P)**2 - 1))

# K = 0: Bargmann realization with M(J).
M = sp.Function('M')(J)
U = sp.Function('U')(J)
H0 = U + P**2/(2*M)
G0 = M*X - P*t
zero(pb(G0, H0) - P)
zero(pb(G0, P) - M)
for f in (H0, P, G0):
    zero(pb(M, f))                   # M central
u = sp.symbols('u')                  # coordinate velocity, P = M u
zero(sp.diff(H0, J).subs(P, M*u) - (sp.diff(U, J) - u**2*sp.diff(M, J)/2))
# angle shift under a finite boost: theta' = theta - M'(v X + v^2 t/2)
tt = sp.symbols('s')
Mp, W = sp.symbols('Mp W')
Xt = u*tt
rate0 = W - Mp*u**2/2
shift = -Mp*(v*Xt + v**2*tt/2)
zero(rate0 + sp.diff(shift, tt) - (W - Mp*(u + v)**2/2))

# Converse: L = -A0(J) g(v) - h(v) gives rate g(v) A0'(J).
g = sp.Function('g')(v)
hh = sp.Function('h')(v)
L = -A*g - hh
zero(-sp.diff(L, J) - g*sp.diff(A, J))
# relativistic member
Lr = -A*sp.sqrt(1 - K*v**2)
Pr = sp.diff(Lr, v)
zero((Pr*v - Lr)**2 - (A**2 + Pr**2/K))
# P044-type share is universal in J with h = U0 b (g-1)
x, U0, b = sp.symbols('x U0 b', positive=True)
gg = sp.sqrt(1 - K*v**2)
L44 = -b*x - (U0 + (1 - b)*x)*gg
A0 = U0 + x
zero(L44 - (-A0*(b + (1 - b)*gg) - U0*b*(gg - 1)))

# Negative control: with K(J) the factor at equal velocity depends on J.
k = sp.Function('k')(J)
Hn = sp.sqrt(A**2 + P**2/k)
Hv = A/sp.sqrt(1 - k*v**2)             # value of Hn at velocity v
Pv_ = k*Hv*v
zero((A**2 + Pv_**2/k) - Hv**2)
dH = (A*sp.diff(A, J) - Pv_**2*sp.diff(k, J)/(2*k**2))/Hv
zero(sp.diff(Hn, J) - (A*sp.diff(A, J) - P**2*sp.diff(k, J)/(2*k**2))/Hn)
factor = (dH/sp.diff(A, J)).subs({k: 1 + J, A: 1 + J}).doit()
vals = [sp.N(factor.subs({v: sp.Rational(1, 4), J: j_})) for j_ in (1, 2)]
assert abs(vals[0] - vals[1]) > sp.Rational(1, 100)
print('F01 ok')
