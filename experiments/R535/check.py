"""Hand-coded symmetric square and exact weighted null controls."""
import sympy as s

t = s.symbols("t", positive=True)
H, Q, x = [s.Function(n)(t) for n in ("H", "Q", "x")]
v = x.diff(t)
accel = -3*H*v - Q*x
A = 9*H
B = 3*H.diff(t) + 18*H**2 + 4*Q
C = 12*H*Q + 2*Q.diff(t)
def operator(z):
    return z.diff(t, 3) + A*z.diff(t, 2) + B*z.diff(t) + C*z

assert s.expand(operator(x**2).subs(x.diff(t, 3), accel.diff(t)).subs(x.diff(t, 2), accel)) == 0
psi = s.Function("psi")(t)
def adjoint(p):
    return -p.diff(t, 3) + (A*p).diff(t, 2) - (B*p).diff(t) + C*p

boundary = psi*x.diff(t,2) + (A*psi-psi.diff(t))*v + (psi.diff(t,2)-(A*psi).diff(t)+B*psi)*x
assert s.expand(psi*operator(x)-x*adjoint(psi)-boundary.diff(t)) == 0
print("PASS AF1-AF2 symmetric square and adjoint boundary terms")
A, B, C = 9/t, 19/t**2, 8/t**3
assert operator(t**-2) == 0
base = (t-1)**3*(2-t)**3
gates = [t**3*base, t**4*base]
def moment(f):
    return s.integrate(s.cancel(f), (t,1,2))
weights = [s.cancel(adjoint(p)) for p in gates]
for p, w in zip(gates, weights):
    assert all(p.diff(t,j).subs(t,k)==0 for j in range(3) for k in (1,2))
    assert moment(w) == moment(C*p)
c = s.Matrix([moment(w) for w in weights])
def readings(z):
    return s.Matrix([moment(w*z) for w in weights])
assert readings(7+3/t**2) == 7*c
assert c[0] != 0
print("PASS AF3 offset weights", list(c))
def residual(z):
    return s.Matrix.hstack(c, readings(z)).det()
r1, r2 = residual(t), residual(t**2)
assert r1 and r2
hidden = t**2-r2/r1*t
assert residual(hidden) == 0 and s.cancel(operator(hidden)).diff(t) != 0
assert s.cancel(operator(hidden)/C).diff(t) != 0
print("PASS AF4-AF5 residuals", r1, r2, "hidden", hidden)
assert s.expand((c[0]*weights[1]-c[1]*weights[0])) != 0
print("PASS offset-free combined weight nonzero")
