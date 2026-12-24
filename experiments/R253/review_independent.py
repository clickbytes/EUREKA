"""R253 reviewer checks. Exact and independent of the author's scripts."""
from sympy import (symbols, Function, Matrix, Rational, I, pi, sin, cos, sqrt,
                   exp, tanh, simplify, diff, expand)

hb, q, B, E, m1, m2, q1, q2 = symbols('hbar q B E m1 m2 q1 q2', positive=True)

# R1. Any masses and charges: H' = sum m (v-u)^2/2 + U(r1-r2) is conserved,
# u = drift velocity (E along y, B along z, u = E/B along x).
t = symbols('t')
x1, y1, x2, y2 = [Function(n)(t) for n in ('x1', 'y1', 'x2', 'y2')]
U = Function('U')(x1 - x2, y1 - y2)
u = E/B


def accel(x, y, qa, ma):
    return ((qa*diff(y, t)*B - diff(U, x))/ma,
            (qa*(E - diff(x, t)*B) - diff(U, y))/ma)


H = (m1*((diff(x1, t)-u)**2 + diff(y1, t)**2)
     + m2*((diff(x2, t)-u)**2 + diff(y2, t)**2))/2 + U
a1x, a1y = accel(x1, y1, q1, m1)
a2x, a2y = accel(x2, y2, q2, m2)
rule = {diff(x1, t, 2): a1x, diff(y1, t, 2): a1y,
        diff(x2, t, 2): a2x, diff(y2, t, 2): a2y}
dH = diff(H, t).subs(rule)
assert simplify(dH.doit()) == 0
# negative control: the unboosted kinetic energy plus U is not conserved
H0 = H.subs(E/B, 0)
assert simplify(diff(H0, t).subs(rule).doit()) != 0

# R2. Any kinetic energy T(Pi): [T(Pi), Pi_y] = i hbar q B dT/dPi_x.
x, y = symbols('x y')
psi = Function('psi')(x, y)


def Px(f):
    return -I*hb*diff(f, x) + q*B*y/2*f


def Py(f):
    return -I*hb*diff(f, y) - q*B*x/2*f


assert expand(Px(Py(psi)) - Py(Px(psi)) - I*hb*q*B*psi) == 0


def T(f):   # quartic, anisotropic, not Newtonian
    return Px(Px(Px(Px(f)))) + 3*Py(Py(f))


def dTx(f):
    return 4*Px(Px(Px(f)))


assert expand(T(Py(psi)) - Py(T(psi)) - I*hb*q*B*dTx(psi)) == 0
assert expand(T(Py(psi)) - Py(T(psi))) != 0

# R3. Two-band degree from a different regular value, n = (+1,0,0).
kx, ky, m = symbols('kx ky m', real=True)
d = Matrix([sin(kx), sin(ky), m + cos(kx) + cos(ky)])
trip = d.dot(d.diff(kx).cross(d.diff(ky)))
sig = {}
for mv in (-3, -1, 1, 3):
    deg = 0
    for b in (0, pi):                      # d2 = 0
        c = -mv - cos(b)                   # d3 = 0 fixes cos kx
        if abs(c) > 1:
            continue
        a = pi/2 if c == 0 else None       # d1 > 0 picks sin kx > 0
        assert a is not None
        val = trip.subs({m: mv, kx: a, ky: b})
        assert val != 0
        deg += 1 if val > 0 else -1
    sig[mv] = -deg                         # sigma h/q^2 = -c1, c1 = degree
assert sig == {-3: 0, -1: -1, 1: 1, 3: 0}

# R4. Thermal Landau level at mu = hbar omega: E_n - mu = (n - 1/2) hbar omega.
w = symbols('w', positive=True)            # hbar omega / kT
f = lambda z: 1/(exp(z) + 1)
assert simplify(f(-w/2) + f(w/2) - 1) == 0          # f(E0)+f(E1) = 1
# hence sum_n f(E_n) = 1 + sum_{n>=2}; the note's 1 + sum_{n>=1} is larger by f(E1)
wrong_minus_right = f(w/2)
assert wrong_minus_right.subs(w, 1).evalf() > 0
assert simplify(f(-w/2) - 1) != 0

