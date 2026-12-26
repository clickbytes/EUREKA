"""BQ1–BQ5 exact symbolic moment map, fixed-frequency derivatives and box constants."""
from fractions import Fraction as F
import sympy as s
t,w,tc,top,h=s.symbols('t w tc top h',positive=True)
def moment(j,radius,n):
    if n==0:
        return s.S.One
    return s.expand(((j+radius)**(n+1)-(j-radius)**(n+1))/(2*radius*(n+1)))
rows=s.Matrix([[moment(i,s.Rational(i,100),j) for j in range(4)] for i in range(1,5)])
assert rows.det()>0
contrast=s.Matrix.vstack(rows[:3,:3].inv()[2,:].row_join(s.zeros(1,1)),rows.inv()[3,:])
assert contrast*rows[:,:2]==s.zeros(2,2)
assert contrast[0,:]*rows[:,2]==s.ones(1,1) and contrast[1,:]*rows[:,2:]==s.Matrix([[0,1]])
assert contrast[0,-1]==0<contrast[1,-1]
for n in (2,3):
    x=s.symbols('x:'+str(n+1))
    v=s.Matrix([[u**j for j in range(n+1)] for u in x])
    V=s.prod(x[j]-x[i] for i in range(n+1) for j in range(i+1,n+1))
    assert s.factor(v.det()-V)==0
    v[:,n]=s.Matrix([u**(n+1) for u in x])
    assert s.cancel(v.det()/V-sum(x))==0
print("PASS BQ1-BQ2 ordered point contrasts and finite uniform boxes with unequal absolute widths")
q=(tc/t)**2*s.sin(w*t)**2/(2*w**2)
u=w*t
j2=(tc/t)**2*(s.cos(2*u)-2*s.sin(2*u)/u+3*s.sin(u)**2/u**2)
j3=(tc/t)**2*(w/top)*(-s.sin(2*u)-3*s.cos(2*u)/u+s.Rational(9,2)*s.sin(2*u)/u**2-6*s.sin(u)**2/u**3)
assert s.trigsimp(s.diff(q,t,2)-j2)==0
assert s.trigsimp(s.diff(q,t,3)/(2*top)-j3)==0
x=F(1,2999)
R=1/(1-F(1,600000))**2
E2=R-1+F(1,100)+R*(2*x+3*x*x)
E3=R-1+F(1,100)+F(44,7)/3000+R*(3*x+F(9,2)*x**2+6*x**3)
assert E2<F(1,50) and E3<F(1,50) and E2+E3<F(1,25)
assert F(26,25)/F(24,25)==F(13,12)
print("PASS BQ3-BQ4 continuous-box coordinate ceilings at fixed upper normalization")
assert s.simplify(s.cos(2*(w+2*s.pi/tc)*tc)-s.cos(2*w*tc))==0
assert (rows.row_join(rows[:,0])).rank()==4
dup=rows.copy()
dup[0,:]=dup[1,:]
assert dup.rank()<4
print("PASS BQ5 phase return and loss of rank at a repeated profile")
