"""Lifted coefficients for a specified a(t) and an exact expanding control."""
import sympy as s

t = s.symbols("t", positive=True)
a, y = [s.Function(n)(t) for n in ("a", "y")]
H, r = a.diff(t)/a, a**-3
m, k, offset = s.symbols("mu kappa y0", real=True)
Q = m+k*r
def base(f):
    return f.diff(t,3)+9*H*f.diff(t,2)+(3*H.diff(t)+18*H**2)*f.diff(t)
def row(f):
    return s.Matrix([[4*f.diff(t)+12*H*f, r*(4*f.diff(t)+6*H*f), -12*H, -6*H*r]])

u = s.Matrix([m,k,m*offset,k*offset])
direct = base(y)+4*Q*y.diff(t)+(12*H*Q+2*Q.diff(t))*(y-offset)
assert s.expand(direct-base(y)-(row(y)*u)[0]) == 0
print("PASS AG1-AG2 scale-factor sign and lifted response")
H, r = s.Rational(2,3)/t, t**-2
x = s.sin(t)/t
assert s.simplify(x.diff(t,2)+3*H*x.diff(t)+x) == 0
z = 7+x**2
assert s.simplify(base(z)+(row(z)*s.Matrix([1,0,7,0]))[0]) == 0
epochs = [s.pi, 2*s.pi, s.pi/2, s.pi/4]
M = s.Matrix.vstack(*[row(z).subs(t, e) for e in epochs])
rhs = s.Matrix([-base(z).subs(t,e) for e in epochs])
det = s.factor(M.det())
assert det.is_nonzero
assert (M.inv()*rhs).applyfunc(s.simplify) == s.Matrix([1,0,7,0])
print("PASS AG3-AG4 determinant", det, "solution (1, 0, 7, 0)")
# Field mixture with different phase. A nonzero admixture retains rank.
mixed = z+s.cos(t)**2/(2*t**2)
M2 = s.Matrix.vstack(*[row(mixed).subs(t, e) for e in epochs])
assert s.factor(M2.det()).is_nonzero
assert s.simplify(base(mixed)+(row(mixed)*s.Matrix([1,0,7,0]))[0]) == 0
w = mixed-7
moment = (w.diff(t,2)+3*H*w.diff(t)+2*w)/2
assert s.trigsimp(s.expand(w*moment-w.diff(t)**2/4)) == 1/(2*t**4)
print("PASS AG5 full rank mixture, determinant", s.factor(M2.det()), "state determinant 1/(2 t^4)")
H, r = s.S.Zero, s.S.One
assert row(y) == s.Matrix([[4*y.diff(t),4*y.diff(t),0,0]])
print("PASS AG5 static degeneracy")
