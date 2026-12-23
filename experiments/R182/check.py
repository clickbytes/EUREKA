"""R182. Exact surface moment, curvature defect, rigidity and cap controls."""

import sympy as sp


def equal(left, right):
    error = sp.simplify(left-right)
    if error != 0:
        raise AssertionError(error)


# F01. Tangential derivative of r-s*nu and its trace in an orthonormal frame.
s, R, p, area, volume = sp.symbols("s R p area volume", positive=True)
a, b, d = sp.symbols("a b d", real=True)
B = sp.Matrix([[a, b], [b, d]])
H, K = B.trace()/2, B.det()
I = sp.eye(2)
tangent = I-s*B
equal(tangent.trace(), 2-2*s*H)
sphere_area = 4*sp.pi*R**2
sphere_volume = 4*sp.pi*R**3/3
equal(R*sphere_area, 3*sphere_volume)

# F02. Symmetric third derivatives in geodesic coordinates at one point.
# Codazzi gives a_y=b_x and b_y=d_x.
ax, ay, by, dy = sp.symbols("ax ay by dy")
Bx, By = sp.Matrix([[ax, ay], [ay, by]]), sp.Matrix([[ay, by], [by, dy]])
newton = 2*H*I-B
for j in range(2):
    equal(Bx[0, j]+By[1, j], (Bx, By)[j].trace())
equal((newton*tangent).trace(), 2*H-2*s*K)
equal(H**2-K, (a-d)**2/4+b**2)

# F03. h is the support-weighted mean. U = integral s H^2, J = integral H.
# By the two surface identities integral s H = area and integral s K = J.
h = area/(3*volume)
sigma = 3*p*volume/(2*area)
equal(2*sigma*h, p)
equal(sigma*area, 3*p*volume/2)
U, J, lo, hi = sp.symbols("U J lo hi", real=True)
defect = U-J
variance = U-2*h*area+h**2*3*volume
equal(defect, variance+h*area-J)
# Integrate the nonnegative product s(hi-H)(H-lo).
product = (hi+lo)*area-U-3*volume*lo*hi
equal(defect+product+J-lo*area, (h-lo)*(3*volume*(hi-h)+area))
equal((hi-lo)**2/4-(h-lo)*(hi-h), (h-(hi+lo)/2)**2)
equal(defect.subs({U: 3*volume*h**2, J: area*h}), 0)

# F04. Derivative of the proposed center r-nu/h is zero at B=hI.
equal((I-(h*I)/h).norm(), 0)
equal(h.subs({area: sphere_area, volume: sphere_volume}), 1/R)
equal(sigma.subs({area: sphere_area, volume: sphere_volume}), p*R/2)
equal((sigma*area+3*p*volume).subs(p, 0), 0)
equal(sigma*area+3*p*volume, 9*p*volume/2)
# With zero pressure and tension the normal law does not fix curvature.
equal(2*sigma.subs(p, 0)*H, 0)
# If s vanishes, a pointwise zero weighted defect need not fix B.
equal((s*(H**2-K)).subs(s, 0), 0)
equal((H**2-K).subs({a: 1, b: 0, d: 0}), sp.Rational(1, 4))
# An open cylinder has H>0 but nonzero defect; a boundary term is missing.
cylinder = {a: 1/R, b: 0, d: 0, s: R}
equal((H**2-K).subs(cylinder), 1/(4*R**2))
equal(tangent.trace().subs(cylinder), 1)

# F05. Use j for the hoop curvature called H in R181. Mean curvature
# here is (2j+rj')/2. The graph is valid for rj<1.
r, eps, t = sp.symbols("r eps t", positive=True)
j = sp.Function("j", positive=True)(r)
kmer = j+r*j.diff(r)
mean = (j+kmer)/2
equal(mean**2-j*kmer, (r*j.diff(r))**2/4)
ns = p/(2*j)
nt = ns*(1-r*j.diff(r)/j)
equal(ns.diff(r)+(ns-nt)/r, 0)
equal(ns*kmer+nt*j, p)
chi = sp.Function("chi", nonnegative=True)
profile = (1+chi(r/(eps*R)))/R


def scaled(expr):
    return expr.subs(j, profile).doit().subs(r, t*eps*R)


equal(scaled(mean), (1+chi(t)+t*chi(t).diff(t)/2)/R)
equal(scaled(nt-ns), -p*R*t*chi(t).diff(t)/(2*(1+chi(t))**2))
for value in (1, 2):
    equal(mean.subs(j, value/R).doit(), value/R)
slope = -r*j/sp.sqrt(1-(r*j)**2)
equal(1+slope**2, 1/(1-(r*j)**2))
# On the cap rj <= 2 eps < 1/2. With the height matched to the
# sphere at the join, z >= R sqrt(1-eps^2), giving s >= z sqrt(1-4eps^2).
cap_bound = sp.integrate(2*sp.pi*r, (r, 0, eps*R))/sp.sqrt(1-4*eps**2)
equal(sp.limit(cap_bound/eps**2, eps, 0, dir="+"), sp.pi*R**2)
equal(sp.limit(R*sp.sqrt((1-eps**2)*(1-4*eps**2)), eps, 0, dir="+"), R)
factor = sp.symbols("factor", positive=True)
equal((kmer/factor)*(factor*ns)+(j/factor)*(factor*nt), p)
equal((factor*nt-factor*ns)*factor**2, factor**3*(nt-ns))

print("R182 F01–F05: surface moments, defect bounds, sphere and local cap controls PASS")
