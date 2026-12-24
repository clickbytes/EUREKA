"""F01: clean system, exact symbolic checks."""
from sympy import symbols, Matrix, cos, sin, simplify, diff, solve, Rational, I, limit, oo, integrate, pi

t, q, m, B, E, w0, w, a, phi, rho, c = symbols('t q m B E omega0 omega A phi rho c', positive=True)
wc = q*B/m
# general solution for E along y: drift E/B plus a circle
vx = E/B + a*cos(wc*t + phi)
vy = -a*sin(wc*t + phi)
assert simplify(diff(vx, t) - q/m*(vy*B)) == 0
assert simplify(diff(vy, t) - q/m*(E - vx*B)) == 0
T = 2*pi/wc
assert simplify(integrate(vx, (t, 0, T))/T - E/B) == 0
assert simplify(integrate(vy, (t, 0, T))/T) == 0
# mixed species, internal forces cancel: 0 = rho E + J x B, any masses
q1, q2, f, v1x, v1y, v2x, v2y = symbols('q1 q2 f v1x v1y v2x v2y')
F1 = q1*Matrix([v1y*B, E - v1x*B]) + Matrix([f, f])
F2 = q2*Matrix([v2y*B, E - v2x*B]) - Matrix([f, f])
Jx, Jy = q1*v1x + q2*v2x, q1*v1y + q2*v2y
assert simplify(F1 + F2 - Matrix([Jy*B, (q1 + q2)*E - Jx*B])) == Matrix([0, 0])
# trap countermodel: static solution has zero velocity, shifted position
x, y = symbols('x y')
s = solve([-m*w0**2*x, q*E - m*w0**2*y], [x, y])
assert s[x] == 0 and s[y] == q*E/(m*w0**2)
assert simplify(E/B) != 0                    # negative control: clean value is not zero
# finite frequency
X, Y = symbols('X Y')
s = solve([-I*w*X - q/m*Y*B, -I*w*Y - q/m*(E - X*B)], [X, Y])
assert simplify(s[X] - E/B*wc**2/(wc**2 - w**2)) == 0
assert simplify(s[X].subs(w, 2*wc) - E/B) != 0
# fixed density: no plateau; fixed mu with k filled levels: constant
assert diff(rho/B, B) != 0
k, h = symbols('k h', positive=True)
assert diff((k*q*(q*B)/h)/B, B) == 0
# any masses and charges: sum m (v-u)^2/2 + U is conserved (u = (E/B, 0))
m1, m2, u1x, u1y, u2x, u2y, gx, gy = symbols('m1 m2 u1x u1y u2x u2y gx gy')
a1 = Matrix([q1*u1y*B - gx, q1*(E - u1x*B) - gy])/m1
a2 = Matrix([q2*u2y*B + gx, q2*(E - u2x*B) + gy])/m2
dU = gx*(u1x - u2x) + gy*(u1y - u2y)
rate = (m1*Matrix([u1x - E/B, u1y]).dot(a1) + m2*Matrix([u2x - E/B, u2y]).dot(a2) + dU)
assert simplify(rate) == 0
assert simplify(m1*Matrix([u1x, u1y]).dot(a1) + m2*Matrix([u2x, u2y]).dot(a2) + dU) != 0
# any kinetic energy: [T(pi), pi_y] = i hbar q B dT/dpi_x on a test function
from sympy import Function, expand
hb = symbols('hbar', positive=True)
psi = Function('psi')(x, y)
px = lambda g: -I*hb*g.diff(x) + q*B*y/2*g
py = lambda g: -I*hb*g.diff(y) - q*B*x/2*g
T = lambda g: px(px(px(g))) + py(py(g))
assert expand(T(py(psi)) - py(T(psi)) - I*hb*q*B*3*px(px(psi))) == 0
print('F01 PASS')
