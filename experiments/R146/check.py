"""Exact controls for paired rows. No parameter tuning."""
import sympy as s
t,d,a,b,z,m,C,r,k,w=s.symbols('t d a b z m C r k w')
U=lambda X:1-t*X
V=lambda X:2+(d-t)*X
Z=lambda X:X/U(X)
def zero(e):
    assert s.factor(e)==0
R=b*V(b)*U(a)**2/(a*V(a)*U(b)**2)
zero(s.diff(R,t)/R-2*(b-a)*(1/(U(a)*U(b))-1/(V(a)*V(b))))
zero(Z(z)*(Z(z)+2/(d+t))-z*V(z)/((d+t)*U(z)**2))
def pair(a,b,x,y):
    return s.factor(U(a)*U(b)*(y/s.S(b)-x/s.S(a)-t*(y-x))/(b-a))
P=pair(a,b,a*(a+2*m)/C,b*(b+2*m)/C)
zero(P*C-U(a)*U(b)*(1-t*(a+b+2*m)))
P1,P2=pair(1,4,5,32),pair(1,2,8,18)
zero(P1-P2-(1-t)*t*(16*t-1))
zero(P1-pair(1,4,8,44)-3*t*U(1)*U(4))
zero(pair(1,4,10,64)-2*P1)
for T,c,ms,slope in [(0,1,[2,s.Rational(7,2)],s.Integer(3)/2),
                      (s.Rational(1,16),s.Rational(1024,315),[s.Rational(248,35),s.Rational(408,35)],s.Rational(30,7))]:
    assert T*4<1 and (ms[1]-ms[0])*(1-T)==slope
    for M,rows in zip(ms,[[(1,5),(4,32)],[(1,8),(2,18)]]):
        D=[]
        for X,Q in rows:
            K=Z(s.Integer(X)).subs(t,T)
            zero(c*Q-K*(K+2*M))
            D.append(M/(M+K))
        S=1/(D[0]-D[1])
        A=-S*D[1]
        assert S>0 and A+S*D[0]==1 and A+S*D[1]==0
        if M==ms[0]:
            assert (A+S==2)==(T==0) and A+S!=3
# Signed and zero line slopes remain possible, positive C fixed by each row.
for D in (s.Integer(0),-s.Rational(1,12)):
    T=s.Rational(1,8)
    M=1/(D+T)
    for X in (2,6):
        K=Z(s.Integer(X)).subs(t,T)
        zero(X/(K/(M+K))-M*(1+D*X))
        assert K>0 and M>0
zero((w*r)*(k/w)-r*k)
print('PASS shell, monotone ratio, sparse polynomial, two exact fits, unique and empty cases, rest discriminant and signed lines')
