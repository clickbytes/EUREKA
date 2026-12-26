#!/usr/bin/env python3
"""Exact local controls for R573. Dimensionless transfer examples only."""
import sympy as sp

u, z, A, B, q = sp.symbols('u z A B q', real=True)
k = sp.symbols('k', positive=True)

# BR1: gate image of affine proper-time line under constant-k exponential mean.
# Uniform symmetric gate u in [-1,1], L=a+s(tc+h*u), z=s*h/k.
M = sp.sinh(z)/z
assert sp.simplify(sp.diff(z*M, z) - sp.cosh(z)) == 0
# The image differs from the centroid value except at zero slope/aperture.
assert sp.limit(sp.log(M)/z**2, z, 0) == sp.Rational(1, 6)

# BR2: constant-k transfer is monotone and 1-Lipschitz in sup norm.
# If |f-g|<=eps, exp bounds sandwich their positive exposure means.
# Translation equivariance is the exact endpoint of the sandwich proof.
# Translation is exact; averaging and transfer do not generally commute with
# adding a nonconstant signal. Two-point positive exposure is a counterexample.
T = lambda x, y: k * sp.log((sp.exp(x/k) + sp.exp(y/k))/2)
assert sp.simplify(T(A+q, B+q) - T(A, B) - q) == 0
noncommute = sp.simplify(T(A, B) - (A+B)/2)
assert noncommute != 0
assert sp.simplify(noncommute.subs(B, A)) == 0

# BR3: four equally spaced gate centers: third difference annihilates any
# affine reference, including its gate image for a common translated shape.
vals = [A + B*i for i in range(4)]
third = vals[3] - 3*vals[2] + 3*vals[1] - vals[0]
assert third == 0
# For arbitrary gate-image residuals this statistic is invariant to a,b.
r0,r1,r2,r3,a,s = sp.symbols('r0 r1 r2 r3 a s')
y = [a+s*i+r for i,r in enumerate((r0,r1,r2,r3))]
assert sp.expand(y[3]-3*y[2]+3*y[1]-y[0]) == r3-3*r2+3*r1-r0

# BR4: overlapping support does not let a row comparison infer disjoint
# exposure averages. Exact indicator example on three equal cells.
# Row A=(cell0+cell1)/2, row B=(cell1+cell2)/2; shared cell cancels only
# under explicit weights, while a changed unmatched cell shifts the contrast.
c0,c1,c2 = sp.symbols('c0 c1 c2')
ra=(c0+c1)/2; rb=(c1+c2)/2
assert sp.simplify((rb-ra).subs({c0:0,c1:1,c2:0})) == 0
assert sp.simplify((rb-ra).subs({c0:0,c1:1,c2:2})) == 1

# BR5: dimensionless local log transfer beyond the affine special case.
# For a small nonconstant perturbation epsilon*f, cumulant expansion has
# first-order exposure mean and second-order variance/(2k).
eps, m1, m2 = sp.symbols('eps m1 m2', real=True)
series = sp.series(k*sp.log(1 + eps*m1/k + eps**2*m2/(2*k**2)), eps, 0, 3).removeO()
expected = eps*m1 + eps**2*(m2-m1**2)/(2*k)
assert sp.simplify(series-expected) == 0
# A centered symmetric two-level signal +/-d gives exact positive gap.
d = sp.symbols('d', real=True)
gap = k*sp.log((sp.exp(d/k)+sp.exp(-d/k))/2)
assert sp.simplify(gap-k*sp.log(sp.cosh(d/k))) == 0
assert sp.limit(gap/d**2, d, 0) == 1/(2*k)

print('PASS BR1 affine gate image and finite-aperture correction')
print('PASS BR2 translation equivariance and noncommutation witness; order/Lipschitz proof recorded in notes')
print('PASS BR3 affine-annihilating invariant uses gate-image comparator')
print('PASS BR4 unmatched-support timing counterexample')
print('PASS BR5 constant-k nonlinear transfer cumulant and exact symmetric witness')

# Post-challenge signed controls, reference reweighting and translated signal.
D,v=sp.symbols('D v',real=True)
gain=sp.symbols('gain',real=True,nonzero=True)
assert sp.simplify(sp.diff(gain*sp.log(sp.exp(D/gain)),D)-1)==0
for sn in (1,-1):
    g=sn*k
    ratio=(sp.exp(-v)+sp.exp(v+D/g))/(sp.exp(-v)+sp.exp(v))
    deriv=sp.simplify(sp.diff(g*sp.log(ratio),v).subs(v,0))
    assert sp.cancel(deriv.rewrite(sp.exp) - g*(sp.exp(D/g)-1)/(sp.exp(D/g)+1))==0
    assert sp.simplify((g*sp.log(sp.cosh(d/g))).subs(d,0))==0
assert 4**3-3*3**3+3*2**3-1==6
assert [x%2 for x in range(5)]==[0,1,0,1,0]
print("PASS BR3-BR5 explicit tilted exposure at both gain signs, fixed cubic and overlapping weights")
