"""R218/F01/F05: exact algebra for prescribed electromagnetic test fields."""
import sympy as sp

x, t = sp.symbols("x t", real=True)
c, m0 = sp.symbols("c m0", positive=True)
q = sp.symbols("q", real=True)
u, acc = sp.symbols("u acc", real=True)
mass = sp.Function("m")(t, x)
potential = sp.Function("phi")(t, x)
vector = sp.Function("A")(t, x)
gamma = 1/sp.sqrt(1-u**2/c**2)
# In the timelike branch use t as coordinate time.
lagrangian = -mass*c**2/gamma + q*(vector*u-potential)
p = sp.diff(lagrangian, u)
def total_derivative(expr):
    return sp.diff(expr, t)+u*sp.diff(expr, x)+acc*sp.diff(expr, u)

force_euler = total_derivative(p)-sp.diff(lagrangian, x)
E = -sp.diff(potential, x)-sp.diff(vector, t)
predicted_acc = -(1-u**2/c**2)*(c**2*sp.diff(mass, x)+u*sp.diff(mass, t))/mass + q*E/(mass*gamma**3)
assert sp.simplify(force_euler.subs(acc, predicted_acc)) == 0
assert sp.simplify(predicted_acc.subs(u, 0)+c**2*sp.diff(mass, x)/mass-q*E/mass) == 0
gauge = sp.Function("chi")(t, x)
gauge_changed = lagrangian.subs({vector: vector+sp.diff(gauge,x),
                                 potential: potential-sp.diff(gauge,t)})
assert sp.expand(gauge_changed-lagrangian-q*total_derivative(gauge)) == 0

# Exact normalized four-velocity at a representative boost, general gradient
# components and arbitrary electromagnetic components.
eta = sp.diag(-1,1,1,1)
U = c*sp.Matrix([sp.Rational(5,4), sp.Rational(3,4), 0, 0])
assert (U.T*eta*U)[0] == -c**2
P = sp.eye(4)+U*U.T*eta/c**2
assert P*U == sp.zeros(4,1)
assert P*P == P
gradient = sp.Matrix(sp.symbols("h0:4", real=True))
f01, f02, f03, f12, f13, f23 = sp.symbols("f01 f02 f03 f12 f13 f23", real=True)
F = sp.Matrix([[0,f01,f02,f03],[-f01,0,f12,f13],[-f02,-f12,0,f23],[-f03,-f13,-f23,0]])
Omega = sp.symbols("Omega", positive=True)
F_raised = eta*F
a = -c**2*P*eta*gradient + q/(m0*Omega)*F_raised*U
assert sp.simplify((U.T*eta*a)[0]) == 0
# Connection difference evaluated directly, with gradient omega in inverse metres.
connection_term = sp.zeros(4,1)
phi_raised = eta*gradient
for k in range(4):
    for i in range(4):
        for j in range(4):
            delta_connection = (int(k == i)*gradient[j]+int(k == j)*gradient[i]
                                -eta[i,j]*phi_raised[k])
            connection_term[k] += delta_connection*U[i]*U[j]
a_conformal = (a-U*(gradient.T*U)[0]+connection_term)/Omega**2
assert (a_conformal-q/m0*(F_raised/Omega**2)*(U/Omega)).applyfunc(sp.simplify) == sp.zeros(4,1)

# Minkowski covectors with nonconstant fields, all coordinates in metres.
z0,z1,z2,z3 = coords = sp.symbols("z0 z1 z2 z3", real=True)
A_cov = sp.Matrix([z1**2, z2*z3, z0*z1, z3*z0])
F_cov = A_cov.jacobian(coords).T-A_cov.jacobian(coords)
F_up = eta*F_cov*eta
def div_antisym(tensor):
    return sp.Matrix([sum(sp.diff(tensor[i,j],coords[i]) for i in range(4))
                      for j in range(4)])
# The scalar-potential divergence contributes -2 and A_3 contributes +1.
assert div_antisym(F_up)[0] == -1
assert sum(sp.diff(div_antisym(F_up)[j],coords[j]) for j in range(4)) == 0
omega_x = sp.exp(z0*z1+z2+z3**2)
sqrt_g_tilde = omega_x**4
F_up_tilde = F_up/omega_x**4
assert (div_antisym(sqrt_g_tilde*F_up_tilde)/sqrt_g_tilde
        -div_antisym(F_up)/omega_x**4).applyfunc(sp.simplify) == sp.zeros(4,1)
# A constant tensor F has no coordinate divergence even with nonconstant Omega.
assert div_antisym(sqrt_g_tilde*F/omega_x**4) == sp.zeros(4,1)
# Dimension controls: the conformal density multiplier of a two-form
# depends on n. In 5D a constant vacuum F in the original metric with
# Omega=exp(z0) yields a nonzero divergence in the transformed metric.
for dimension in (3, 4, 5):
    qcoords = sp.symbols(f"w0:{dimension}", real=True)
    metric = sp.diag(-1, *([1]*(dimension-1)))
    omega = sp.exp(qcoords[0])
    g_new = omega**2*metric
    density_new = sp.sqrt(-g_new.det())
    form_new = sp.zeros(dimension)
    form_new[0,1] = -1
    form_new[1,0] = 1
    field_new = g_new.inv()*form_new*g_new.inv()
    density_div = sp.diff(density_new*field_new[0,1],qcoords[0])
    assert sp.simplify(density_div-(dimension-4)*omega**(dimension-4)) == 0
# Charge flux density and current continuity are preserved with J_tilde = J/Omega**4.
J = div_antisym(F_up)
J_tilde = J/omega_x**4
assert (sqrt_g_tilde*J_tilde-J).applyfunc(sp.simplify) == sp.zeros(4,1)
assert sp.simplify(sum(sp.diff(sqrt_g_tilde*J_tilde[j],coords[j]) for j in range(4))) == 0
print("PASS R218 F01 and F05: action, gauge, SI sign, orthogonality, conformal force and Maxwell flux")
