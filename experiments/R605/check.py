"""Reproduce the two positive branch labels and the three-site support example."""
from fractions import Fraction as Q
import sympy as sp

x,d,L=sp.symbols("x d L",positive=True)
t=L*x/(1+x)
q=L*d*x/(d+x)
H=1+x-t
D=d+x-q
z=3*q/(4*H)
h=3*t/(4*H)
r=D/H
J=sp.cancel(z/h)
R=sp.cancel((r+4*z/3)/(1+4*h/3))
assert sp.cancel(J*R-d)==0
assert sp.cancel(R*(J-1)/(R-1)-x)==0
assert sp.cancel(4*h/(3+4*h)*(1+x)**2/x-L)==0
assert sp.Matrix([[-1,4],[-4,4]]).det()/9==sp.Rational(4,3)
print("D5-01 positive inverse and D6-01 reader orientation PASS")
a,b,c,k,C,E=sp.symbols('a b c k C E')
T=a+b*k*(1-k)
poly=sp.Poly(sp.expand(T*(k**2-C-E*k*(1-k))-k**2),k)
assert sp.expand(poly.nth(4)+b*(1+E))==0 and sp.expand(poly.nth(3)-b*(1+2*E))==0
assert poly.nth(0)==-a*C
Talt=1+1/(c-x)
dalt=(1+c)/(c-x)
assert sp.cancel(Talt+x*(Talt-1)-dalt)==0
assert sp.cancel(dalt-(1+c)*(Talt-1))==0
print("D6-01 quartic coefficients and variable coupling rival PASS")
mass,delta,light=sp.symbols("mass delta light",positive=True)
kick=sp.sqrt(2*mass*delta+delta**2/light**2)
assert sp.cancel((kick**2-delta**2/light**2)/(2*delta)-mass)==0
assert sp.simplify(sp.sqrt(mass**2*light**4+kick**2*light**2)**2-(mass*light**2+delta)**2)==0
print("D2-05 calibrated positive recoil transfer PASS")
ch=(Q('1420405751.7667')-Q('177556834.3'))/4
cd=(Q('327384352.5222')-Q('40924454'))/3
assert ch==Q('310712229.366675')
assert abs(ch-cd-Q('215225596.5'))<Q('.05')
assert Q('671209560203.1')-Q('215225596.5')-670994334606 == Q('.6')
print("D5-03 independent centroid and arithmetic gap PASS",float(cd))
f=sp.symbols('f', nonnegative=True)
assert sp.solve(sp.Eq((1+f)/2,1-f),f)==[sp.Rational(1,3)]
row=sp.Matrix([[1,2,3],[1,3,1],[1,1,1]])
assert row.det()!=0
resolved=row+sp.Matrix([[2,-2,-2],[2,-2,-2],[0,0,0]])/3
assert resolved.rank()==2
assert resolved*sp.Matrix([3,-2,-1])==sp.zeros(3,1)
print("P188 equal ratio cost 2/3 and common corrected middle PASS")
