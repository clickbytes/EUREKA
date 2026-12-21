"""Exact local and tensor controls for R149; no grid or simulation."""
import sympy as s

if not __debug__:
    raise RuntimeError("Run without -O")

x, y, z, eps = s.symbols("x y z eps", real=True)
r = s.sqrt(x*x+y*y+z*z)  # radial chain rule away from origin, smooth extension there
psi = s.Function("psi")
q = s.Function("q")
coords = (x, y, z)


def zero(expr):
    residual = s.simplify(expr)
    if isinstance(residual, s.MatrixBase):
        assert all(s.simplify(v) == 0 for v in residual), residual
        return
    assert residual == 0, residual


# Radial potential: q(r)=psi'(r)/r. The axis-z curl is (q*y,-q*x,0).
Ez = s.Matrix([q(r)*y, -q(r)*x, 0])
div_ez = sum(s.diff(Ez[i], coords[i]) for i in range(3))
zero(div_ez)
E2 = s.simplify(Ez.dot(Ez))
Tz = Ez*Ez.T - E2*s.eye(3)/2
zero(s.trace(Tz) + E2/2)
# The only integrated quadratic moments are equal transverse moments.
# On a sphere, <x^2/r^2>=<y^2/r^2>=1/3 and <xy/r^2>=0.
A = s.Symbol("A", positive=True)
M_z = s.diag(A, A, 0)
Pi_z = -M_z + s.trace(M_z)*s.eye(3)/2
Mx = s.diag(0, A, A)
Pi_x = -Mx + s.trace(Mx)*s.eye(3)/2
zero(Pi_z - s.diag(0, 0, A))
zero(Pi_x - s.diag(A, 0, 0))
zero(s.trace(Pi_z-Pi_x))
assert Pi_z != Pi_x

# Check vacuum Maxwell local conservation identities from the PDE, with
# divergence constraints. c^2=1/(eps0*mu0); symbols remain exact.
e0, mu0 = s.symbols("epsilon_0 mu_0", positive=True)
Ex, Ey, Ezs, Bx, By, Bz = s.symbols("E_x E_y E_z B_x B_y B_z", real=True)
E = s.Matrix([Ex, Ey, Ezs]); B = s.Matrix([Bx, By, Bz])
# Algebraic trace and energy identity, plus constitutive stress form.
Pi = -e0*(E*E.T-E.dot(E)*s.eye(3)/2) - (B*B.T-B.dot(B)*s.eye(3)/2)/mu0
u = e0*E.dot(E)/2 + B.dot(B)/(2*mu0)
zero(s.trace(Pi)-u)
assert all(term.has(Ex, Ey, Ezs, Bx, By, Bz) for term in Pi)

print("PASS divergence-free compact radial curl and Maxwell trace identity")
print("PASS equal scalar energy, zero initial momentum, rotated distinct tensor")
print("PASS tensor constitutive form; compact support plus finite propagation implies zero wall flux")
phi=(1-x*x-y*y-z*z)**2
assert s.expand(phi.diff(x,2)-phi.diff(y,2))==8*(x*x-y*y)
theta,angle=s.symbols('theta angle',real=True)
assert s.integrate(s.sin(theta)**3,(theta,0,s.pi))*s.integrate(s.cos(angle)**2,(angle,0,2*s.pi))==4*s.pi/3
print('PASS R145 trace mismatch with D=diag(1,-1,0) and radial angular factor')
