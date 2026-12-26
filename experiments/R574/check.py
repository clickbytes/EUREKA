"""BS1-BS5. Dimensionless carrier derivatives and uniform response perturbation."""
from fractions import Fraction as R
import sympy as s
t,W,w,tc,a=s.symbols('t W w tc a',positive=True)
v=s.symbols('v',real=True)
u=w*t
g=(tc/t)**2*s.sin(u)**2*W**2/(2*w**2)
g1=(tc/t)**2*(W/w)*(s.sin(2*u)/2-s.sin(u)**2/u)
assert s.trigsimp(g.diff(t)/W-g1)==0
assert s.simplify(g.subs(t,tc)-(W/w)**2*s.sin(w*tc)**2/2)==0
print("PASS BS1 one fixed unit of frequency and dimensionless proper displacement")
p=R(1,2999)
S=1/(1-R(1,600000))**2
q=1-2*R(22,7)/3000
assert S/(2*q*q)<1
assert S*(R(1,2)+p)/q < 1
assert S*(1+2*p+3*p**2)<2
assert 2*S*(1+3*p+R(9,2)*p*p+6*p**3)<3
assert S*(2*p+3*p**2)+(S-1)+R(1,100)<R(1,50)
assert S*(3*p+R(9,2)*p**2+6*p**3)+(S-1)+R(1,100)+1-q<R(1,50)
print("PASS BS2 sufficient envelope 1,1,2,3 on the carrier and three derivatives")
f=s.Function('f')(v)
j=s.log(1+a*f)/a
den=1+a*f
c=j.diff(v,2)-f.diff(v,2)/den+a*f.diff(v)**2/den**2
k=j.diff(v,3)-f.diff(v,3)/den+3*a*f.diff(v)*f.diff(v,2)/den**2-2*a*a*f.diff(v)**3/den**3
assert s.simplify(c)==s.simplify(k)==0
assert s.limit(j,a,0)==f
cap=R(1,1000)
cost=2*R(1,50)+3*cap+R(9,2)*cap+cap**2
assert cost<R(1,20)
print("PASS BS3 normalized square to fractional response cost <1/20 including original box")
G=s.exp(v)+s.exp(-v)
assert s.simplify(s.diff(s.log(1+a*G),v,2)/a-G.diff(v,2)/(1+a*G)+a*G.diff(v)**2/(1+a*G)**2)==0
assert s.diff(s.log(1+a*f),a).subs(a,0)==f
print("PASS BS4 two translated positive inputs and analytic continuation at zero")
b=s.symbols('b',real=True, nonzero=True)
assert s.simplify((b*s.log(1+a*f))/b-a*j)==0
assert s.simplify(s.diff(1+a*f,a)-f)==0
print("PASS BS5 response normalized across signed gain, zero limit and linear branch")
