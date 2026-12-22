"""Exact controls for paired transfer and model assumptions."""
import sympy as s
r,m,j,Q,S,v,c,B,J,M,b = s.symbols('r m j Q S v c B J M b')
def zero(expression):
    assert s.factor(expression)==0
gamma=1/r
beta2=1-r**2
P=gamma*(m+S)+j
E=Q+(gamma-1)*m+beta2*(j/2+gamma*S)
Z=s.cancel((Q+beta2*P-E)/(1-r))
zero(Z-m-(1+r)*j/2)
zero(2*(Q-E+(1-r)*P).subs(S,0)/(1-r)**2-j)
zero((E-beta2*P-r*Q).subs(m,Q-j)-(1-r)**2*j/2)
h,t=s.symbols('h t')
shift={m:m-(1+r)*h/2,j:j+h,S:S+(1-r)*h/2}
for channel in [P,E]:
    zero(channel.subs(shift, simultaneous=True)-channel)
zero(2*(Z.subs(r,t)-Z)/(t-r)-j)
case={m:8,j:2,Q:10,S:1}
for R,p in [(s.Rational(4,5),s.Rational(53,4)),(s.Rational(3,5),17)]:
    zero(P.subs(case).subs(r,R)-p)
zero(E.subs(case).subs(r,s.Rational(4,5))-s.Rational(1281,100))
speed=s.sqrt(1-v**2/c**2)
L=-B-M*speed+J*v*v/(2*c*c)
momentum=s.diff(L,v)
zero(momentum-v*(M/speed+J)/c**2)
zero(v*momentum-L-B-M/speed-J*v*v/(2*c*c))
zero(s.diff(momentum,v).subs(v,0)-(M+J)/c**2)
zero((B+M/r+J*beta2/2-(B+M)/r).subs(J,2*B/(r*(1+r))))
print("PASS Legendre map, inversions, compensation, alias, two speeds and boost test")
Y=s.cancel(E-beta2*P)
zero(Y-(Q-m-j/2+m*r+j*r*r/2))
offset,u=s.symbols('offset u')
def slope(a,d):
    return s.cancel(((Y+offset).subs(r,d)-(Y+offset).subs(r,a))/(d-a))
zero(2*(slope(t,u)-slope(r,t))/(u-r)-j)
zero(slope(r,t)-(r+t)*j/2-m)
zero(Y.subs(r,1)-Q)
for num,den,result in [(4,5,201),(3,5,154),(1,2,21)]:
    zero(Y.subs(case).subs(r,s.Rational(num,den))-s.Rational(result,den**2))
print('PASS three-speed reconstruction, shared zero and exact example')
