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
# Keep readings fixed and vary the units of the observed quantities directly.
u,v,w=s.symbols('u v w',real=True)
raw=a*b*(v-w)/(b*(u-v)-a*(u-w))
assert s.factor(raw.xreplace({a:x*a,b:x*b})-x*raw)==0
assert s.factor(raw.xreplace({r:g*r+d for r in (u,v,w)})-raw)==0
assert s.factor(raw.subs({u:0,v:-g*a/(m+a),w:-g*b/(m+b)})-m)==0
assert s.factor((q-m-t*q+F(m+t*q)+m-F(m))-(q*(1-t)+F(m+t*q)-F(m)))==0
print('PASS raw detector and energy transformations and endpoint subtraction')
