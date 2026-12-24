"""F03: traceless nonlinear theories, their cones, and the analytic scale-free theorem."""
import itertools
import sympy as sp
from common import ETA, check, zero, field

S, P, g, b, c, sig = sp.symbols("S P gamma b c sigma", real=True)
r = range(4)

# Trace: under g -> exp(2 sigma) g, sqrt(g)->e^{4s}, S,P -> e^{-4s}.
Lf = sp.Function("L")
expr = sp.exp(4 * sig) * Lf(sp.exp(-4 * sig) * S, sp.exp(-4 * sig) * P)
lhs = sp.diff(expr, sig).subs(sig, 0).doit()
rhs = 4 * (Lf(S, P) - S * sp.diff(Lf(S, P), S) - P * sp.diff(Lf(S, P), P))
check(sp.simplify(lhs - rhs) == 0, "trace formula")


def trace(L):
    return sp.simplify(L - S * sp.diff(L, S) - P * sp.diff(L, P))


mm = sp.cosh(g) * S + sp.sinh(g) * sp.sqrt(S ** 2 + P ** 2)
bi = b ** 2 * (1 - sp.sqrt(1 - 2 * S / b ** 2 - P ** 2 / b ** 4))
check(trace(mm) == 0, "ModMax traceless")
check(trace(bi).subs({S: sp.Rational(1, 4), P: 0, b: 1}) != 0, "BI has a trace")
# ModMax is not a quadratic form in F: additivity of second differences fails.
m = lambda s, p: mm.subs({g: 1}).subs({S: s, P: p})
# F1: E=(1,0,0); F2: B=(0,1,0). F1+-F2 give S=P=0; F1, F2 give S=+-1/2.
par = 2 * m(0, 0) - 2 * (m(sp.Rational(1, 2), 0) + m(-sp.Rational(1, 2), 0))
check(sp.N(par) != 0, "parallelogram law fails")

# Identities for u^n=F^{mn}k_m, w^n=(*F)^{mn}k_m on a generic background.
E = sp.symbols("e1:4", real=True)
B = sp.symbols("b1:4", real=True)
k = sp.symbols("k0:4", real=True)
F = field(E, B)
Fu = ETA * F * ETA
eps = lambda *i: sp.LeviCivita(*i)
# *F^{mn} = (1/2) e^{mnab} F_ab, with e^{0123}=+1 and overall sign fixed by P=E.B.
Gu = sp.Matrix(4, 4, lambda m_, n: sum(eps(m_, n, a, q) * F[a, q] for a in r for q in r) / 2)
Sv = (sum(x * x for x in E) - sum(x * x for x in B)) / 2
Pv = sum(x * y for x, y in zip(E, B))
check(zero(-sum(Fu[i, j] * F[i, j] for i in r for j in r) / 4 - Sv), "S")
if not zero(-sum(Gu[i, j] * F[i, j] for i in r for j in r) / 4 - Pv):
    Gu = -Gu
check(zero(-sum(Gu[i, j] * F[i, j] for i in r for j in r) / 4 - Pv), "P")
kv = sp.Matrix(k)
u = Fu.T * kv  # k = covector k_m
w = Gu.T * kv
dot = lambda p, q: (p.T * ETA * q)[0]
k2 = sum(ETA[i, i] * k[i] ** 2 for i in r)
ku = ETA * kv  # k^m
T = F * ETA * F.T - ETA * sum(Fu[i, j] * F[i, j] for i in r for j in r) / 4
Q = sp.expand((ku.T * T * ku)[0])
check(zero(dot(u, u) - (Q - Sv * k2)), "u.u")
check(zero(dot(w, w) - (Q + Sv * k2)), "w.w")
check(zero(dot(u, w) + Pv * k2), "u.w")
check(zero(sum(u[i] * k[i] for i in r)), "u orthogonal to k")
check(zero(sum(w[i] * k[i] for i in r)), "w orthogonal to k")

# Cone: det(L_S k^2 - G M) = 0.
q, K2 = sp.symbols("Q K2")
G = sp.Matrix([[q - S * K2, -P * K2], [-P * K2, q + S * K2]])


