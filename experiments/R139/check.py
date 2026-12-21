"""Cross-check a positive kinetic scale using stable affine readings."""
import sympy as s
m,a,b,h,g,t,X = s.symbols('M a b h g t X',positive=True)
A = s.symbols('A',real=True)
D = lambda k:m/(m+k)
Y = lambda k:A+g*D(k)
I = s.factor((Y(0)-Y(a))/(Y(0)-Y(b)))
assert s.factor(I-a*(m+b)/(b*(m+a)))==0
assert s.factor(a*b*(1-I)/(I*b-a)-m)==0
assert s.factor(s.diff(I,m)-a*(a-b)/(b*(m+a)**2))==0
assert s.factor(I.xreplace({a:t*a,b:t*b,m:t*m})-I)==0
assert s.factor(m**2+a*(2*m+a)-(m+a)**2)==0
gain = (Y(0)-Y(a))*(X+a)/a
assert s.factor(Y(0)-gain+gain*X/(X+a)-Y(a))==0
assert s.factor((Y(0)-Y(h))*(m+h)-g*h)==0
assert s.factor(Y(h).subs(g,0)-Y(0).subs(g,0))==0
assert s.factor(Y(h).subs(g,g*t)+g*(1-t)-(A+g*(1-t+t*D(h))))==0
for k,value in [(0,13),(2,9),(6,s.Rational(29,5)),(12,4)]:
    # y=1+12*4/(4+k). The trial values for external checks are calculated independently.
    measured = Y(k).subs({A:1,g:12,m:4})
    assert measured==value
print('PASS kinetic shell, derivative, exact inversion, affine alias, scale and extra reading')
line = lambda k:k/(Y(0)-Y(k))
assert s.factor(line(h)-(m+h)/g)==0
assert s.factor((b-a)*(line(h)-line(a))-(h-a)*(line(b)-line(a)))==0
assert (s.Rational(12,13-4)-s.Rational(2,13-9))*4 == 10*(6/(13-s.Rational(29,5))-s.Rational(2,4))
assert s.Rational(12,13-3)!=s.Rational(4,3)
print('PASS independent secant condition and perturbed fourth reading')
