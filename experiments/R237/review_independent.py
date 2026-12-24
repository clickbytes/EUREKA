"""Independent exact checks for the R237 review. Uses no file of another run."""
import itertools
import sympy as sp

R4 = range(4)
eta = sp.diag(-1, 1, 1, 1)
k = sp.Matrix(sp.symbols('k0:4'))


# 1. The cone of h is not fixed by source conservation.
def einstein_up(h, c):
    """Linearized G^{mn} of exp(ikx) for the flat metric diag(-c^2,1,1,1)."""
    g, gi = sp.diag(-c**2, 1, 1, 1), sp.diag(-1/c**2, 1, 1, 1)
    ku = gi*k
    k2, tr, v = (k.T*ku)[0], (gi*h).trace(), h*ku
    ric = sp.Matrix(4, 4, lambda m, n: (-(k[m]*v[n] + k[n]*v[m]) + k2*h[m, n] + k[m]*k[n]*tr)/2)
    return gi*(ric - g*(gi*ric).trace()/2)*gi


S = sp.Matrix(4, 4, lambda i, j: sp.Symbol(f'h{min(i, j)}{max(i, j)}'))
xi = sp.Matrix(sp.symbols('x0:4'))
ch = sp.symbols('ch', positive=True)
assert all(sp.simplify(e) == 0 for e in einstein_up(S, ch)*k)        # identity for every c_h
assert all(sp.simplify(e) == 0 for e in einstein_up(k*xi.T + xi*k.T, ch))  # gauge invariance
assert einstein_up(S, 1) != einstein_up(S, 2)                        # c_h is physical
# So a matter source conserved with matter cone c=1 is admissible for c_h = 2.

# 2. Second order: sum_a k_a (k_a - k_h) Gamma T_a = 0 and the transport term.
ka, kh, dxih, xidh = sp.symbols('ka kh dxih xidh')   # free data: (d xi) h and xi.d h
# delta g_a from delta h, minus Lie derivative of g_a with parameter ka*xi; Q h h term adds q*dxih
q = sp.symbols('q')
mismatch = sp.expand(ka*kh*(dxih + xidh) - ka*ka*(dxih + xidh) + q*dxih)
eqs = [mismatch.coeff(dxih), mismatch.coeff(xidh)]
assert all(s[ka] in (0, kh) for s in sp.solve(eqs, [ka, q], dict=True))

# 3. Helicity 3: the gauge parameter is traceless, so only sum g p p = c eta is required.
V = lambda *x: sp.Matrix([sp.Rational(v) for v in x])
legs = [(-1, V(13, 5, 0, 0)), (-1, V('25/4', -5, 0, 0)),
        (1, V(13, 3, 4, 0)), (1, V('25/4', -3, -4, 0))]
g = sp.symbols('g0:4')
c = sp.symbols('c')
ei = eta.inv()
tensor = sum((s*gi*p*p.T for gi, (s, p) in zip(g, legs)), sp.zeros(4)) - c*ei
sol = sp.solve(list(tensor), [*g, c], dict=True)
assert sol == [{x: 0 for x in (*g, c)}]

# 4. Transverse gauge symmetry: need sum (k_a - k_int) V_a d phi_a to be a gradient.
f1, f2, c1, c2 = sp.symbols('f1 f2 c1 c2')
for pot in (f1*f2, f1**2*f2, f1**2*f2**2):
    curl = sp.expand(sp.diff(c1*sp.diff(pot, f1), f2) - sp.diff(c2*sp.diff(pot, f2), f1))
    assert sp.solve(curl, c1, dict=True) == [{c1: c2}]     # matter k_a still equal
    # but the common offset c1 = c2 = k_a - k_int need not vanish (gradient of c*V)
    assert curl.subs({c1: 1, c2: 1}) == 0

# 5. Degenerate fields: the potential that links phi1, phi2 is decoupled after a rotation.
u, v = sp.symbols('u v')
pot = (f1 + f2)**4 + (f1 - f2)**4
rot = sp.expand(pot.subs({f1: (u + v)/sp.sqrt(2), f2: (u - v)/sp.sqrt(2)}, simultaneous=True))
assert rot == 4*u**4 + 4*v**4

# 6. Curvature mass term: sign and size of the extra acceleration.
r, M, l, aX, aY = sp.symbols('r M ell aX aY', positive=True)
K = 48*M**2/r**6
a = lambda al: -sp.diff(sp.log(1 + al*l**4*K), r)
lead = sp.series((a(aX) - a(aY)).subs(l, sp.Symbol('s')**sp.Rational(1, 4)),
                 sp.Symbol('s'), 0, 2).removeO()
