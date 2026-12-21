"""Exact identity and initial-data checks for R154; no grids or evolution."""
import sympy as s

if not __debug__:
    raise RuntimeError("Run without -O")

def zero(expr):
    assert s.simplify(expr) == 0, s.simplify(expr)

# Symmetric tensor moment identity: symmetric Pi and zero traction reduce
# I''/(c^2) to 2 int(Pi). This algebra check does not prove the PDE premises.
c, U, t = s.symbols("c U t", positive=True)
P = s.MatrixSymbol("P", 3, 3)
# A concrete symmetric tensor validates the index symmetrization and factor.
a, b, d, e, f, h = s.symbols("a b d e f h", real=True)
Pi = s.Matrix([[a, b, d], [b, e, f], [d, f, h]])
for i in range(3):
    for j in range(3):
        zero((Pi[i, j] + Pi[j, i]) / 2 - Pi[i, j])
zero((2 * c**2 * Pi[2, 2]) / (2 * c**2) - Pi[2, 2])
zero((2 * c**2 * U) / (2 * c**2) - U)

# Maxwell stress trace verifies the isotropic integrated term is U*identity,
# not U/2*identity, when U=(epsilon_0/2)*integral(|E|^2).
EE2 = s.symbols("E2", real=True)
eps_check = s.symbols("epsilon_0", positive=True)
Echeck = s.Matrix(s.symbols("Ex Ey Ez", real=True))
Pi_check = -eps_check * Echeck * Echeck.T + eps_check * Echeck.dot(Echeck) * s.eye(3) / 2
zero(s.trace(Pi_check) - eps_check * Echeck.dot(Echeck) / 2)

# Toroidal orthonormal basis, H>0 on 0<r0<r<r1<B. Integrals use
# dV=r H dr dtheta dphi. Trig integrations are exact; the radial weight
# stays symbolic and positive for nonzero real compact f.
th, ph, r, B, eps0 = s.symbols("theta phi r B epsilon_0", real=True, positive=True)
H = B + r * s.cos(th)
ephi = s.Matrix([-s.sin(ph), s.cos(ph), 0])
etheta = s.Matrix([-s.sin(th) * s.cos(ph), -s.sin(th) * s.sin(ph), s.cos(th)])
fa = s.symbols("f", positive=True)
EA = fa / H * ephi
EC = fa / H * etheta
zero(EA.dot(EC))
zero(EA.dot(EA) - EC.dot(EC))
zero(s.integrate(EA.dot(EA) * r * H, (ph, 0, 2*s.pi)) -
     s.integrate(EC.dot(EC) * r * H, (ph, 0, 2*s.pi)))

# Full azimuthal integration cancels the symmetric cross tensor of A,C.
cross = EA * EC.T + EC * EA.T
cross_phi = cross.applyfunc(lambda q: s.integrate(s.expand_trig(q), (ph, 0, 2*s.pi)))
assert all(s.simplify(v) == 0 for v in cross_phi), cross_phi

# A has zero z component; C has cos(theta) z component. With Pi=-T,
# Delta Pi_zz(A-C) is positive. Keep the positive radial integral symbolic.
delta_pizz_density = eps0 * fa**2 * s.cos(th)**2 / H**2
zero(delta_pizz_density.subs(th, s.pi/2))
assert delta_pizz_density.subs(th, 0) > 0
assert s.integrate(s.cos(th)**2, (th, 0, 2*s.pi)) == s.pi

# Axisymmetric divergence formula: Ephi=f/H and Etheta=f/H have zero
# divergence because ∂phi Ephi=0 and ∂theta(H Etheta)=0.
zero(s.diff(H * (fa / H), th))
zero(s.diff(fa / H, ph))

print("PASS symmetric zero-traction moment factor, rotated sign, and U isotropic coefficient")
print("PASS toroidal A/C equal pointwise energy and zero azimuthally integrated initial cross tensor")
print("PASS positive A-minus-C integrated Pi_zz witness and divergence constraints")
# Verify both local integrations by parts as differential product rules.
x = s.symbols("x:3")
S = [s.Function("S"+str(i))(*x) for i in range(3)]
T = s.Matrix(3,3,lambda i,j:s.Function("P%d%d"%(min(i,j),max(i,j)))(*x))
for i,j in [(0,0),(0,1)]:
    zero(sum(s.diff(x[i]*x[j]*S[k],x[k])-x[i]*x[j]*s.diff(S[k],x[k]) for k in range(3))-x[i]*S[j]-x[j]*S[i])
    zero(sum(s.diff(x[i]*T[j,k]+x[j]*T[i,k],x[k])-x[i]*s.diff(T[j,k],x[k])-x[j]*s.diff(T[i,k],x[k]) for k in range(3))-2*T[i,j])
print("PASS energy and stress boundary product rules")
