import sympy as s
q1,q2,m2=s.symbols('q1 q2 m2',positive=True)
R=(q2*q2+m2)/(q1*q1+m2)
assert s.simplify((q2*q2-R*q1*q1)/(R-1)-m2)==0
r=s.symbols('R',positive=True)
assert s.simplify(s.diff((q2*q2-r*q1*q1)/(r-1),r)+(q2*q2-q1*q1)/(r-1)**2)==0
K,g,h,T,ref,c=s.symbols('K g h T ref c',nonzero=True)
y=h*K*g*T/(ref*(q1*q1+m2))
assert s.simplify(y.subs({K:K/c,g:c*g},simultaneous=True)-y)==0
mu,r1,r2,C=s.symbols('mu r1 r2 C',positive=True)
y1=C*s.exp(-mu*r1)/r1; y2=C*s.exp(-mu*r2)/r2
assert s.simplify(r1*y1/(r2*y2)-s.exp(mu*(r2-r1)))==0
B=s.symbols('B'); assert s.simplify(((B+y)-(B-y))/2-y)==0
sA,sB,KA,KB,gradient,lightspeed=s.symbols('s_A s_B K_A K_B grad c_light')
residual=-lightspeed**2*((sA-sB)-(KA-KB))*gradient
assert residual.subs({KA:sA,KB:sB})==0
assert s.simplify(R.subs({q1:2,q2:4,m2:9})-s.Rational(25,13))==0
print('PASS two harmonic inverse mu²=9 for q1=2 q2=4 R=25/13')
print('PASS exterior ratio, fixed offset reversal, matched sensitivity and product null family')
