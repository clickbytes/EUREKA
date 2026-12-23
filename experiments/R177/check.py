"""R177. Exact controls for conformal rewriting on the timelike cone."""

import sympy as sp


def equal(left, right):
    delta = left-right
    for term in (delta if isinstance(delta, sp.MatrixBase) else [delta]):
        error = sp.simplify(term)
        if error != 0:
            raise AssertionError(error)


c, m0, omega, q, scale = sp.symbols("c m0 Omega q scale", positive=True)
metric = sp.diag(-1, 1, 1, 1)

# F01. q=-g(V,V)>0. Keep the positive proper-time branch.
w = sp.sqrt(q)/c
w_tilde = sp.sqrt(omega**2*q)/c
equal(w_tilde, omega*w)
equal(-m0*c**2*w_tilde, -(m0*omega)*c**2*w)

# F02. Timelike test directions span the ten symmetric components in 4D.
basis = [sp.eye(4)[:, i] for i in range(4)]
rays = [basis[0]]
for i in range(1, 4):
    rays.extend(2*basis[0]+s*basis[i] for s in (-1, 1))
for i, j in ((1, 2), (1, 3), (2, 3)):
    rays.append(2*basis[0]+basis[i]+basis[j])
rows = []
for r in rays:
    if (r.T*metric*r)[0] >= 0:
        raise AssertionError("non-timelike direction")
    rows.append([r[i]*r[j]*(1 if i == j else 2)
                 for i in range(4) for j in range(i, 4)])
equal(sp.Matrix(rows).rank(), 10)
equal((m0/scale)*(omega*scale), m0*omega)
equal((m0*omega)/(scale*m0*omega), 1/scale)

# F03. Components in the ct,z plane, gamma positive on |V|<c.
V, T, G = sp.symbols("V T G", real=True)
g = sp.diag(-1, 1)
gamma = 1/sp.sqrt(1-V**2/c**2)
U = gamma*sp.Matrix([c, V])
Ut = U/omega
phi = sp.Matrix([T/c, G])
rate = phi.dot(U)
equal(U.dot(g*U), -c**2)
equal(Ut.dot(omega**2*g*Ut), -c**2)
force = -c**2*g.inv()*phi-U*rate
equal(U.dot(g*force), 0)
connection = 2*U*rate-U.dot(g*U)*g.inv()*phi
equal((force-U*rate+connection)/omega**2, sp.zeros(2, 1))
coordinate = -(1-V**2/c**2)*(c**2*G+V*T)
equal(gamma*U.diff(V)*coordinate, force)
equal(force[1].subs(V, 0), -c**2*G)
equal(force.subs({G: -G, T: -T}), -force)

# F04. Phase rates in rad/s rescale inversely to proper time.
nu, dt, h, hbar = sp.symbols("nu dt h hbar", positive=True)
equal(2*sp.pi*(nu/omega)*(omega*dt), 2*sp.pi*nu*dt)
equal(m0*omega*c**2*dt/hbar, m0*c**2*(omega*dt)/hbar)
# A fixed arbitrary gap need not give the Compton response.
gap_phase = (h*nu)*dt/hbar
equal(gap_phase.diff(omega), 0)
equal((m0*omega*c**2*dt/hbar).diff(omega), m0*c**2*dt/hbar)
z, lam = sp.symbols("z lambda", real=True)
profile = sp.exp(lam*z)
equal(profile.subs(z, 0), 1)
equal(profile.diff(z).subs(z, 0), lam)
null = basis[0]+basis[1]
equal(null.dot(omega**2*metric*null), 0)

# F05. Two nonparallel timelike directions suffice to kill a common
# gradient difference hidden from all projected forces.
def projector(r):
    return sp.eye(4)-r*(r.T*metric)/r.dot(metric*r)


P, Q = projector(rays[0]), projector(rays[1])
equal(P.rank(), 3)
equal(P.col_join(Q).rank(), 4)
equal(P*rays[0], sp.zeros(4, 1))
# Two nonproportional constant metrics have zero Christoffel symbols.
# diag(-1,1/2,1,1) keeps every g-timelike line timelike but changes its cone.
other = sp.diag(-1, sp.Rational(1, 2), 1, 1)
equal(null.dot(other*null), -sp.Rational(1, 2))
for tensor in (metric, other):
    for coord in sp.symbols("ct x y z"):
        equal(tensor.diff(coord), sp.zeros(4))

print("R177 F01–F05: cone, normalization, geodesic, clock and trajectory controls PASS")
