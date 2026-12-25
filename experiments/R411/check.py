"""R411 scalar derivative, conserved displacements and undivided first variations."""
from sympy import Function, Rational, diff, simplify, symbols

z, H, C, rho, omega, f = symbols("z H C rho omega f", positive=True)
F = Function("F")
assert simplify((rho/omega**3)/(H/omega)**3-z).subs(z,rho/H**3) == 0
assert omega**4*(H/omega)**4 == H**4
matter = H**4*F(rho/H**3)
lagrangian = C*H**4-matter
h = z*diff(F(z),z)
K = C-F(z)+h
G = 4*K-h
b = z*diff(F(z),z,2)/diff(F(z),z)
D = G-z*diff(G,z)
assert simplify(diff(lagrangian,H).subs(rho,z*H**3)-H**3*G) == 0
assert simplify(diff(matter,rho).subs(rho,z*H**3)-H*diff(F(z),z)) == 0
assert simplify(z*diff(G,z)-h*(3*b-1)) == 0
assert simplify(D-4*K+3*b*h) == 0

t, x = symbols("t x")
anti = Function("anti")(t,x)
assert diff(diff(anti,x),t)-diff(diff(anti,t),x) == 0
p, R, eps = symbols("p R eps")
new_H = H*(1+eps*p)
new_z = z*(1+eps*R)
current = new_H**3*G.subs(z,new_z)
mu = new_H*diff(F(z),z).subs(z,new_z)
assert simplify(diff(current,eps).subs(eps,0)/H**3-3*G*p-z*diff(G,z)*R) == 0
assert simplify(diff(mu,eps).subs(eps,0)/mu.subs(eps,0)-p-b*R) == 0
div_q, div_w, Rt = symbols("div_q div_w Rt")
scalar = G*(div_q-div_w-Rt)+z*diff(G,z)*Rt-G*div_q
assert simplify(scalar+D*Rt+G*div_w) == 0


def coefficients(law):
    return [simplify(expr.subs(F(z),law).doit()) for expr in (K,h,b,G,D)]


assert coefficients(f*z) == [C,f*z,0,4*C-f*z,4*C]
assert coefficients(f*z**Rational(4,3))[2:] == [Rational(1,3),4*C,4*C]
for multiplier, expected in [(1,[2,2,1,6,2]), (2,[3,4,1,8,0])]:
    assert [expr.subs({C:1,z:1}) for expr in coefficients(multiplier*z**2)] == expected
print("PASS R411 weights, current, action derivatives, scalar row, dust and pressure branches")
