"""Exact four-speed controls for R160 arm E; no sampling or grids."""
import sympy as s

r, a, M, c, p = s.symbols('r a M c p', positive=True)
r1, r2, r3, r4 = [s.Rational(n,d) for n,d in [(4,5),(3,5),(1,2),(1,3)]]
Y0 = 10 - 8 - 1 + 8*r + r**2  # R159 exact control: Q=10, m=8, j=2 J
ys = [s.simplify(Y0.subs(r, x)) for x in (r1, r2, r3, r4)]
assert ys == [s.Rational(n,d) for n,d in [(201,25),(154,25),(21,4),(34,9)]]

def divided_difference(xs, vals):
    out = vals[:]
    for order in range(1, len(xs)):
        out = [(out[i+1]-out[i])/(xs[i+order]-xs[i]) for i in range(len(xs)-order)]
    return s.factor(out[0])

# A four-speed discriminator for departure from the R159 quadratic.
D3 = divided_difference([r1,r2,r3,r4], ys)
assert D3 == 0
pert = a*(r-r1)*(r-r2)*(r-r3)
yp = Y0 + pert
assert [s.simplify(yp.subs(r,x)-Y0.subs(r,x)) for x in (r1,r2,r3)] == [0,0,0]
assert s.factor(yp.subs(r,r4)-Y0.subs(r,r4)) == a*(r4-r1)*(r4-r2)*(r4-r3)
assert divided_difference([r1,r2,r3,r4], [yp.subs(r,x) for x in (r1,r2,r3,r4)]) == a

# Finite-data obstruction: a smooth even Legendre perturbation and its slope
# vanish at all four measured momenta, but it changes the law between them.
ps = [M*c*s.sqrt(1-x**2)/x for x in (r1,r2,r3,r4)]  # p=M c beta/r with beta=sqrt(1-r^2)
q = p**2
phi = p**4*s.prod((q-z**2)**2 for z in ps)
assert all(s.diff(phi,p,i).subs(p,0)==0 for i in range(3))
assert all(s.simplify(phi.subs(p,z)) == 0 for z in ps)
assert all(s.simplify(s.diff(phi,p).subs(p,z)) == 0 for z in ps)
assert s.factor(phi) != 0

# Quantitative regularity certificate: for |Y'''| <= K, the residual from
# quadratic interpolation through the first three speeds is bounded by
# K/6 times the product of the three separations.
sep = s.prod(abs(r4-x) for x in (r1,r2,r3))
bound = s.factor(sep/6)
assert bound == s.Rational(7, 2025)
print('PASS four-speed divided difference, exact cubic witness, Legendre finite-data alias, and regularity bound K*7/2025 J')