# R5. Level-crossing countermodel: the ground state is degenerate somewhere.
eta = Rational(1, 10)
eps = -3 + eta
norm = lambda a, b: sqrt(d.dot(d)).subs({m: 1, kx: a, ky: b})
assert -norm(0, 0) - eps < 0 < -norm(pi, 0) - eps
# continuity gives a theta with E_- = eps: uniqueness fails there too.

# R6. q and q/2 have a common step q/2, so that model keeps CHS.
step = Rational(1, 2)
assert all((c/step).is_integer for c in (Rational(1), Rational(1, 2)))
assert (1 + step**2)/step**2 == 5

# R7. Thermal witness at fixed particle number (1x1 torus, one particle).
b, g = symbols('beta g', positive=True)
pm = exp(b*g)/(exp(b*g) + exp(-b*g))
pp = 1 - pm
assert simplify((pm - pp - tanh(b*g)).rewrite(exp)) == 0
assert tanh(0) == 0                       # beta -> 0: sigma average -> 0
# beta -> infinity gives 1 (R3, m = 1); continuity gives every value between.

# R8. d = 2 without interaction: flat band H = dhat.sigma plus an orbital at -1.
# Ground space = lower band + orbital; tr F / d = (F_lower + 0)/2.
assert Rational(sig[1] + 0, 2) == Rational(1, 2)
n = d.subs(m, 1)
assert n.dot(n).subs({kx: 0, ky: 0}) == 9          # dhat defined (gap open)

# Second round (2026-12-24).
# S1. Projector response with degenerate (crossing) filled levels, two empty.
H0 = Matrix.diag(-1, -1, 2, 5)
Hx = Matrix([[0, 1, I, 2], [1, 3, 1 - I, 0], [-I, 1 + I, 1, I], [2, 0, -I, -2]])
Hy = Matrix([[1, -I, 1, I], [I, 0, 2, 1 + I], [1, 2, -1, 0], [-I, 1 - I, 0, 4]])
filled = (0, 1)
Pf = Matrix.diag(1, 1, 0, 0)


def cross(i, j):
    return (i in filled) != (j in filled)


dPx, dPy = [Matrix(4, 4, lambda i, j, Hd=Hd: 0 if not cross(i, j) else
                   (Hd[i, j]/(H0[i, i] - H0[j, j]) if i in filled
                    else Hd[i, j]/(H0[j, j] - H0[i, i])))
            for Hd in (Hx, Hy)]
drho = Matrix(4, 4, lambda i, j: I*dPy[i, j]/(H0[i, i] - H0[j, j])
              if cross(i, j) else 0)
assert H0*drho - drho*H0 == I*dPy
Fm = I*(Pf*(dPx*dPy - dPy*dPx)).trace()
assert expand((Hx*drho).trace() + Fm) == 0 and expand(Fm) != 0

# S2. "alpha irrational" does not make 1 + alpha^2 irrational or non-integer.
al = sqrt(2)
assert al.is_rational is False and 1 + al**2 == 3
assert expand(1 + (sqrt(2) - 1)**2) == 4 - 2*sqrt(2)     # alpha^2 irrational: works

# S3. Orientation in the paper: the signed count at the north pole is c1 = -C.
count = sum(1 if cos(a)*cos(c) > 0 else -1
            for a in (0, pi) for c in (0, pi) if -1 + cos(a) + cos(c) > 0)
assert count == 1 and sig[-1] == -1

# S4. One flux quantum per cell: nearest-neighbour Peierls phases around a
# plaquette are 1, so the two-band witness is unchanged at this nonzero B.
assert exp(2*pi*I) == 1
# A single real band has a constant 1x1 projector, hence F = 0 at any filling:
P1 = Matrix([[1]])
assert I*(P1*(P1.diff(kx)*P1.diff(ky) - P1.diff(ky)*P1.diff(kx))).trace() == 0

# S5. (sum m w)^2 <= M sum m w^2, as a sum of squares.
ma, mb, wa, wb = symbols('ma mb wa wb', real=True)
assert expand((ma + mb)*(ma*wa**2 + mb*wb**2) - (ma*wa + mb*wb)**2
              - ma*mb*(wa - wb)**2) == 0

print('PASS R253 review')