assert sp.simplify(lead - sp.Symbol('s')*288*M**2*(aX - aY)/r**7) == 0
# Second round.
# 7. A q h h term in g_a enters the source at the order of Gamma T (one component).
x, kap, kaph, qq = sp.symbols('x kap kaph qq')
hh = sp.Function('h')(x)
T = sp.Function('T')(x)
ga_ = 1 + kap*hh + qq*hh**2
gg = 1 + kaph*hh
S = ga_.diff(hh)*T                                   # source (dg_a/dh) T
identity = S.diff(x) + gg.diff(x)/(2*gg)*S
identity = identity.subs(T.diff(x), -ga_.diff(x)/(2*ga_)*T)   # matter conservation
lin = sp.expand(identity.subs(hh.diff(x), 1).subs(hh, sp.Symbol('e')))
first = sp.series(lin.doit()/T, sp.Symbol('e'), 0, 1).removeO()
assert sp.simplify(first - (2*qq + kap*(kaph - kap)/2)) == 0   # q contributes at leading order

# 8. kappa_a g_a^-1 = kappa_h g_h^-1 fixes g_a only up to a constant factor.
rr, khh, hv = sp.symbols('rr khh hv', positive=True)
assert sp.simplify(rr*khh/(rr*(1 + khh*hv)) - khh/(1 + khh*hv)) == 0
# so kappa_a = kappa_h uses the normalization g_a(0) = diag(-c_a^2, 1, 1, 1).

# 9. GEN holds for a collisionless gas in flat space: superposed streams span
#    all 36 components of d_m T^{ab} allowed by conservation.
vels = [v_ for v_ in itertools.product((-2, -1, 0, 1, 2), repeat=3)]
pairs = [(a_, b_) for a_ in R4 for b_ in range(a_, 4)]
rows = []
for v_ in vels:
    pv = (1, *[sp.Rational(n, 5) for n in v_])       # |v| < 1
    for i in range(3):
        grad = [-pv[i + 1], int(i == 0), int(i == 1), int(i == 2)]   # d_t f = -v.grad f
        rows.append([grad[m_]*pv[a_]*pv[b_] for m_ in R4 for a_, b_ in pairs])
from sympy.polys.matrices import DomainMatrix
assert DomainMatrix.from_Matrix(sp.Matrix(rows)).convert_to(sp.QQ).rank() == 36

# 10. The test-matter model g_a = eta + k h + k^2 c_a h h obeys the matter premises
#     and has species-dependent g_00, so those premises alone do not give one metric.
h00, ca_, cb_, k_ = sp.symbols('h00 ca cb k')
g00 = lambda c_: -1 + k_*h00 - k_**2*c_*h00**2       # eta^{00} = -1
assert sp.expand(g00(ca_) - g00(cb_)) == sp.expand(-k_**2*(ca_ - cb_)*h00**2)
# Third round.
# 11. One scalar per species already gives all shifts: with the trace of the
#     Hessian fixed by the field equation, M d T = 0 has only M = delta B.
pl = [(a_, b_) for a_ in R4 for b_ in range(a_, 4)]
mm = sp.symbols('m0:40')
vv = sp.Matrix(sp.symbols('v0:4'))
Hs = {p_: sp.Symbol(f'H{p_[0]}{p_[1]}') for p_ in pl}
Hm = sp.Matrix(4, 4, lambda i, j: Hs[tuple(sorted((i, j)))])
Hm = Hm.subs(Hs[(0, 0)], Hs[(1, 1)] + Hs[(2, 2)] + Hs[(3, 3)])   # eta-traceless
vu = eta*vv
expr = 0
for mu in R4:
    dv = eta*Hm[:, mu]
    dT = dv*vu.T + vu*dv.T - eta*(2*(vv.T*dv)[0])/2
    expr += sum(mm[10*mu + i]*dT[a_, b_] for i, (a_, b_) in enumerate(pl))
eqs = sp.Poly(sp.expand(expr), *vv, *[Hs[p_] for p_ in pl[1:]]).coeffs()
A_, _ = sp.linear_eq_to_matrix(eqs, mm)
assert 40 - DomainMatrix.from_Matrix(A_).convert_to(sp.QQ).rank() == 4

# 12. The degree-two part of the scalar stress spans all symmetric tensors.
rows = []
for w in itertools.product((-1, 0, 1), repeat=4):
    u_ = eta*sp.Matrix(w)
    Tw = u_*u_.T - eta*(sp.Matrix(w).T*u_)[0]/2
    rows.append([Tw[a_, b_] for a_, b_ in pl])
assert sp.Matrix(rows).rank() == 10

# 13. The even part also holds W terms with no gradient: a tadpole W = tau.h
#     passes the odd (gradient-linear) condition but fails that one.
tau, kk = sp.symbols('tau kk')
gz = 1 + kk*hh
Wt = tau*hh
St = -2*Wt.diff(hh)
even = St.diff(x) + gz.diff(x)/(2*gz)*St
assert sp.simplify(even) != 0 and even.subs(tau, 0) == 0
print('PASS R237 independent review checks')
