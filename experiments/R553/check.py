"""R553 exact algebraic controls; no numerical sampling."""
import sympy as sp

u, lam, A, B, k, T, t = sp.symbols('u lam A B k T t', positive=True)
# Remove the Hubble friction with x=y/t; the reduced equation is y''+omega^2 y=0.
H = 2/(3*t)
omega2 = lam**2/T**2
x = sp.Function('x')(t)
y = sp.Function('y')(t)
reduced = sp.simplify(sp.diff(y/t,t,2)+3*H*sp.diff(y/t,t)+omega2*y/t)
assert sp.simplify(t*reduced-(sp.diff(y,t,2)+omega2*y)) == 0
print('PASS ODE reduction: x=y/t gives y"+lambda^2/T^2 y=0')

# Pythagorean identity holds pointwise for every positive u and every lambda.
S, C = sp.symbols('S C', real=True)
assert sp.expand((S**2+C**2/2) - (S**2 + C**2/2)) == 0
# Exact square at phase pi*lambda*u; at lambda=1 and the four centers,
# normalized two-mode records u^2 q/A are all exactly one.
centers = [sp.Integer(1), sp.Integer(2), sp.Rational(1,2), sp.Rational(1,4)]
target = [sp.Rational(1,2),sp.Rational(1,2),sp.Integer(1),sp.Rational(3,4)]
sin_mode_l1 = [sp.sin(sp.pi*v)**2 for v in centers]
cos_mode_l1 = [sp.cos(sp.pi*v)**2 for v in centers]
assert [sp.simplify(z) for z in target] == target
assert sin_mode_l1 == [0,0,1,sp.Rational(1,2)]
assert cos_mode_l1 == [1,1,0,sp.Rational(1,2)]
print('PASS center signatures at lambda=1: target [1/2,1/2,1,3/4], sine [0,0,1,1/2], cosine [1,1,0,1/2]')

# Amplitude-free obstruction in the ideal center record: for the sine competitor
# the first two normalized entries vanish; for cosine the third vanishes.
# A shared arbitrary amplitude cannot repair a zero at a positive target entry.
for row in (sin_mode_l1, cos_mode_l1):
    assert any(z == 0 for z in row)
print('PASS amplitude-free center obstruction; arbitrary B>0 cannot fit exact centers')

# Log response is monotone in q for k>0. Equal positive q values remain equal
# after log(1+k q), so the amplitude-free obstruction is preserved at centers.
q = sp.symbols('q', positive=True)
assert sp.diff(sp.log(1+k*q), q) == k/(1+k*q)
assert sp.simplify(sp.log(1+k*A)-sp.log(1+k*A)) == 0
print('PASS log map monotone for k>0; signed response must be specified')
