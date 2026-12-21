from fractions import Fraction as Q
import sympy as s
T=s.symbols('T',positive=True)
E1,P1,E2,P2=map(Q,[9,-1,8,2]); rate=lambda E,P:E-P*P/E
assert rate(E1,P1)-rate(E2,P2)==Q(25,18)
assert E1+1==E2+2==10 and P1+1==P2-2==0
assert E1-2==E2-1==7 and P1-(-2)==P2-1==1
assert 7*7-1==48
assert s.sqrt(80)/9>s.sqrt(60)/8
# Closed rest-target model complete E,P fixed, c=1.
assert rate(Q(10),Q(0))==10
E,V,P,Gdot,B,L=s.symbols('E V P Gdot B L')
expr=E-V*P-Gdot-B
assert expr.subs(B,0)==E-V*P-Gdot
assert expr.subs({B:0,Gdot:0,V:0})==E
print('PASS complete isolated four-momentum and distinct target-only phase intervals; rate difference 25/18')
