"""R233/F02 exact checks: the obstructed law and its workarounds."""
import sympy as sp
from sympy.calculus.euler import euler_equations

t, gam, om, m = sp.symbols('t gamma omega m', positive=True)
x, y, l1, l2 = [sp.Function(n)(t) for n in ('x', 'y', 'l1', 'l2')]
d = lambda z, k=1: z.diff(t, k)

N = sp.Matrix([[0, sp.Rational(1, 2)], [0, 0]])
Phi = sp.diag(0, 1) - N*N
a, b, c = [sp.Function(n)(t) for n in 'abc']
g = sp.Matrix([[a, b], [b, c]])
assert (g*Phi - (g*Phi).T)[0, 1] == b
e2 = g.diff(t) - g*N - N.T*g
assert e2[0, 1].subs(b, 0).doit() == -a/2          # forces a = 0, det g = 0
# negative control: the isotropic oscillator has a regular multiplier
I = sp.eye(2)
assert I*I - (I*I).T == sp.zeros(2) and I.det() != 0

A, B, C, D = sp.symbols('A B C D')
Y = A*sp.cos(t) + B*sp.sin(t)
X = C + D*t - A*sp.sin(t) + B*sp.cos(t)
assert sp.simplify(X.diff(t, 2) + Y.diff(t)) == 0 and sp.simplify(Y.diff(t, 2) + Y) == 0


def EL(L, funcs):
    out = []
    for f in funcs:
        r = 0
        for k in range(3):
            s = d(f, k) if k else f
            z = sp.Dummy()
            part = L.subs(s, z).diff(z).subs(z, s)
            r += (-1)**k*(part.diff(t, k) if k else part)
        out.append(sp.expand(r.doit()))
    return out


# Bateman doubling
L2 = -d(l1)*d(x) - d(l2)*d(y) + l1*d(y) + l2*y
ex, ey, e1, e2_ = EL(L2, [x, y, l1, l2])
assert sp.expand(e1 - (d(x, 2) + d(y))) == 0 or sp.expand(e1 + (d(x, 2) + d(y))) == 0
assert sp.expand(e2_ - (d(y, 2) + y)) == 0 or sp.expand(e2_ + (d(y, 2) + y)) == 0
assert sp.expand(ex - d(l1, 2)) == 0
assert sp.expand(ey - (d(l2, 2) - d(l1) + l2)) == 0
H2 = sum(d(f)*L2.diff(d(f)) for f in (x, y, l1, l2)) - L2
assert sp.expand(H2 - (-d(l1)*d(x) - d(l2)*d(y) - l2*y)) == 0

# Degenerate second-order Lagrangian
L3 = (d(x) - d(y, 2))**2/2 + d(y)**2/2 - y**2/2
ex, ey = EL(L3, [x, y])
Xd = d(x) - d(y, 2)
assert sp.expand(ex + Xd.diff(t)) == 0
assert sp.expand(ey + y + d(y, 2) + Xd.diff(t, 2)) == 0
u_, v_ = sp.symbols('u_ v_')
assert sp.hessian((u_ - v_)**2/2, (u_, v_)).det() == 0
# energy of L3 (Ostrogradsky form), constant on the general solution
px = L3.diff(d(x))
p1 = L3.diff(d(y)) - d(L3.diff(d(y, 2)))
p2 = L3.diff(d(y, 2))
H3 = px*d(x) + p1*d(y) + p2*d(y, 2) - L3
onsh = sp.simplify(H3.subs({x: X, y: Y}).doit())
assert sp.simplify(onsh - (D**2 + A**2 + B**2)/2) == 0

# Caldirola-Kanai and the equilibrium argument
q = sp.Function('q')(t)
L = sp.exp(gam*t)*m*(d(q)**2 - om**2*q**2)/2
H = d(q)*L.diff(d(q)) - L
Emech = m*(d(q)**2 + om**2*q**2)/2
assert sp.simplify(H - sp.exp(gam*t)*Emech) == 0
Q, V = sp.symbols('Q V')
gg = sp.Function('g')(Q, V)
mult = V*gg.diff(Q) + sp.diff((-gam*V - om**2*Q)*gg, V)
assert sp.simplify(mult - (V*gg.diff(Q) + (-gam*V - om**2*Q)*gg.diff(V) - gam*gg)) == 0
print('PASS R233/F02')