def cone(L):
    M = sp.Matrix([[sp.diff(L, x, y) for y in (S, P)] for x in (S, P)])
    return (sp.diff(L, S) * K2 * sp.eye(2) - G * M).det()


# ModMax: factorises into k^2=0-type and k^2 = tanh(g) Q/r.
rr = sp.sqrt(S ** 2 + P ** 2)
LS = sp.diff(mm, S)
want = LS * K2 * (K2 * sp.cosh(g) - sp.sinh(g) * q / rr)
check(sp.simplify(cone(mm) - want) == 0, "ModMax cones")

# Magnetic background B along z, wave vector at angle theta: Q and speeds.
th, om, kk, B0, t = sp.symbols("theta omega kappa B0 t", positive=True)
sub = {**dict(zip(E, (0, 0, 0))), **dict(zip(B, (0, 0, B0))),
       k[0]: -om, k[1]: kk * sp.sin(th), k[2]: 0, k[3]: kk * sp.cos(th)}
Qm = sp.simplify(Q.subs(sub))
v2 = (1 - t + 2 * t * sp.cos(th) ** 2) / (1 + t)
rel = (kk ** 2 - om ** 2) - t * Qm / (B0 ** 2 / 2)
check(sp.simplify(rel.subs(om, kk * sp.sqrt(v2))) == 0, "ModMax speed")
check(sp.simplify(((1 - sp.tanh(g)) / (1 + sp.tanh(g)) - sp.exp(-2 * g)).rewrite(sp.exp)) == 0, "e^-2g")

# Direct check of the linearised operator: ModMax, B along z, k along x, tanh(g)=3/5.
tv = sp.Rational(3, 5)
ch, sh = sp.Rational(5, 4), sp.Rational(3, 4)
Sn, Pn = sp.Rational(-1, 2), 0


def operator(omv):
    s0 = {**dict(zip(E, (0, 0, 0))), **dict(zip(B, (0, 0, 1))), k[0]: -omv, k[1]: 1, k[2]: 0, k[3]: 0}
    uu, ww, kk_up = u.subs(s0), w.subs(s0), ku.subs(s0)
    mmv = ch * S + sh * sp.sqrt(S ** 2 + P ** 2)
    at0 = {S: Sn, P: Pn}
    LSv = sp.diff(mmv, S).subs(at0)
    H2 = [[sp.diff(mmv, x, y).subs(at0) for y in (S, P)] for x in (S, P)]
    cols = []
    for n in r:
        av = sp.Matrix([1 if i == n else 0 for i in r])  # a^n
        Xv = sum(uu[i] * ETA[i, i] * av[i] for i in r)
        Yv = sum(ww[i] * ETA[i, i] * av[i] for i in r)
        k2v = sum(kk_up[i] * ETA[i, i] * kk_up[i] for i in r)
        ka_ = sum(kk_up[i] * ETA[i, i] * av[i] for i in r)
        cols.append(LSv * (k2v * av - ka_ * kk_up) - (H2[0][0] * Xv + H2[0][1] * Yv) * uu
                    - (H2[1][0] * Xv + H2[1][1] * Yv) * ww)
    return sp.Matrix.hstack(*cols).applyfunc(sp.radsimp)


# kernel contains the gauge direction; a physical wave lowers the rank to 2.
check(operator(1).rank() == 2, "wave on k^2=0")
check(operator(sp.sqrt((1 - tv) / (1 + tv))).rank() == 2, "wave on deformed cone")
check(operator(sp.Rational(3, 4)).rank() == 3, "no wave off the cones")

# Born-Infeld, magnetic background: one double cone, speed b^2/(b^2+B^2) across B.
Sm = -B0 ** 2 / 2
poly = sp.factor(sp.simplify(cone(bi).subs({S: S, P: P}).subs({P: 0}).subs(S, Sm).subs(b, 1)))
Qperp = (B0 ** 2 / 2) * (om ** 2 + kk ** 2)
val = sp.simplify(poly.subs({q: Qperp, K2: kk ** 2 - om ** 2}).subs(om, kk / sp.sqrt(1 + B0 ** 2)))
check(val == 0, "BI speed")
dpoly = sp.diff(poly, K2)
check(sp.simplify(dpoly.subs({q: Qperp, K2: kk ** 2 - om ** 2}).subs(om, kk / sp.sqrt(1 + B0 ** 2))) == 0,
      "BI double root: no birefringence")

