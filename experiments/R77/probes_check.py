"""Exact rational controls for R77/T05 pairwise energy recovery."""
import sympy as sp
from itertools import combinations

def configs(n):
    return [tuple(0 for _ in range(n))] + [tuple(int(i==j) for i in range(n)) for j in range(n)] + [tuple(int(i in pair) for i in range(n)) for pair in combinations(range(n),2)]
def dim(n): return 1+n+n*(n-1)//2
def row(z): return [sp.Integer(1), *map(sp.Integer,z), *[-sp.Integer(z[i]*z[j]) for i,j in combinations(range(len(z)),2)]]
def energy(z,coef): return (sp.Matrix([row(z)])*sp.Matrix(coef))[0]

for n in (4,5):
    probes=configs(n); d=dim(n); A=sp.Matrix([row(z) for z in probes])
    assert len(probes)==d and A.rank()==d and A.det()!=0
    coef=[sp.Rational(i+2, i+3) for i in range(d)]
    vals=sp.Matrix([energy(z,coef) for z in probes])
    recovered=A.inv()*vals
    assert recovered==sp.Matrix(coef)
    assert all(energy(z,coef)==val for z,val in zip(probes,vals))

# Explicit n=3 collision under six readings.
n=3
obs=[(0,0,0),(1,0,0),(0,1,0),(0,0,1),(1,0,1),(0,1,1)]
coef0=[sp.Integer(0)]*dim(n)
coef1=[sp.Integer(0)]*dim(n)
# coefficient order: c,a1,a2,a3,-J12,-J13,-J23; E1=-z1*z2.
coef1[4]=-1
assert all(energy(z,coef0)==energy(z,coef1) for z in obs)
assert energy((1,1,0),coef0)!=energy((1,1,0),coef1)
full=configs(n)
assert any(energy(z,coef0)!=energy(z,coef1) for z in full)
# Rank/nullspace for the six-row matrix is strictly deficient.
A6=sp.Matrix([row(z) for z in obs])
assert A6.rank()<dim(n)
print('PASS n=4,n=5 exact full-rank probe recovery')
print('PASS n=3 six-probe counterexample: E0=0 and E1=-z1*z2 collide')
print('PASS fewer than d probes cannot identify unrestricted coefficients')
