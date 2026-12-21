import sympy as s
m,n,q,a,b,g,t,c,p,d,x=s.symbols('M N Q a b G t c p d x',positive=True)
def pair(M,G):
    loss=lambda z:G*z/(M+z)
    return a*b*(loss(b)-loss(a)), b*loss(a)-a*loss(b)
N,B=pair(m,g)
P,C=pair(m+t*q,d)
assert s.factor(N-m*B)==0
assert s.factor(P*B-N*C-x*q*B*C-(t-x)*q*B*C)==0
assert s.factor((N/B).xreplace({a:x*a,b:x*b,m:x*m})-x*m)==0
F=lambda M:s.sqrt(M*M+p*p*c*c)
assert s.factor(s.diff(F(m),m)-m/F(m))==0
assert s.simplify((F(n)-F(m))*(F(n)+F(m))-(n-m)*(n+m))==0
assert s.factor(1-t+t/g+t*(g-1/g)-(1+t*(g-1)))==0
assert s.factor((1-t+t*m/F(m)).subs(t,1)-m/F(m))==0
assert s.Rational(6-4,2*2)==s.Rational(1,2)
assert (1+2*(s.Rational(5,3)-1)-2*s.Rational(4,3))/2==-s.Rational(1,6)
print('PASS cross product, common scale, partial derivative, secant, work, SR, scale alias and spacelike demand')
