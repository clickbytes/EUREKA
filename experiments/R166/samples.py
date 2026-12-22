"""Exact finite-slice target and cone controls for R166 arm 5."""
import sympy as s

J, W = s.symbols('J W', positive=True)
samples = [
    (s.Matrix([s.Rational(3,5),0,0]), s.Rational(4,5)),
    (s.Matrix([-s.Rational(3,5),0,0]), s.Rational(4,5)),
    (s.Matrix([0,s.Rational(4,5),0]), s.Rational(3,5)),
]

def cap_delta(bvec, r):
    b2 = s.simplify(bvec.dot(bvec))
    da = J*(1-r)**2/(2*r)
    dg = -J*b2/(2*r)*bvec
    return s.simplify(da), dg

expected = [s.Rational(1,40),s.Rational(1,40),s.Rational(2,15)]
for (bvec,r), da_expected in zip(samples,expected):
    da,dg=cap_delta(bvec,r)
    assert s.simplify(da/J-da_expected)==0
    assert s.simplify(dg + J*bvec.dot(bvec)*bvec/(2*r)) == s.zeros(3,1)

# Baseline is U0=W/2, M=U0-J. For sufficiently small positive J the three
# target cap pairs remain strictly inside the projected total-dust DEC cone.
U0=W/2
for (bvec,r),_ in zip(samples,expected):
    da,dg=cap_delta(bvec,r)
    A=U0+da
    gnorm=s.sqrt(dg.dot(dg))
    assert s.simplify(A.subs(J,0)) == W/2
    assert s.simplify(gnorm.subs(J,0)) == 0
    assert s.simplify(s.diff(A,J)) > 0

# One fully specified interior amplitude for W=1 J and U0=1/2 J.
for (bvec,r),_ in zip(samples,expected):
    da,dg=cap_delta(bvec,r)
    A=(s.Rational(1,2)+da).subs(J,s.Rational(1,1000))
    gm2=s.simplify(dg.dot(dg).subs(J,s.Rational(1,1000)))
    assert A > 0 and s.Rational(1)-A > 0
    assert gm2 < A**2 and gm2 < (s.Rational(1)-A)**2

# Exact sample points at c=R=1 lie on their own planes t=-b·x and on none
# of the other planes; positive neighborhoods can therefore isolate records.
points=[s.Matrix([s.Rational(1,5),s.Rational(1,10),0]),
        s.Matrix([s.Rational(1,5),s.Rational(1,10),s.Rational(1,10)]),
        s.Matrix([s.Rational(1,5),s.Rational(1,10),s.Rational(3,20)])]
centers=[]
for (bvec,_),x in zip(samples,points):
    centers.append(-bvec.dot(x))
for i,x in enumerate(points):
    for j,(bvec,_) in enumerate(samples):
        if i != j:
            assert s.simplify(centers[i] + bvec.dot(x)) != 0

print('PASS exact compensated cap shifts, opposite-sign vector channels, strict small-amplitude cone margin, and isolating plane points')
r=s.Rational(7,25)
assert (1-r)/(10*r)==s.Rational(9,35)
assert s.Rational(4,3)*s.Rational(9,35)<s.Rational(1,2)
assert s.Rational(4,5)/2>s.Rational(1,4)
print("PASS uniform finite-plane budget and tilted pressure counterexample")
