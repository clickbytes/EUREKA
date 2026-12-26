"""Verify finite-support gates with exact readings and analytical adversaries."""
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import re
from sympy import Matrix, Rational as R, factor, symbols, simplify, exp, diff, prod, sqrt

root = Path(__file__).resolve().parent


def cross(data):
    a,b,c,d=data
    return (a-c)*(b-d)/((a-d)*(b-c))


def profiles():
    z = [F(2)**(i+1) for i in range(6)]
    centers = [F(x) for x in [1,2,4,8,16,31]]
    assert cross(centers[:4])==F(9,7)
    assert cross(centers[1:5])==F(9,7)
    centers[4]=F(650,41)
    assert 15 < centers[4] < 17
    assert cross(centers[2:])==F(9,7)
    assert cross([centers[j] for j in [0,1,2,5]])==F(29,20)
    assert cross([z[j] for j in [0,1,2,5]])==F(45,31)
    assert F(45,31)-F(29,20)==F(1,620)
    indices=list(combinations(range(6),4))
    assert len(indices)==15 and all(row[0]<=2<=row[-1] for row in indices)
    centers[4]=F(16)
    centers[5]=F(32)
    for row in indices:
        assert cross([centers[j] for j in row])==cross([z[j] for j in row])
    # Point-only foil at the first uncertain radius, with a pole left in the gate.
    zz=[F(2)**i for i in range(2,8)]
    yy=[2-1/(z-3) for z in zz]
    assert yy==[1,F(9,5),F(25,13),F(57,29),F(121,61),F(249,125)]
    assert 2<3<4
    assert all(cross([yy[k] for k in row])==cross([zz[k] for k in row]) for row in indices)
    print("PASS 15 anchor hulls, spurious triple-window agreement and one common reader")


def moment():
    s = symbols('s:6')
    z = symbols('z')
    p = prod(z-root for root in s[:-1]).expand()
    assert all(p.subs(z,t)==0 for t in s[:-1])
    assert p.coeff(z,5)==1
    assert factor(p.subs(z,s[-1])-prod(s[-1]-t for t in s[:-1]))==0
    assert Matrix([[F(i+1)**j for j in range(6)] for i in range(6)]).det()==34560
    assert Matrix([[1]*6]*6).rank()==1
    a,b=symbols('a b',positive=True)
    left,right=b/(b-a),-a/(b-a)
    assert simplify(left*a+right*b)==0
    assert simplify(left+right)==1
    print('PASS degree-five sign witness, six-radius Vandermonde, copied means and signed-row null')


def timing():
    def support(w):
        return sum(m*n for m,n in zip(w,[F(1,2),1,2]))
    common=support([F(1,4),F(1,2),F(1,4)])
    hostile=support([F(1,3)]*3)
    assert common==F(9,8) and hostile==F(7,6)
    assert cross([hostile/common,8,64,512])==F(3825,3449)
    assert cross([F(1),8,64,512])==F(81,73)
    u,v,r,t=symbols('u v r t',positive=True)
    weight=-(u-v)/(u*r-v*t)
    assert simplify(u*(1+weight*r)-v*(1+weight*t))==0
    assert R('2.4e-15')*2==R('4.8e-15')
    print('PASS identical timing centroids, masked ratio, signed positive coincidence and edge cost')


def astro():
    drops=[-4575-(-4708),-4852-(-5018)]
    assert drops==[133,166] and drops[1]-drops[0]==33
    assert F(33,29+11+18+7)==F(33,65)
    price=F(299792458)*F(378,1000)*F(1,10**7)
    assert F('11.3321') < price < F('11.3322')
    assert abs(price/600-F('.01889')) < F('.00001')
    fractions = [F(7,8),F(49,75),F(31,75),F(41,300)]
    assert [-5100+600*t for t in fractions]==[-4575,-4708,-4852,-5018]
    print('PASS four molecular levels, two differences, common tie and material threshold')


def carriers():
    gates=[F(i) for i in range(1,7)]
    P=[1+i/(i*i-F(1,16)) for i in gates]
    Q=[1+i for i in gates]
    assert [cross(P[j:j+4]) for j in range(3)]==[F(8428,6305), F(41452,31073),F(371140,278307)]
    assert all(cross(Q[j:j+4])==F(4,3) for j in range(3))
    def J(p,q):
        a,b,c,d=p
        u,v,w,x=q
        return (a-c)*(b-d)*(u-x)*(v-w)-(a-d)*(b-c)*(u-w)*(v-x)
    assert J(P[:4],Q[:4])==F(16384,11486475)
    for error,sgn in [(F(1,5000),1),(F(1,4000),-1)]:
        from itertools import product
        lower = min(J([level+t*error for level,t in zip(P[:4],corner)],
                      [level+t*error for level,t in zip(Q,corner[4:])])
                    for corner in product((-1,1),repeat=8))
        assert lower==F(25021904,1640925)*error**2-F(5211904,883575)*error+F(16384,11486475)
        assert sgn*lower > 0
    a,b,c=symbols('a b c',positive=True)
    t=symbols('t',positive=True)
    witness=(t-1)*(a-t)/((a-1)*t)
    assert simplify(diff(witness,t).subs(t,sqrt(a)))==0
    assert simplify(witness.subs(t,sqrt(a))-(sqrt(a)-1)/(sqrt(a)+1))==0
    assert 44 < 81000/F('1836.152673346') < F('44.12')
    print('PASS signed gate identities, adjacent cross ratios, 256-corner box and tight support cost')


def replay():
    for key in ['D1-03','D5-04','D6-01','D8-02','P188']:
        body=(root/(key+'.md')).read_text()
        assert re.findall(r'^\*\*L(\d+)\b',body,re.M)==list(map(str,range(11))),key
        for link in re.findall(r'\]\(([^)#]+)',body):
            if not link.startswith(('https://','http://')):
                assert (root/link).is_file(),link
    print('PASS 55 scopes and dossier destinations')


if __name__ == '__main__':
    profiles()
    moment()
    timing()
    astro()
    carriers()
    replay()
