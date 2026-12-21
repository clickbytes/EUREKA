import sympy as s
m,n,q,a,k,d=s.symbols('M N q a k d',positive=True)
h=lambda x:s.sqrt(1+x*x)
tangent=lambda x:(1+a*x)/h(a)
def zero(e):
    assert s.simplify(e)==0
for f,g in [(h,1/h(q)),(tangent,1/h(a))]:
    zero(f(q)-q*f(q).diff(q)-g)
    zero(s.diff(m*f(q/m),m)-g.subs(q,q/m))
zero((n*h(q/n)-m*h(q/m))*(n*h(q/n)+m*h(q/m))-(n**2-m**2))
zero(n*tangent(q/n)-m*tangent(q/m)-(n-m)/h(a))
zero(tangent(a)-h(a))
zero(h(q).diff(q).subs(q,a)-a/h(a))
zero((1-k)+k*(1-1/k+d/k)-d)
zero(h(q).diff(q,2)-h(q)**(-3))
assert 5-s.sqrt(18)>s.sqrt(32)-5
assert s.Rational(4,5)>5-s.sqrt(18)
assert 1/h(s.Rational(3,4))==s.Rational(4,5)
print('PASS fixed momentum derivative, matched phase, finite secant, tail plateau, contact, process map and strict example')