# Euler-Heisenberg L=S+c(4S^2+7P^2): two cones, index excess 4:7.
eh = S + c * (4 * S ** 2 + 7 * P ** 2)
pe = sp.factor(cone(eh).subs(P, 0).subs(S, Sm).subs(q, (B0 ** 2 / 2) * (om ** 2 + kk ** 2))
               .subs(K2, kk ** 2 - om ** 2))
roots = sp.solve(sp.numer(pe), om)
n2 = {sp.simplify(kk ** 2 / x ** 2) for x in roots}
ser = sorted({sp.series(n - 1, c, 0, 2).removeO() for n in n2}, key=str)
check(set(ser) == {8 * c * B0 ** 2, 14 * c * B0 ** 2}, "n^2-1 ratio 4:7")

# ModMax energy: H = E.D - L in (D,B) and its lower bound.
e1, e2, bb = sp.Integer(3), sp.Integer(2), sp.Integer(1)
x1, x2, x3 = sp.symbols("x1:4", real=True)
Sx = (x1 ** 2 + x2 ** 2 + x3 ** 2 - bb ** 2) / 2
Px = x1 * bb
Lx = sp.cosh(g) * Sx + sp.sinh(g) * sp.sqrt(Sx ** 2 + Px ** 2)
at = {x1: e1, x2: e2, x3: 0}
D = [sp.diff(Lx, v).subs(at) for v in (x1, x2, x3)]
Ham = e1 * D[0] + e2 * D[1] - Lx.subs(at)
D2 = sum(d_ ** 2 for d_ in D)
DB = D[0] * bb
Hf = (sp.cosh(g) * (D2 + bb ** 2) - sp.sinh(g) * sp.sqrt((D2 - bb ** 2) ** 2 + 4 * DB ** 2)) / 2
for gv in (sp.Rational(1, 2), sp.Integer(1)):
    check(abs(sp.N((Ham - Hf).subs(g, gv), 60)) < sp.Float("1e-45"), "ModMax H")
dv = sp.Matrix(sp.symbols("d1:4"))
bv = sp.Matrix(sp.symbols("h1:4"))
lag = (dv.dot(dv) + bv.dot(bv)) ** 2 - ((dv.dot(dv) - bv.dot(bv)) ** 2 + 4 * dv.dot(bv) ** 2)
check(zero(lag - 4 * dv.cross(bv).dot(dv.cross(bv))), "H>=0 identity")

# Analytic scale-free theorem: Legendre transforms with kappa, lambda.
al, be, ka, la, phi, divA, phidot, B2 = sp.symbols("alpha beta kappa lambda phi divA phidot B2")
a = sp.Matrix(sp.symbols("a1:4"))
ad = sp.Matrix(sp.symbols("ad1:4"))
gp = sp.Matrix(sp.symbols("g1:4"))
pa = sp.Matrix(sp.symbols("p1:4"))
pf = sp.Symbol("pf")
Ev = -gp - ad
A2 = a.dot(a) - phi ** 2
L = al / 2 * (Ev.dot(Ev) - B2) - be / 2 * (phidot + divA) ** 2 + ka * A2 * (phidot + divA) - la / 4 * A2 ** 2
sol = sp.solve([sp.diff(L, v) - p for v, p in zip([*ad, phidot], [*pa, pf])], [*ad, phidot], dict=True)[0]
H = sp.expand((pa.dot(ad) + pf * phidot - L).subs(sol))
tgt = (pa.dot(pa) / (2 * al) - pa.dot(gp) - (pf - ka * A2) ** 2 / (2 * be) - pf * divA
       + al * B2 / 2 + la * A2 ** 2 / 4)
check(zero(H - tgt), "H with beta")

