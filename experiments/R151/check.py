import sympy as s
t,a,b,c,d,w,u,y=s.symbols('t a b c d w u y')
def pair(a,b,x,y):
    return (1-t*a)*(1-t*b)*(y/b-x/a-t*(y-x))/(b-a)
F=pair(a,b,5,32)-pair(c,d,8,18)
nom={a:1,b:4,c:1,d:2}
bad={a:1+w,b:4-w,c:1-w,d:2+w}
rest=u*(u*u-2*u+y)/((u*u-y)*(u-1))
R=s.Rational
lo,hi=R('-.02'),R('.09')
cap=R('.0011')
good={a:1-w,b:4,c:1+w,d:2-w}
# Rational coefficient enclosures. Widening the clipped endpoint is harmless here.
class Box:
    def __init__(self,l,h=None):
        self.l,self.h=l,l if h is None else h
    def __add__(self,o):
        o=box(o)
        return Box(self.l+o.l,self.h+o.h)
    __radd__=__add__
    def __neg__(self):
        return Box(-self.h,-self.l)
    def __mul__(self,o):
        o=box(o)
        z=[x*y for x in (self.l,self.h) for y in (o.l,o.h)]
        return Box(min(z),max(z))
    __rmul__=__mul__
    def __pow__(self,n):
        if n<0:
            assert self.l*self.h>0
            return Box(1/self.h,1/self.l)**(-n)
        z=Box(s.S.One)
        for _ in range(n):
            z=z*self
        return z
def box(x):
    return x if isinstance(x,Box) else Box(s.sympify(x))
def enc(e):
    if e.is_Number:
        return box(e)
    if e in nom:
        return Box(nom[e]-cap,nom[e]+cap)
    if e.is_Pow:
        return enc(e.base)**int(e.exp)
    assert e.is_Add or e.is_Mul
    return sum(map(enc,e.args)) if e.is_Add else s.prod(map(enc,e.args))
def positive(e,l=lo,h=hi):
    # Bernstein coefficients on a single t interval via endpoint derivatives.
    n=s.degree(e,t)
    co=[
        enc(s.diff(e,t,j).subs(t,l))*((h-l)**j/s.factorial(j)) for j in range(n+1)]
    for k in range(n+1):
        q=sum(co[j]*(s.binomial(k,j)/s.binomial(n,j)) for j in range(k+1))
        assert q.l>0,(str(e)[:65],k,float(q.l))
Ft=s.diff(F,t)
for p in [-s.diff(F,t,3),s.diff(F,t,2),s.diff(F,a),-s.diff(F,b),-s.diff(F,c),s.diff(F,d),
          s.diff(F,a)+Ft*(1-b*t)/(a*(b-a)),-s.diff(F,b)+Ft*(1-a*t)/(b*(b-a))]:
    positive(p)
for e in [F.subs(t,lo),F.subs(t,hi),-Ft.subs(t,lo),Ft.subs(t,hi),F.subs(t,R(1,4))]:
    assert enc(e).l>0
ratio=b*(1-a*t)/(a*(1-b*t))
def response(A,B,x,Y):
    return s.factor(rest.subs({u:ratio.subs({a:A,b:B}),y:R(Y,x)}))
R1,R2=response(a,b,5,32),response(c,d,8,18)
jac=s.diff(F,c)*s.diff(Ft,d)-s.diff(F,d)*s.diff(Ft,c)
positive(jac)
positive(-s.diff(F,c)-Ft*(1-d*t)/(c*(d-c)))
positive(s.diff(F,d)-Ft*(1-c*t)/(d*(d-c)))
print('PASS derivative enclosures')
def admissible(A,B,k,l,h):
    v=ratio.subs({a:A,b:B})
    assert 1<v.subs(t,l) and v.subs(t,l)**2>k and v.subs(t,h)<k
for A,B,k in [(1,4,R(32,5)),(1,2,R(9,4))]:
    admissible(A+cap,B-cap,k,lo,lo)
    admissible(A-cap,B+cap,k,hi,hi)
def roots(e):
    P=s.Poly(s.together(e).as_numer_denom()[0],t)
    return [i for i,n in P.intervals(eps=R('1e-16'),inf=lo,sup=hi) for _ in range(n)]
def zero(e):
    assert s.cancel(e)==0
