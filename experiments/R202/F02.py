"""E-089. Exact SI factors and a rigid rotation of radial Maxwell data."""
import sympy as s

x, y, z = s.symbols("x y z", real=True)
e0, A, b, volts, volume = s.symbols("epsilon0 A b volts volume", positive=True)
r2 = x*x+y*y+z*z
q = s.Function("q")(r2)
position = s.Matrix([x, y, z])
I = s.eye(3)
ex, ey, ez = I.columnspace()
rot = s.Matrix.hstack(-ez, ey, ex)
assert rot.T*rot == I and rot.det() == 1 and rot*ez == ex
# A radial gradient q(r²) x rotated by a fixed unit axis n.
n = s.Matrix(s.symbols("n1:4", real=True))
field = q*position.cross(n)
assert s.expand(sum(field[i].diff(coord) for i, coord in enumerate(position))) == 0
assert (rot*field - q*(rot*position).cross(rot*n)).applyfunc(s.expand) == s.zeros(3, 1)
# From integral grad(psi) grad(psi)^T = A I by spherical symmetry.
L = s.Matrix.hstack(*(v.cross(n) for v in (ex, ey, ez)))
assert (L*L.T - (n.dot(n)*I - n*n.T)).applyfunc(s.expand) == s.zeros(3)
U = e0*A
for axis in [ez, ex, (ex + 2*ey + 2*ez)/3]:
    tensor = L.subs(dict(zip(n, axis)))
    second = A*tensor*tensor.T
    assert e0*s.trace(second)/2 == U
    flux = U*I - e0*second
    assert flux == U*axis*axis.T
    assert s.trace(flux)/(3*volume) == U/(3*volume)
assert rot*(U*ez*ez.T)*rot.T == U*ex*ex.T
assert (U*(ez*ez.T-ex*ex.T))[2, 2] == U
# Bump psi in volts inside r < b. At (b/2,0,0) the two p maps differ.
psi = volts*s.exp(-1/(1-r2/b**2))
gradient = s.Matrix([psi.diff(u) for u in position]).subs({x:b/2, y:0, z:0})
assert gradient.cross(ex) == s.zeros(3, 1)
assert gradient.cross(ez) == 16*volts*s.exp(-s.Rational(4, 3))*ey/(9*b)
print("PASS F02 divergence, rotation, SI energy, integrated pressure and signed zz contrast, local pressure mismatch")
