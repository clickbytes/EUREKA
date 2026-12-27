"""Exact design comparisons and deterministic source arithmetic."""
from sympy import Matrix, Rational as Q, sqrt, symbols, diff, integrate, simplify, log

left, right, y = Matrix([1,0,1]), Matrix([1,2,3]), Matrix([1,1,3])
normal = Matrix([-1,-1,1])/3
assert normal.dot(left) == normal.dot(right) == 0
assert normal.dot(y) == Q(1,3)
positive = (left+right)*Q(2,3)
assert max(map(abs, y-positive)) == Q(1,3)
assert max(map(abs, y-(positive+y)/2)) == Q(1,6)
assert min(*left,*right) >= 0 and max(y) == 3
print("PASS P188 primal and dual supports, prospective midpoint")
t = (209+sqrt(104209))/156
price = (12+6*t)/(22+31*t)
assert simplify(price-(18*t-31)/(24+28*t)) == 0
assert simplify(price-(-1549+5*sqrt(104209))/256) == 0
assert Q(31,18)<t and price < Q(18,28)
r = Q(7295140654,10**10)
print("D2-05 simultaneous determinant touch, rounded held direction",
      float(price), float(max((12+6*r)/(22+31*r), (31-18*r)/(24+28*r))))
a, b, e, r, u = symbols("a b e r u", real=True)
assert simplify((b*u+r)-(a*u+r)-(b-a)*u) == 0
print("PASS D5-03 equal reference removed")
f, h, C = symbols("f h C", positive=True)
assert integrate(C*f, (f,0,h))/h == C*h/2
print("PASS D6-01 derivative remainder",C*h/2)
H,m,K,J,E,d = symbols("H m K J E d", positive=True)
score = 2*d*E/H+d*K*J*H/(4*m)
assert simplify(diff(score,H).subs(H,sqrt(8*m*E/(K*J)))) == 0
assert diff(score,H,2).is_positive
assert 2*integrate(f,(f,0,H/(2*m)))*m/H == H/(4*m)
assert Q(10,4*4) == Q(5,8)
print("PASS D2-02 optimal linear aperture and five-site geometry")
