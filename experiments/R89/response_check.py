import sympy as s
from itertools import product
psi,ref,g,shape,ds,dK,c=s.symbols('psi ref g shape ds dK c',nonzero=True)
record=s.Matrix([g*dK*shape/ref,g*ds*shape/ref])
assert record.jacobian([g,dK,ds])*s.Matrix([g,-dK,-ds])==s.zeros(2,1)
assert s.simplify(record.subs({g:c*g,dK:dK/c,ds:ds/c},simultaneous=True)-record)==s.zeros(2,1)
M,Omega,charge,sensitivity=s.symbols('M Omega charge sensitivity',positive=True)
state1=M*s.exp(charge*psi/ref)+Omega*s.exp(sensitivity*psi/ref)/2
state2=M*s.exp(charge*psi/ref)-Omega*s.exp(sensitivity*psi/ref)/2
mean=s.simplify((state1+state2)/2); gap=s.simplify(state1-state2)
assert [state1.subs(psi,0),state2.subs(psi,0)]==[M+Omega/2,M-Omega/2]
assert s.simplify(ref*s.diff(mean,psi)/mean-charge)==0
assert s.simplify(ref*s.diff(gap,psi)/gap-sensitivity)==0
assert s.simplify(ref*s.diff(state1,psi).subs(psi,0)-(M*charge+Omega*sensitivity/2))==0
A=s.Function('A')(psi); nuA,nuB=s.symbols('nu_A nu_B',positive=True)
assert s.simplify(s.diff(s.log(A*nuA/(A*nuB)),psi))==0
assert (s.Rational(2)-1)*s.Rational(1,10)==s.Rational(1,10)
print('PASS universal ratio cancellation, product null family and independent two-level gap slopes')
