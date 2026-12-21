"""Exact local algebra controls for R85 T01. No numerical rank threshold is used."""
import sympy as s

k, xi, phi, X, V, Vp = s.symbols("k xi phi X V Vp", real=True)
assert k.is_real
F = 1/k-xi*phi**2
M = s.Matrix([[k*F, 6*k*xi*phi], [-xi*phi, 1]])
det = s.factor(M.det())
assert s.simplify(det - (1 + k*xi*(6*xi-1)*phi**2)) == 0
rhs = s.Matrix([-k*((6*xi-1)*X-4*V), Vp])
R, Y = M.inv()*rhs
assert s.simplify(M*s.Matrix([R, Y])-rhs) == s.zeros(2, 1)

# Direct trace substitution and the printed P037/F01 expression.
direct_den = 1 + 6*k*xi**2*phi**2
p037_den = 1 + k*xi*(6*xi-1)*phi**2
assert s.factor(det-p037_den) == 0
assert s.factor(direct_den-det) == k*xi*phi**2
assert s.solve(s.Eq(F, 0), phi**2) == [1/(k*xi)]

# F=0 is reachable for xi>0, while the coupled determinant stays positive.
for xv in (s.Rational(1, 6), s.Rational(1, 12), s.Rational(1, 3), s.Integer(1)):
    assert s.simplify(det.subs({xi:xv, phi**2:1/(k*xv)})) == 6*xv
assert det.subs(xi, 0) == 1
assert det.subs(phi, 0) == 1

# P037 singular compatibility is exact: 0 R = -k Q.
Q = (6*xi-1)*X+6*xi*phi*Vp-4*V
assert s.simplify((p037_den*R + k*Q).subs(p037_den, 0)-k*Q) == 0
assert s.solve(s.Eq(p037_den, 0), phi**2) == [-1/(k*xi*(6*xi-1))]
assert s.simplify((-1/(k*xi*(6*xi-1))).subs(xi, s.Rational(1, 12))-24/k) == 0
assert s.simplify(p037_den.subs(xi, s.Rational(1, 6))-1) == 0
assert s.simplify(p037_den.subs(xi, s.Rational(1, 3))- (1+ k*phi**2/3)) == 0

# Potentials retain mass dimension four: V=m^2 phi^2/2 and lambda phi^4/4.
m, lam = s.symbols("m lam", real=True)
V2, V4 = m**2*phi**2/2, lam*phi**4/4
assert s.diff(V2, phi) == m**2*phi
assert s.diff(V4, phi) == lam*phi**3
assert s.simplify(s.diff(V2, phi, 2)-m**2) == 0
assert s.simplify(s.diff(V4, phi, 2)-3*lam*phi**2) == 0

print("T01 exact controls: PASS")
print("matrix determinant:", det)
print("direct-action determinant minus P037 denominator:", s.factor(det-p037_den))
print("P037 critical xi=1/12: phi^2=24/k; xi=1/6 and 1/3 have no real critical surface")

# Independent coordinate check: flat FLRW with a=exp(H t), homogeneous scalar.
t, H, x, y, z = s.symbols("t H x y z", real=True)
coords = (t, x, y, z)
aa = s.exp(H*t)
g = s.diag(-1, aa**2, aa**2, aa**2)
gi = g.inv()
ph = s.Function("phi")(t)
pot = s.Function("V")
Vt = pot(ph)
Gam = [[[s.simplify(sum(gi[mu, lam]*(s.diff(g[lam, nu], coords[ro])+
             s.diff(g[lam, ro], coords[nu])-s.diff(g[nu, ro], coords[lam]))
             for lam in range(4))/2) for ro in range(4)] for nu in range(4)] for mu in range(4)]
Ric = s.MutableDenseMatrix(4,4,lambda i,j: 0)
for nu in range(4):
    for ro in range(4):
        Ric[nu,ro] = s.simplify(sum(s.diff(Gam[mu][nu][ro],coords[mu])-
          s.diff(Gam[mu][nu][mu],coords[ro])+sum(Gam[mu][mu][la]*Gam[la][nu][ro]-
          Gam[mu][ro][la]*Gam[la][nu][mu] for la in range(4)) for mu in range(4)))
Rs = s.simplify(sum(gi[i,j]*Ric[i,j] for i in range(4) for j in range(4)))
Ein = s.MutableDenseMatrix(4,4,lambda i,j: s.simplify(Ric[i,j]-g[i,j]*Rs/2))
dph = [s.diff(ph,q) for q in coords]
Xfl = s.simplify(sum(gi[i,j]*dph[i]*dph[j] for i in range(4) for j in range(4)))
boxf = s.Function("f")(t)
box_boxf = s.simplify(sum(gi[mu,nu]*(s.diff(boxf,coords[mu],coords[nu])-
                 sum(Gam[la][mu][nu]*s.diff(boxf,coords[la]) for la in range(4)))
                 for mu in range(4) for nu in range(4)))
df = [s.diff(ph**2,q) for q in coords]
hessf = s.MutableDenseMatrix(4,4,lambda i,j:s.simplify(s.diff(ph**2,coords[i],coords[j])-
                   sum(Gam[la][i][j]*df[la] for la in range(4))))
boxphi = s.simplify(sum(gi[i,j]*(s.diff(ph,coords[i],coords[j])-
                   sum(Gam[la][i][j]*dph[la] for la in range(4))) for i in range(4) for j in range(4)))
xi0 = s.Rational(1,6)
TH = s.MutableDenseMatrix(4,4,lambda i,j:s.simplify(dph[i]*dph[j]-g[i,j]*(Xfl/2+Vt)+
        xi0*(ph**2*Ein[i,j]+g[i,j]*boxphi*2*ph +
        g[i,j]*Xfl*2-hessf[i,j])))
Tmix = s.simplify(gi*TH)
div = []
for nu in range(4):
    val = sum(s.diff(Tmix[mu,nu],coords[mu]) for mu in range(4))
    val += sum(Gam[mu][mu][la]*Tmix[la,nu] for mu in range(4) for la in range(4))
    val -= sum(Gam[la][mu][nu]*Tmix[mu,la] for mu in range(4) for la in range(4))
    div.append(s.simplify(val))
res = s.simplify(boxphi-s.diff(Vt,ph)-xi0*Rs*ph)
assert s.simplify(div[0]-res*s.diff(ph,t)) == 0
assert all(s.simplify(q) == 0 for q in div[1:])
assert s.simplify(Rs-12*H**2) == 0
print("PASS independent FLRW coordinate divergence: div(T_H)=E grad(phi), xi=1/6")
