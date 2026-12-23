"""E-022. Exact kinetic normalization, source, acceleration and clock controls."""
import sympy as s

G, M, r, k, g, U = s.symbols('G M r k g U', positive=True)
dg, dq, QE, QA, QB, Q1, Q2, K, D = s.symbols('dg dq QE QA QB Q1 Q2 K D', real=True)
charge = lambda q: dg+dq*q
source = charge(QE)
phi = -G*M*source/(k*r)
assert s.simplify(4*s.pi*r**2*phi.diff(r)-4*s.pi*G*M*source/k) == 0
assert s.simplify((r**2*phi.diff(r)).diff(r)) == 0
assert phi.subs(k, s.S.Half) == 2*phi.subs(k, 1)
product = dq*source
assert s.expand(product.subs({dq:-dq, dg:-dg}, simultaneous=True)-product) == 0
assert product.subs(dq, 0) == 0 and product.subs(dg, 0) == dq**2*QE
first, second = [product.subs(QE, q) for q in (Q1, Q2)]
slope = (second-first)/(Q2-Q1)
assert s.cancel(slope-dq**2) == 0 and s.cancel(first-Q1*slope-dq*dg) == 0
assert first.subs(Q1, Q2) == second
a, b = [g*(1+source*charge(q)/k) for q in (QA,QB)]
mean = (a+b)/2
eta = (a-b)/mean
assert s.cancel(eta*mean/(g*(QA-QB))-product/k) == 0
assert (a-b).subs(QA,QB) == 0
signal = -K*D*U/k
row = s.Matrix([signal]).jacobian([K,D])
assert row.subs({K:0, D:0}).rank() == 0
assert row.subs({K:1, D:0}).rank() == row.subs({K:0, D:1}).rank() == 1
scale = {dg:2*dg, dq:2*dq, k:4*k}
for quantity in (a, b, signal.subs(D,product)):
    assert s.cancel(quantity.subs(scale,simultaneous=True)-quantity) == 0
example = {dg:-s.Rational(1,20), dq:s.Rational(1,10), QE:s.Rational(1,4),
           k:2, K:3, U:s.Rational(1,1000), QA:s.Rational(1,2), QB:0}
assert product.subs(example) == -s.Rational(1,400)
assert signal.subs(D,product).subs(example) == s.Rational(3,800000)
assert (a/g).subs(example) == 1 and (b/g).subs(example) == 1+s.Rational(1,1600)
assert eta.subs(example) == -s.Rational(2,3201)
f = (1-s.Rational(39999,40000))/2
assert f == s.Rational(1,80000) and f/(1-f) == s.Rational(1,79999)
assert 2*(1-f)/f == 159998 and 2/f == 400**2
print("PASS F05 normalization, signed inverse, zero rank, clock/acceleration scaling, historical PPN")
