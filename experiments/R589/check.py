"""Exact premise controls plus scalar substitution of reported readings."""
from pathlib import Path
from fractions import Fraction as Q
import re
from sympy import symbols, Matrix, factor, Rational

for id in ['D6-01','D5-01','D5-02','D9-01','D9-02']:
    content=Path(__file__).with_name(id+'.md').read_text()
    assert set(map(int,re.findall(r'L([0-9]+)(?: ·|\.)',content)))==set(range(11)), id
X,fp,rp,rd,alpha,n,r,b,B=symbols('X fp rp rd alpha n r b B',positive=True)
def mass(z):
    return 1+z*(X-1)
assert mass(Q(1,10)).subs(X,1)==mass(Q(1,5)).subs(X,1)
assert mass(Q(1,10)).diff(X)!=mass(Q(1,5)).diff(X)
assert round(1/.907,3)==1.103 and round(.8/.907,3)==.882
print('PASS B1 two positive local proton slopes, conditional methanol conversion')
assert 670999566900-670994334606==5232294
assert 670994334606-670994334605==1
assert factor((1+r)/(1+r/2)-1-r/(2+r))==0
print('PASS B2 isotope excess, archived one-Hz discrepancy, finite-size control')
mu=symbols('mu', positive=True)
assert factor((3*alpha**2*mu/8)*(1/(alpha*mu))-3*alpha/8)==0
assert factor((2*alpha)**2*mu/4-alpha**2*mu)==0
print('PASS B3 angular length product and coupling alias')
for lattice,volume,mass_value,target in [(543.0996219,430.8912891,.999698359,6.02214072),
                                        (543.0996168,430.7632225,.999401250,6.02214080)]:
    N=8*.02797697009*volume*1.e-6/(lattice*1.e-12)**3/mass_value
    assert abs(N/1e23-target)<5e-9
    print('PASS B4 central density and count',mass_value*1.e6/volume,N)
D=B*alpha**3*n/r
v2=alpha**2*b*r/(B*n)
assert factor(v2*D-alpha**5*b)==0
assert (D.subs({r:2*r,n:2*n}),v2.subs({r:2*r,n:2*n}))==(D,v2)
u=2*.776e-3/183.9e-9
assert abs(u-8439.37)<.005
print('PASS B5 acoustic transit, material null and common-density ambiguity',u)
k=(rp-rd)*(1-fp)
rows=Matrix([[1,0],[rp-rd,0],[rp,0],[-1,0],[Rational(1,2),0]])*(1-fp)
assert rows.rank()==1 and rows.subs(fp,1).rank()==0
J=Matrix([[k,0],[-3*fp,3]])
assert factor(J.det()-3*k)==0
assert Matrix([[3*fp,k]])*J==Matrix([[0,3*k]])
print('PASS common prior rank, matched stellar elimination and singular loss')
