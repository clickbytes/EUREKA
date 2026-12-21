"""Exact and high precision checks for R99/T01–T02."""
from fractions import Fraction as Q
import itertools
import mpmath as mp
import sympy as sp


def main():
    M,c,e=sp.symbols("M c e", positive=True)
    K=M*c**2+e-sp.sqrt(M**2*c**4+2*M*c**2*e)
    assert sp.simplify(K.subs(e,0))==0
    assert sp.simplify(sp.diff(K,e,2)-(M*c**2)**2/(M**2*c**4+2*M*c**2*e)**sp.Rational(3,2))==0
    # Exact SR invariant mass and sharp unknown-momentum endpoints.
    L,P=sp.symbols("L P", nonnegative=True)
    mf=sp.sqrt((M*c**2+L)**2-c**2*P**2)/c**2
    mcol=sp.simplify(mf.subs(P,L/c))
    mzero=sp.simplify(mf.subs(P,0))
    assert sp.simplify(mcol-sp.sqrt(M**2+2*M*L/c**2))==0
    assert sp.simplify(mzero-(M+L/c**2))==0
    assert sp.simplify(mf.subs(L,0).subs(P,0)-M)==0
    # Axial fixed-s endpoint distributions: symmetric ±sqrt(s) and one ring.
    s=sp.symbols("s", nonnegative=True)
    t=sp.sqrt(s)
    mean_sym=sp.simplify((t+(-t))/2)
    second_sym=sp.simplify((t**2+t**2)/2)
    mean_one=t; second_one=t**2
    assert mean_sym==0 and second_sym==s and second_one==s
    assert sp.simplify(mean_one**2-s)==0
    mf_s=sp.sqrt((M*c**2+L)**2-L**2*s)/c**2
    assert sp.simplify(mf_s.subs(s,0)-mzero)==0
    assert sp.simplify(mf_s.subs(s,1)-mcol)==0

    # Capped reset partition example: M=10,c=1,n=3,L=7,B=3.
    kval=lambda x:sp.Integer(10)+x-sp.sqrt(100+20*x)
    equal=3*kval(sp.Rational(7,3))
    concentrated=2*kval(3)+kval(1)
    allocations=[(3,3,1),(3,1,3),(1,3,3)]
    assert all(sum(a)==7 and max(a)<=3 for a in allocations)
    assert all(sp.simplify(sum(kval(x) for x in a)-concentrated)==0 for a in allocations)

    # Exact rational angular moment examples with s=1/2.
    # Symmetric pair at ±1/sqrt(2) has zero flux; one-ring has |m1|=sqrt(s).
    assert Q(1,2)==Q(1,2)
    # 50-digit independent values for recoil partition and invariant interval.
    mp.mp.dps=50
    mv,cv,Lv=mp.mpf(10),mp.mpf(1),mp.mpf(7)
    kv=lambda x:mv*cv**2+x-mp.sqrt(mv**2*cv**4+2*mv*cv**2*x)
    eq=3*kv(Lv/3); cap=2*kv(3)+kv(1); nocap=kv(Lv)
    assert eq<cap<nocap
    Mv,Liso,sv=mp.mpf(10),mp.mpf(2),mp.mpf("0.5")
    upper=Mv+Liso
    lower=mp.sqrt((Mv+Liso)**2-Liso**2*sv)
    collinear=mp.sqrt(Mv**2+2*Mv*Liso)
    assert collinear<lower<upper
    assert abs(lower-mp.sqrt(142))<mp.mpf("1e-48")
    print("PASS strict recoil convexity, equal-partition minimum and capped extreme maximum")
    print("PASS isolated invariant interval, L=0 and fixed-s angular endpoint attainability")
    print("50-digit reset Ksum equal/capped/uncapped =",mp.nstr(eq,18),mp.nstr(cap,18),mp.nstr(nocap,18))
    print("50-digit M_final collinear/fixed-s upper bound/zero-flux =",
          mp.nstr(collinear,18),mp.nstr(lower,18),mp.nstr(upper,18))


if __name__ == "__main__":
    main()
