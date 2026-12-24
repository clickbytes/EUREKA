"""R219/F01/F05 exact scalar operator and source-free Maxwell controls."""
import sympy as sp

x0,x1,x2,z = coords = sp.symbols("x0 x1 x2 z", real=True)
ell, m0, c, hbar = sp.symbols("ell m0 c hbar", positive=True)
xi = sp.symbols("xi", real=True)
eta = sp.diag(-1,1,1,1)

def box(metric, field):
    inverse = metric.inv()
    volume = sp.sqrt(-metric.det())
    grad = inverse*sp.Matrix([sp.diff(field, coord) for coord in coords])
    return sp.simplify(sum(sp.diff(volume*grad[i],coords[i]) for i in range(4))/volume)

def scalar_curvature(metric):
    """Direct Christoffel/Ricci contraction using the declared sign convention."""
    inverse = metric.inv()
    gamma = [[[sp.simplify(sum(
        inverse[a,d]*(sp.diff(metric[d,b],coords[c0])+sp.diff(metric[d,c0],coords[b])
                      -sp.diff(metric[b,c0],coords[d]))
        for d in range(4))/2)
        for c0 in range(4)] for b in range(4)] for a in range(4)]
    ricci = sp.Matrix(4,4,lambda i,j: sp.simplify(sum(
        sp.diff(gamma[k][i][j],coords[k])-sp.diff(gamma[k][i][k],coords[j])
        +sum(gamma[k][k][d]*gamma[d][i][j]-gamma[k][j][d]*gamma[d][i][k]
             for d in range(4)) for k in range(4))))
    return sp.simplify(sp.trace(inverse*ricci))

omega = sp.Function("Omega", positive=True)(z)
new_metric = omega**2*eta
R_new = scalar_curvature(new_metric)
assert sp.simplify(R_new+6*sp.diff(omega,z,2)/omega**3) == 0
for profile, residual in [(sp.Integer(2),sp.Integer(0)),
                          (1+z/ell,sp.Integer(0)),
                          (1+z**2/ell**2, 2/(ell**2+z**2))]:
    substitution = {omega:profile}
    formed_residual = (sp.diff(omega,z,2)/omega).subs(substitution).doit()
    assert sp.simplify(formed_residual-residual) == 0
    assert sp.simplify(R_new.subs(substitution).doit()+6*residual/profile**2) == 0

# Time derivatives carry the Lorentzian sign.
time_profile = sp.exp(x0/ell)
assert sp.simplify(scalar_curvature(time_profile**2*eta)-6/(ell**2*time_profile**2)) == 0

# Nonflat base with an independent conformal factor and arbitrary field.
base_scale = sp.exp(x1/ell)
g = base_scale**2*eta
omega2 = sp.exp(z/ell)
gt = omega2**2*g
R = scalar_curvature(g)
Rt = scalar_curvature(gt)
K = box(g,omega2)/omega2
assert sp.simplify(omega2**2*Rt-R+6*K) == 0
psi = sp.Function("psi")(*coords)
assert sp.simplify(box(gt,psi/omega2)-(box(g,psi)-K*psi)/omega2**3) == 0
mass = sp.Function("m", positive=True)(*coords)
D = box(g,psi)-xi*R*psi-mass**2*c**2/hbar**2*psi
Dt = box(gt,psi/omega2)-xi*Rt*psi/omega2-m0**2*c**2/hbar**2*psi/omega2
residual = mass**2*c**2/hbar**2-omega2**2*m0**2*c**2/hbar**2+(6*xi-1)*K
assert sp.simplify(Dt-(D+residual*psi)/omega2**3) == 0

# Inverse-linear profile on z>0 with an exact plane-factor scalar solution.
# Use an explicitly positive coordinate symbol for the square-root volume branch.
zp = sp.symbols("zp", positive=True)
# Compute from general positive function, then substitute z>0 branch explicitly.
inverse_profile = ell/z
k = sp.symbols("k", real=True)
plane = sp.exp(sp.I*k*(x1-x0))
solution = (z/ell)**2*plane
assert sp.simplify(box(eta,solution)-2/z**2*solution) == 0
inverse_R = R_new.subs(omega,inverse_profile).doit()
assert sp.simplify(inverse_R+12/ell**2) == 0
generic_box = box(new_metric,solution/omega)
# Since Omega positive throughout, substitution holds on positive-z patch.
new_box = generic_box.subs(omega,inverse_profile).doit()
mapped = solution/inverse_profile
exact_residual = new_box-xi*inverse_R*mapped-2/ell**2*mapped
assert sp.simplify(exact_residual-2*(6*xi-1)*z**3/ell**5*plane) == 0
assert sp.simplify(exact_residual.subs(xi,sp.Rational(1,6))) == 0
assert sp.simplify(exact_residual.subs(xi,0)+2*z**3/ell**5*plane) == 0
assert sp.simplify((exact_residual.subs(xi,0)/plane).subs(z,zp)).is_nonzero

# Independent Maxwell plane field: the coordinate density multiplying F^up
# cancels identically in all positive four-dimensional conformal factors.
A0 = sp.symbols("A0", real=True)
potential = sp.Matrix([0,0,A0*sp.cos(k*(x1-x0)),0])
F = potential.jacobian(coords).T-potential.jacobian(coords)
assert all(sp.simplify(sp.diff(F[i,j],coords[l])+sp.diff(F[j,l],coords[i])
                       +sp.diff(F[l,i],coords[j])) == 0
           for i in range(4) for j in range(4) for l in range(4))
Fup = eta*F*eta
for metric in (eta,new_metric):
    density = sp.sqrt(-metric.det())
    density_Fup = density*metric.inv()*F*metric.inv()
    assert (density_Fup-Fup).applyfunc(sp.simplify) == sp.zeros(4)
    for j in range(4):
        assert sp.simplify(sum(sp.diff(density_Fup[i,j],coords[i]) for i in range(4))) == 0
print("PASS R219 F01 and F05 scalar operator, curvature signs, affine/quadratic exceptions, exact scalar obstruction and Maxwell control")
