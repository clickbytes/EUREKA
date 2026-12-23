"""R170. Exact algebra for conditional responses, without measured inputs."""

import sympy as sp


def equal(left, right):
    error = sp.cancel(left - right)
    if error != 0:
        raise AssertionError(error)


x, z, v, L, scale, L1, L2 = sp.symbols("x z v L scale L1 L2", positive=True)
a, b, c, d = sp.symbols("a b c d", real=True)  # g_A, g_B positive on the interval


def slope(ratio):
    return sp.cancel(x * ratio.diff(x) / ratio)


# X. Both energy scales are in J. A common positive factor drops out.
equal((scale*v)/(scale*L), v/L)
gA, gB = a + b*x, c + d*x
mass = gA/gB
equal((a-mass*c)/(mass*d-b), x)  # D != 0, admissible ratio only
equal(((a*L + b*v)/(c*L + d*v)).subs(v, L*x), mass)

# M. Species are rows and events are columns in the S4 minor.
minor = sp.Matrix([[L1*g, L2*g.subs(x, z)] for g in (gA, gB)]).det()
equal(minor, L1*L2*(a*d-b*c)*(z-x))
equal(mass.subs(x, z)-mass, -minor/(L1*L2*gB*gB.subs(x, z)))
M = slope(mass)
equal(M, b*x/gA - d*x/gB)
equal(M, x*(b*c-a*d)/(gA*gB))
equal(M.subs({c: scale*a, d: scale*b}), 0)
equal(minor.subs(z, x), 0)

# C and B. Use independent positive gap functions, with a common h.
FA, FB = [sp.Function(name, positive=True)(x) for name in ("FA", "FB")]
clock = FA/FB
C = slope(clock)
equal(C, slope(FA)-slope(FB))
equal(slope(clock/mass), C-M)
equal(slope(scale*mass), M)
m = 1+x
r = (1+x)*(1+(x-1)**2)
equal(slope(r).subs(x, 1), sp.Rational(1, 2))
equal(slope(r).subs(x, 1), slope(m).subs(x, 1))
equal(m.subs(x, 2)/m.subs(x, 1), sp.Rational(3, 2))
equal(r.subs(x, 2)/r.subs(x, 1), 3)

# N. Project responses onto the left null row of the first sensitivity column.
u, w, p, q = sp.symbols("u w p q", real=True)  # log increments and second sensitivities
dm, dn = M*u+p*w, C*u+q*w
residual = C*dm-M*dn
equal(residual.subs(w, 0), 0)
equal(residual, -(M*q-C*p)*w)
equal(residual.subs({p: M, q: C}), 0)
# Two independent directions can be hidden by identical response columns.
for columns, rank in [([[1, 1], [2, 2]], 1), ([[1, 0], [2, 1]], 2),
                      ([[0, 0], [0, 0]], 0)]:
    equal(sp.Matrix(columns).rank(), rank)

print("R170 X M C B N: exact identities, slope counterexample and rank controls PASS")
