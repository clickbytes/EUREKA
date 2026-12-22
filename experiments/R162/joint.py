"""Rational controls for the support of paired cap averages."""
from sympy import Rational as R, prod, symbols, expand
from itertools import product

b=[R(3,5),R(4,5),R(12,13)]
r=[R(4,5),R(3,5),R(5,13)]
assert all(x*x+y*y==1 for x,y in zip(b,r))
d=[2*x/prod(x-u for u in r if u!=x) for x in r]
assert d==[R(520,27),-R(195,7),R(1625,189)]
a,m,j=symbols('a m j')
assert expand(sum(z*(a/x+m+j*x/2) for x,z in zip(r,d)))==j
vertices=[(R(i,4),R(k,4)) for i,k in product([-1,1],repeat=2)]
vertices.extend([(R(i,2),0) for i in [-1,1]])
joint=[]
quiet=0
for i,x in enumerate(b):
    p=sum(d[i:])
    q=sum(v*y for v,y in zip(d[i:],b[i:]))
    width=x-(b[i-1] if i else 0)
    support=sum(max(s*p*u+t*q*f for u,f in vertices)
                for s,t in product([-1,1],repeat=2))/2
    assert support==max(abs(p),(abs(p)+abs(q))/2)
    joint.append(width*support)
    quiet+=width*abs(p)
assert joint==[R(88,105),R(104,27),R(200,189)]
assert sum(joint)==R(776,135) and quiet==R(928,189)
assert sum(abs(z)*x for z,x in zip(d,b))==R(376,9)
assert sum(joint)*100/600==R(388,405)<1
assert 2*b[1]*r[1]/(1-r[1])**2==6
print("PASS paired curvature coefficient",sum(joint),"flux-free",quiet,"versus independent",R(376,9))
