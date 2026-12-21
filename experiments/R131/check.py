"""Exact controls for A05, with all energies in the same unit."""
import sympy as s


def inverse(a,b,c,q,r):
    a,b,c,q,r = map(s.Rational,(a,b,c,q,r))
    if min(a,c,q)<=0 or r<=1 or not r*a<b<r**2*a:
        raise ValueError('outside two-setting image')
    W = a*b*(b-a)/(r**2*a-b)
    if W<=c*c:
        raise ValueError('nonpositive final inertia')
    m1,m2 = (W/a-a)/2,(W/c-c)/2
    return W,m1,m2,(m2-m1)/q


def main():
    A,B,C,Q,r,F,t = s.symbols('A B C Q r F t',positive=True)
    D = r**2*A-B
    W = A*B*(B-A)/D
    m = (B**2-r**2*A**2)/(2*D)
    n = (W/C-C)/2
    N = (A-C)*(C*D+B*(B-A))
    ratio = N/(2*Q*C*D)
    for check in [A**2+2*m*A-W,B**2+2*m*B-r**2*W,C**2+2*n*C-W,
                  ratio-(n-m)/Q,
                  D*(C**2-A**2+2*m*(C-A)+2*Q*C)+N-2*Q*C*D,
                  D*C*(F**2+2*n*F-r**2*W)
                  -(D*C*F*(F-C)-A*B*(B-A)*(r**2*C-F)),
                  ratio.xreplace({v:t*v for v in (A,B,C,Q)})-ratio,
                  ratio.subs(Q,t*Q)-ratio/t]:
        assert s.factor(check)==0, check
    y = s.symbols('y',positive=True)
    w = y*(y-1)/(r**2-y)
    assert s.factor(s.diff(w,y)/w-1/y-1/(y-1)-1/(r**2-y))==0
    assert s.simplify(w.subs(y,r)-1)==0
    assert ratio.subs(C,A)==0
    print('PASS three inversions, independent unit-transfer test, fourth constraint, scaling and pole')
    q = s.Rational(13,2)
    for gain,one,two,share in [(24,5,s.Rational(23,2),1),(12,2,s.Rational(11,2),s.Rational(7,13))]:
        for mass,value in [(one,2),(two,1)]:
            assert s.sqrt(mass**2+gain)-mass==value
        assert (two-one)/q==share
    assert inverse(2,6,1,q,2)==(24,5,s.Rational(23,2),1)
    assert inverse(2,6,2,q,2)[-1]==0
    assert inverse(2,6,4,q,2)[-1]<0
    fourth = s.sqrt((s.Rational(23,2))**2+4*24)-s.Rational(23,2)
    assert s.simplify((F**2+2*n*F-4*W).subs({A:2,B:6,C:1,r:2,F:fourth}))==0
    # Second state's gaps 1,3 fit a stable separate gain, but not W=24.
    gain2,mass2,_,_ = inverse(1,3,2,q,2)
    assert gain2==6 and mass2==s.Rational(5,2)
    assert (F**2+2*n*F-4*W).subs({A:2,B:6,C:1,r:2,F:3})!=0
    # For any independently chosen inertia, unrestricted drift absorbs each gap.
    inert = s.symbols('inert',positive=True)
    for setting,gap in [(1,1),(2,3)]:
        gain_squared = gap*(gap+2*inert)/setting**2
        assert s.factor(inert**2+gain_squared*setting**2-(inert+gap)**2)==0
    for bad in [(0,1,1,q,2),(2,6,1,0,2),(2,2,1,q,1),(2,2,1,q,-1),
                (2,4,1,q,2),(2,8,1,q,2),(2,6,5,q,2),(2,6,0,q,2),
                (2,6,1,q,0)]:
        try:
            inverse(*bad)
        except ValueError:
            continue
        raise AssertionError(bad)
    print('PASS matched gaps with responses 1 and 7/13, equality, negative sign and domain controls')


if __name__=='__main__':
    main()
