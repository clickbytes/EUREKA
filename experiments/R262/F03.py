"""R262 F03: the three one-mode countermodels and the order of limits."""
import sympy as sp

nu, k, I, g, e0, t, y, r, th = sp.symbols("nu k I gamma eps0 t y r theta", positive=True)

# stationary variance of dZ = -nu k^2 Z dt + sqrt(2I) dW :  0 = -2 nu k^2 v + 2I
v = sp.Symbol("v")
var = sp.solve(-2*nu*k**2*v + 2*I, v)[0]
assert var == I/(nu*k**2)
assert sp.simplify(nu*k**2*var - I) == 0                    # loss = input
assert sp.limit(nu*var, nu, 0) == I/k**2 != 0               # C1: WAD fails
k2 = nu**sp.Rational(-1, 4)
assert sp.limit((nu*var).subs(k, k2), nu, 0) == 0           # C2: WAD holds
assert sp.cos(k2*r).subs(r, sp.pi*nu**sp.Rational(1, 4)) == -1  # P(r) = -I at r -> 0

# C3: decaying fine shear solves the equations
A2 = 2*e0/g*sp.exp(-2*g*t)
kk = sp.sqrt(g/nu)
u = sp.sqrt(A2)*sp.cos(kk*y + th)
assert sp.simplify(u.diff(t) - nu*u.diff(y, 2)) == 0
assert sp.simplify(nu*kk**2*A2/2 - e0*sp.exp(-2*g*t)) == 0
assert sp.limit(nu*A2/2, nu, 0) == 0
S2 = A2*(1 - sp.cos(kk*r))
assert S2.subs(r, sp.pi/kk) == 2*A2                         # UCP fails
# phase average of the cubed increment vanishes
assert sp.simplify(sp.integrate(sp.expand((sp.cos(th + r) - sp.cos(th))**3), (th, 0, 2*sp.pi))) == 0

# smooth field: the third moment starts at r^3 (negative control for swapping limits)
a1, a2 = sp.symbols("a1 a2")
du = sp.series(a1*(sp.sin(r + th) - sp.sin(th)) + a2*(sp.sin(2*r + 2*th) - sp.sin(2*th)), r, 0, 3).removeO()
cube = sp.expand(du**3)
assert cube.coeff(r, 0) == cube.coeff(r, 1) == cube.coeff(r, 2) == 0 and cube.coeff(r, 3) != 0

# laminar shear under a fixed steady force F sin(ky): input grows as 1/nu
F = sp.Symbol("F", positive=True)
w = F*sp.sin(k*y)/(nu*k**2)
assert sp.simplify(nu*w.diff(y, 2) + F*sp.sin(k*y)) == 0
inp = sp.integrate(F*sp.sin(k*y)*w, (y, 0, 2*sp.pi/k))*k/(2*sp.pi)
assert sp.simplify(inp - F**2/(2*nu*k**2)) == 0

# Holder threshold
h = sp.Symbol("h")
assert sp.solve(sp.Eq(3*h - 1, 0), h) == [sp.Rational(1, 3)]
assert sp.limit(r**(3*sp.Rational(2, 5))/r, r, 0) == 0
# C4: white force from rest; WAD and small increments hold, input I, loss -> 0
vt = I/(nu*k**2)*(1 - sp.exp(-2*nu*k**2*t))
assert vt.subs(t, 0) == 0 and sp.simplify(vt.diff(t) + 2*nu*k**2*vt - 2*I) == 0
assert sp.limit(vt, nu, 0) == 2*I*t and sp.limit(nu*vt, nu, 0) == 0
assert sp.limit(nu*k**2*vt, nu, 0) == 0 != I
print("ok F03")