# beta=0: total derivatives removed, L carries 2 kappa phi a.(E+grad phi).
L0 = al / 2 * (Ev.dot(Ev) - B2) + 2 * ka * phi * a.dot(Ev + gp) + ka * A2 * divA - la / 4 * A2 ** 2
sol0 = sp.solve([sp.diff(L0, v) - p for v, p in zip(ad, pa)], list(ad), dict=True)[0]
H0 = sp.expand((pa.dot(ad) - L0).subs(sol0))
shift = pa + 2 * ka * phi * a
tgt0 = shift.dot(shift) / (2 * al) + al * B2 / 2 - gp.dot(shift) - ka * A2 * divA + la * A2 ** 2 / 4
check(zero(H0 - tgt0), "H without beta")
# lambda>0 at A=0: constraint div(pi)=-lambda phi^3 gives H=pi^2/2a-3 lambda phi^4/4.
h = pa.dot(pa) / (2 * al) + phi * (-la * phi ** 3) + la * phi ** 4 / 4
check(zero(h - pa.dot(pa) / (2 * al) + 3 * la * phi ** 4 / 4), "lambda>0 direction")
# Wave pi=l^(-3/2) sin(x/l) in a unit cell: div pi=l^(-5/2) cos, phi^3=-div pi/lambda.
l = sp.Symbol("ell", positive=True)
s2, c43 = sp.symbols("s2 c43", positive=True)  # period averages of sin^2 and |cos|^(4/3)
dens = (l ** sp.Rational(-3, 2)) ** 2 * s2 / 2 - sp.Rational(3, 4) * (l ** sp.Rational(-5, 2)) ** sp.Rational(4, 3) * c43
check(sp.limit(dens, l, 0) == -sp.oo, "lambda>0: energy unbounded at short wavelength")
# kappa term: integral of |grad f|^2 lap f for a Gaussian is nonzero (radial).
rad = sp.Symbol("r", positive=True)
f = sp.exp(-rad ** 2)
fp = sp.diff(f, rad)
lap = sp.diff(f, rad, 2) + 2 * fp / rad
I = sp.integrate(sp.expand(4 * sp.pi * rad ** 2 * fp ** 2 * lap), (rad, 0, sp.oo))
check(I != 0 and sp.simplify(I - 16 * sp.pi / 3 * sp.integrate(rad * fp ** 3, (rad, 0, sp.oo))) == 0, "kappa")
# Smooth homogeneity witness L=(E^2-B^2)/2 + c h (E.B)^2, h=(x.x)^2.
Ev3 = sp.Matrix(sp.symbols("E1:4"))
Bv3 = sp.Matrix(sp.symbols("B1:4"))
cc, hh, sc = sp.symbols("c h s", positive=True)
Lw = (Ev3.dot(Ev3) - Bv3.dot(Bv3)) / 2 + cc * hh * Ev3.dot(Bv3) ** 2
Hw = sum(Ev3[i] * sp.diff(Lw, Ev3[i]) for i in range(3)) - Lw
check(zero(Hw - (Ev3.dot(Ev3) + Bv3.dot(Bv3)) / 2 - cc * hh * Ev3.dot(Bv3) ** 2), "witness energy")
scaled = Lw.subs({**{v_: v_ / sc ** 2 for v_ in [*Ev3, *Bv3]}, hh: hh * sc ** 4}, simultaneous=True)
check(zero(scaled - Lw / sc ** 4), "witness is scale free")

# Non-quadratic witness with two derivatives: -F^2/4 - V(A^2), V=2X-ln cosh X.
Xs, ph_, a2 = sp.symbols("X phi a2", real=True)
V = 2 * Xs - sp.log(sp.cosh(Xs))
V1 = sp.diff(V, Xs)
check(V.subs(Xs, 0) == 0 and zero(V1 - 2 + sp.tanh(Xs)) and zero(sp.diff(V1, Xs) + 1 / sp.cosh(Xs) ** 2),
      "V(0)=0, V'=2-tanh>0, V''<0")
# Legendre value V+2 phi^2 V' with X=a2-phi^2 splits into two nonnegative parts.
split = (V + 2 * ph_ ** 2 * V1 - (V - Xs * V1) - V1 * (a2 + ph_ ** 2)).subs(Xs, a2 - ph_ ** 2)
check(zero(split), "positivity split")
check(zero(sp.diff(V - Xs * V1, Xs) + Xs * sp.diff(V1, Xs)), "V-XV' has its minimum at X=0")
print("F03 ok")
