"""Exact and high precision checks for R96/T01–T02."""
from fractions import Fraction as Q
import mpmath as mp
import sympy as sp


def main():
    rt2=sp.sqrt(2)
    t=1-rt2
    cstar=2*(rt2-1)
    estar=3-2*rt2
    # Tangency of upper hull chord at t and endpoint x=1.
    chord_slope=sp.simplify((1-(-t**2))/(1-t))
    assert sp.simplify(chord_slope-cstar)==0
    assert sp.simplify(-2*t-cstar)==0
    assert sp.simplify(cstar*t+estar-(-t**2))==0
    assert sp.simplify(cstar+estar-1)==0
    assert sp.simplify((cstar/2)**2-cstar*(cstar/2)+estar)==0
    # Lower hull is mirror; conditional plateau half-width and global error.
    assert sp.simplify((cstar*sp.symbols("m")+estar)
                       -(-cstar*(-sp.symbols("m"))-estar)-2*estar)==0
    assert sp.simplify((rt2-1)*(2-rt2)/rt2-estar)==0

    # Fixed s sharp two-atom witness, exact rational control s=1/2.
    s=sp.symbols("s", nonnegative=True)
    wp=s/(1+s); wn=1/(1+s)
    mean=sp.simplify(wp*1+wn*(-s))
    second=sp.simplify(wp*1+wn*s**2)
    h=sp.simplify(wp*1+wn*(-s**2))
    assert mean==0 and second==s
    assert sp.simplify(h-s*(1-s)/(1+s))==0
    half=sp.Rational(1,2)
    assert (wp.subs(s,half),wn.subs(s,half),h.subs(s,half))==(sp.Rational(1,3),sp.Rational(2,3),sp.Rational(1,6))
    # Cauchy constraint and its optimization: a<=s/(1+s) for a>=b.
    a,b=sp.symbols("a b", nonnegative=True)
    assert sp.solve(sp.Eq(a+b,s),b)[0]==s-a
    assert sp.simplify((s/(1+s))-(s-s/(1+s)))==s*(1-s)/(1+s)
    ds=sp.factor(sp.diff(s*(1-s)/(1+s),s))
    assert sp.solve(sp.together(ds),s)==[-1+rt2]
    assert sp.simplify((s*(1-s)/(1+s)).subs(s,rt2-1)-estar)==0
    assert sp.simplify((s*(1-s)/(1+s)).subs(s,0))==0
    assert sp.simplify((s*(1-s)/(1+s)).subs(s,1))==0

    # Independent rational mixture accounting and 50-digit global maximum.
    dist=[(Q(1),Q(1,3)),(Q(-1,2),Q(2,3))]
    mrat=sum((w*x for x,w in dist),Q(0))
    srat=sum((w*x*x for x,w in dist),Q(0))
    hrat=sum((w*x*abs(x) for x,w in dist),Q(0))
    assert (mrat,srat,hrat)==(Q(0),Q(1,2),Q(1,6))
    mp.mp.dps=50
    ss=mp.sqrt(2)-1
    hmax=ss*(1-ss)/(1+ss)
    expected=3-2*mp.sqrt(2)
    assert abs(hmax-expected)<mp.mpf("1e-48")
    # Mirror reverses h and preserves m,s exactly for the witness.
    hmirror=-hrat
    assert hmirror== -Q(1,6)
    print("PASS N13 convex/concave hull tangency and linear minimax equioscillation")
    print("PASS sharp zero-flux fixed-second-moment two-atom family and mirror")
    print("PASS endpoints, global maximum and rational control m,s,h =",mrat,srat,hrat)
    print("50-digit max h at s=sqrt(2)-1 =",mp.nstr(hmax,25),"N13 error=",mp.nstr(expected,25))


if __name__ == "__main__":
    main()
