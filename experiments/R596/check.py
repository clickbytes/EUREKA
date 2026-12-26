"""R596 · fixed ratio order, simultaneous costs and exterior shape derivative."""
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re
from sympy import sqrt, symbols, exp, cosh, factor, Rational as R, simplify, diff, Function, cancel

root=Path(__file__).resolve().parent


def products(row):
    a,b,c,d=row
    return (a-c)*(b-d),(a-d)*(b-c)


def cross(row):
    n,d=products(row)
    if not d:
        raise ValueError('unresolved pole or repeated level')
    return n/d


def signed(p,q):
    a,b=products(p)
    c,d=products(q)
    return a*d-b*c


def proton():
    a,b,c,d=symbols('a b c d')
    x=list(symbols('x:4'))
    y=[(a+b*t)/(c+d*t) for t in x]
    assert factor(signed(y,x))==0
    p=[1+F(1,i) for i in range(1,5)]
    q=[2,4,8,14]
    assert signed(p,q)==F(1,2)
    for divisor,expected in [(200,(F(2853,20000),F(52159,60000))),
                             (100,(-F(3041,15000),F(6253,5000)))]:
        prices=[]
        for signs in product([-1,1],repeat=8):
            row=[u+F(v,divisor) for u,v in zip(p+q,signs)]
            prices.append(signed(row[:4],row[4:]))
        assert (min(prices),max(prices))==expected
    assert signed([F(7,3),*p[1:]],[2,3,4,5])==F(1,36)
    print('PASS projective cancellation and two 256-vertex exact cost boxes')


def split():
    t=[F(i,2) for i in range(1,5)]
    z=[u-1 for u in t]
    shifted=[u+u*u/2 for u in z]
    assert cross(z)==F(4,3) and cross(shifted)==F(32,25)
    assert signed(shifted,z)==-F(3,64)
    assert 3*products(shifted)[0]-4*products(shifted)[1]==-F(3,16)
    e=symbols('e')
    for shifts,expected in [([-1,1,-1,1],-R(3,16)+10*e+16*e**2),
                             ([-1,0,-1,1],-R(3,16)+11*e/2+8*e**2)]:
        row=[R(u.numerator,u.denominator)+e*d for u,d in zip(shifted,shifts)]
        n,d=products(row)
        assert factor(3*n-4*d-expected)==0
    assert round(float(F(100,249)),7)==.4016064
    print('PASS signed mass null including the level at zero')


def atom():
    ratios=[]
    for level in range(1,5):
        e=F(level)
        p=1600+150*level
        d=3200+298*level
        k=F(d,p)
        ratio=d*(p+e)/(p*(d+e))
        assert k*(ratio-1)/(k-ratio)==e/p
        ratios.append(ratio)
    assert cross(ratios)==F(2474835575204,1856127641403)
    assert F(4,3)-cross(ratios)==F(1280000,1856127641403)
    record=[F(x) for x in [510,586,279,-224]]
    assert cross(record)==F(93555,112669)
    assert cross([record[0]-140,record[1],record[2]+111,record[3]])==-F(75,539)
    assert (record[1]-record[2])/(530+419)==F(307,949)
    proton=R('1.007276466595')
    deuteron=R('2.013553212534')
    ratio=deuteron/proton
    def propagated(up,ud,negative):
        return sqrt(ud**2+(ratio*up)**2+2*ratio*negative*ud*up)/proton
    assert abs(propagated(29,17,R('.13')).evalf(35)-R('62.0456853'))<R('.0000001')
    assert R('59.5') < propagated(R('28.5'),R('16.5'),R('.125'))
    print('PASS deuterium reduction and printed Sr/Cs ambiguity with a denominator collision')


def shape():
    q,s,B,z=symbols('q s B z',positive=True)
    f=s*exp(-q/s)
    def S(g):
        return g.diff(s,3)/g.diff(s)-R(3,2)*(g.diff(s,2)/g.diff(s))**2
    curvature=-q**2*(q**2+4*q*s+6*s**2)/(2*s**4*(q+s)**2)
    assert simplify(S(f)-curvature)==0
    assert simplify(S(exp(B*f))-curvature+B**2*f.diff(s)**2/2)==0
    J=(q+2*s)*(2*q**2+5*q*s+6*s**2)*exp(2*q/s)/(s*(q+s)**4)
    assert simplify(J*f.diff(s)*f.diff(s,2)-curvature.diff(s))==0
    polynomial=q**5+6*q**4*s+15*q**3*s**2+19*q**2*s**3+12*q*s**4+6*s**5
    assert simplify(J.diff(s)+4*exp(2*q/s)*polynomial/(s**3*(q+s)**5))==0
    assert 1.46 < (R(10,9)**R(1,2)*(2-exp(-R(1,2)))).evalf(26) < 1.47
    assert simplify(J.subs({s:2,q:1})-R(10,9)*exp(1))==0
    assert factor(cross([z**i for i in range(4)])-1-z/(1+z+z**2))==0
    assert factor(cross([z**i for i in range(4)])-cross([z**i for i in range(1,5)]))==0
    levels=symbols('a b c d e')
    a,b,c,d,e=levels
    N0,D0=products(levels[:4])
    N1,D1=products(levels[1:])
    F5=(a-c)*(b-e)*(c-d)-(c-e)*(a-d)*(b-c)
    assert factor(N0*D1-N1*D0-(b-d)*F5)==0
    y=Function('y')(s)
    u=Function('u')(y)
    assert simplify(S(u)-S(y)-(diff(u,y,3)/diff(u,y)-R(3,2)*(diff(u,y,2)/diff(u,y))**2)*y.diff(s)**2)==0
    assert simplify(diff(1/y.diff(s)**R(1,2),s,2)+S(y)/(2*y.diff(s)**R(1,2)))==0
    print('PASS Schwarz derivative, strict threshold, crossing rule, chain and six-support zero cost')


def certificates():
    for alias in ['D6-01','D6-05','D5-01','D5-04','P188']:
        body=(root/(alias+'.md')).read_text()
        assert re.findall(r'^\*\*L(\d+)\b',body,re.M)==list(map(str,range(11))),alias
        for link in re.findall(r'\]\(([^)#]+)',body):
            if not link.startswith(('https://','http://')):
                assert (root/link).is_file(),link
    print('PASS five dossiers, eleven scopes and local references')


if __name__ == '__main__':
    proton()
    split()
    atom()
    shape()
    certificates()
