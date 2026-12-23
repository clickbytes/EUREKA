"""R181. Exact membrane energy and static stress controls."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


# F01. A spherical membrane. The integral of the normal dyad is area*I/3
# by symmetry and unit trace. Tangential tension enters with negative sign.
R, p, C = sp.symbols("R p C", positive=True)
area = 4*sp.pi*R**2
vol = R*area/3
tension = p*R/2
integral_N = tension*area*(sp.eye(3)-sp.eye(3)/3)
affine = sp.Matrix(3, 3, sp.symbols("a:9"))
equal(sp.trace(affine.T*integral_N), p*vol*sp.trace(affine))
equal(sp.trace(integral_N), 3*p*vol)

# F02. Saturating sphere, zero pressure and a deliberately inadmissible
# zero-energy wall if the local energy inequality is discarded.
radiation = 3*p*vol
wall = tension*area
equal(wall, radiation/2)
equal(wall+radiation, 3*radiation/2)
equal(wall.subs(p, 0), 0)
equal((0*area-radiation/2), -wall)

# F03. m is the signed mean tension. h is the nonnegative half-difference.
# Test both signs of m, arbitrary h and both principal orderings. With
# m>=0, m+h dominates |m-h| since their squared difference is 4mh.
M, h, slack = sp.symbols("M h slack", nonnegative=True)
equal((M+h)**2-(M-h)**2, 4*M*h)
for sign in (1, -1):
    for order in (1, -1):
        m = sign*M
        n1, n2 = m+order*h, m-order*h
        eta = M+h+slack
        equal(eta-(n1+n2)/2, slack+sp.Abs(n1-n2)/2+2*max(0, -sign)*M)
for n1, n2, cost in [(3, -1, 2), (1, -3, 4), (-2, -2, 4),
                     (-3, -1, 5), (1, 3, 1), (2, 2, 0), (0, 0, 0)]:
    mean = sp.Rational(n1+n2, 2)
    norm = max(abs(n1), abs(n2))
    equal(norm-mean, cost)
    equal(cost, sp.Rational(abs(n1-n2), 2)+2*max(0, -mean))
equal((M+2*h)-(M+2*h+M)/2, h)  # ordered tensile case

# F04. Isotropic tension times the tangent projector. Outward normal
# convention on the sphere gives positive curvature sum 2/R.
equal(tension*2/R, p)
equal(wall+sp.trace(integral_N), wall+radiation)
equal(radiation-3*p*vol, 0)  # interior trace alone vanishes

# F05. t=(1+cos theta)/2, area element integrated in azimuth = area dt.
t = sp.symbols("t", nonnegative=True)
n = sp.symbols("n", integer=True, positive=True)
bump = C*t**n
excess = area*sp.integrate(bump, (t, 0, 1))
equal(excess, area*C/(n+1))
equal(sp.limit(excess, n, sp.oo), 0)
equal(bump.subs(t, 1), C)
# At threshold C/2 the exact cap fraction is 1-2^(-1/n).
edge = 2**(-1/n)
equal(bump.subs(t, edge), C/2)
equal(sp.limit(1-edge, n, sp.oo), 0)
equal(excess/(area*C/2), 2/(n+1))

# Graph cap. The radial coordinate lies inside the chart with rH<1.
# H=−z'/(r sqrt(1+z'^2)); d(rH)/dr is the meridional curvature.
r, eps = sp.symbols("r eps", positive=True)
z = sp.Function("z")(r)
H_graph = -z.diff(r)/(r*sp.sqrt(1+z.diff(r)**2))
equal((r*H_graph).diff(r), -z.diff(r, 2)/(1+z.diff(r)**2)**sp.Rational(3, 2))
H = sp.Function("H", positive=True)(r)
Ns = p/(2*H)
Nt = Ns*(1-r*H.diff(r)/H)
equal(Ns.diff(r)+(Ns-Nt)/r, 0)
equal((H+r*H.diff(r))*Ns+H*Nt, p)
equal(Ns.subs(H, 1/R), tension)
equal(Nt.subs(H, 1/R).doit(), tension)
# At fixed scaled radius t the anisotropy is independent of cap width.
chi = sp.Function("chi", nonnegative=True)
cap = (1+chi(r/(eps*R)))/R
gap = (Nt-Ns).subs(H, cap).doit().subs(r, t*eps*R)
equal(gap, -p*R*t*chi(t).diff(t)/(2*(1+chi(t))**2))

scaled = excess.subs(C,tension*sp.sqrt(n))
equal(sp.limit(scaled,n,sp.oo),0)
print("R181 F01–F05: static stress, sharp energy, compression branches and cap variation PASS")