zero(F.subs(nom)-(1-t)*t*(16*t-1))
assert roots(F.subs(nom))==[(0,0),(R(1,16),R(1,16))]
for T,J,K,lam in [(0,2,R(18,7),R(3,2)),(R(1,16),R(535,372),R(835,408),R(30,7))]:
    P=pair(a,b,5,32).subs(nom).subs(t,T)
    ms=[]
    for A,B,x,Y,j in [(1,4,5,32,J),(1,2,8,18,K)]:
        za,zb=[s.S(X)/(1-T*X) for X in (A,B)]
        m=(x/(P*za)-za)/2
        ms.append(m)
        assert P>0 and m>0 and P*zb*(zb+2*m)==Y
        S=(m+za)*(m+zb)/(m*(zb-za))
        assert S>0 and j-S*za/(m+za)==1 and j-S*zb/(m+zb)==0
    assert (ms[1]-ms[0])*(1-T)==lam
assert (2-R(535,372))/2==R(209,744) and (2+R(535,372))/2==R(1279,744)
assert 3>2>R(535,372)
single=F.subs({a:1,b:4,c:1})
N=(26*d**2-36*d)*t**2+(-21*d**2+41*d)*t+d*d+7*d-18
zero(single-(1-t)*N/(d*(d-1)))
zero(s.discriminant(N,t)-d*(d-1)*(337*d*d-1969*d+2592))
r=s.factor(R1.subs(nom))
zero(r-2*(t-1)*(6*t*t-3*t+1)/(9*t*t-2*t-1))
left,right=R('-.05'),hi
positive(s.cancel(-s.diff(r,t)*(9*t*t-2*t-1)**2),left,right)
for D in (R('1.996'),R('2.004')):
    positive(s.diff(N,d).subs(d,D),left,right)
    assert all(N.subs({t:T,d:D})>0 for T in (left,right))
    assert s.diff(N,t).subs({t:left,d:D})<0<s.diff(N,t).subs({t:right,d:D})
    admissible(1,D,R(9,4),left,right)
admissible(1,4,R(32,5),left,right)
def gap(e,f):
    (l,L),(h,H)=roots(e)
    return ((f.subs(t,L)-f.subs(t,h))/2,(f.subs(t,l)-f.subs(t,H))/2)
for W,expect in [('0.001','.230449'),('0.003','.071674')]:
    x0,x1=gap(single.subs(d,2+R(W)),r)
    assert R(expect)-R('5e-7')<x0<=x1<R(expect)+R('5e-7')
    print('single',W,float(x0),float(x1))
critical=s.Poly(s.discriminant(s.together(F.subs(bad)).as_numer_denom()[0],t),w)
[(bracket,mult)]=critical.intervals(inf=0,sup=cap,eps=R('1e-16'))
assert mult==1 and R('.00101534')<bracket[0]<bracket[1]<R('.00101536')
assert not roots(F.subs(bad).subs(w,cap))
print('first fold',bracket)
for W in [R('.0001'),R('.001')]:
    for f in [R1,R2]:
        A,B=gap(F.subs(bad).subs(w,W),f.subs(bad).subs(w,W))
        print('four',W,float(A),float(B))
    for corner in [bad,good]:
        Q=roots(F.subs(corner).subs(w,W))
        print('roots',[[float(z) for z in i] for i in Q],[[float(R1.subs(corner).subs({w:W,t:z})) for z in i] for i in Q])
# Exclude a third event on the plus branch at fixed raw x²=12.
cap=R('.0001')
for corner in (good,bad):
    (l,L),(h,H)=roots(F.subs(corner).subs(w,cap))
    assert R('.061')<h<H<R('.064')
# Here c is reused as the extra setting nominally 1, X3=1+c.
P=pair(a,b,5,32)
X=1+c
# x3² = Z3*(5/Za + P*(Z3-Za))
e=12*(1-X*t)**2-X*(5*(1-a*t)*(1-X*t)/a+(1-b*t)*(32/b-5/a-27*t)*(X-a)/(b-a))
positive(e,R('.061'),R('.064'))
print('PASS third dial separates by work alone at 0.0001 J')
assert 2-3*R(2,4)==R(1,2)
p,q=roots(F.subs(bad).subs(w,R('.001')))
for bounds in (p,q):
    for T in bounds:
        value=R1.subs(bad).subs({t:T,w:R('.001')})
        assert abs(value-R('1.66383792276'))<R('.034')
assert gap(F.subs(bad).subs(w,R('.001')),R1.subs(bad).subs(w,R('.001')))[0]>R('.033')
print('PASS common record and nominal third response')
# Universal reconstruction via the ratio, independent of polynomial root selection.
za=s.Symbol('za', positive=True)
m=za*(u*u-y)/(2*(y-u))
S=(m+za)*(m+u*za)/(m*za*(u-1))
zero(u*(u*za+2*m)-y*(za+2*m))
zero(rest-S*za/(m+za)-1)
zero(rest-S*u*za/(m+u*za))
zero(pair(a,b,5,32)-(32*(1-t*b)/b-5*(1-t*a)/a)/(b/(1-t*b)-a/(1-t*a)))
print('PASS universal ratio reconstruction and original detector equations')
