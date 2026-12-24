"""R237/F03 exact checks: exits."""
import sympy as sp

# vDVZ: static and light exchange, massless (1/2) against massive (1/3) trace term
eta = sp.diag(-1, 1, 1, 1)
def ex(T1, T2, a):
    up = eta*T2*eta
    full = sum(T1[i, j]*up[i, j] for i in range(4) for j in range(4))
    return full - a*(eta*T1).trace()*(eta*T2).trace()
mass = sp.diag(1, 0, 0, 0)
light = sp.zeros(4); light[0, 0] = light[1, 1] = light[0, 1] = light[1, 0] = 1
half, third = sp.Rational(1, 2), sp.Rational(1, 3)
n0, l0 = ex(mass, mass, half), ex(light, mass, half)
n1, l1 = ex(mass, mass, third), ex(light, mass, third)
assert (n0, l0, n1, l1) == (half, 1, 2*third, 1)
gam = sp.symbols('gam')
assert sp.solve(sp.Eq((1 + gam)/2, (l1/n1)/(l0/n0)), gam) == [half]
assert n1/n0 == sp.Rational(4, 3)

# Massive Fierz-Pauli operator is invertible off shell: any source, conserved or not
pairs = [(i, j) for i in range(4) for j in range(i, 4)]
k = sp.Matrix([2, 1, 0, 0]); ku = eta*k; k2 = (k.T*ku)[0]; m2 = sp.Integer(5)
def op(h, m2):
    tr = (eta*h).trace(); v = h*ku
    Ric = sp.Matrix(4, 4, lambda a, b: (-(k[a]*v[b] + k[b]*v[a]) + k2*h[a, b] + k[a]*k[b]*tr)/2)
    G = Ric - eta*(eta*Ric).trace()/2
    return G + m2*(h - eta*tr)/2
def mat(m2):
    cols = []
    for (a, b) in pairs:
        h = sp.zeros(4); h[a, b] = h[b, a] = 1
        o = op(h, m2); cols.append([o[i, j] for i, j in pairs])
    return sp.Matrix(cols).T
assert mat(m2).rank() == 10
assert mat(0).rank() == 6          # massless: four gauge directions, source must be conserved

# Bimetric linear theory: mode diagonalization
Mg, Mf, h, f, a, b, T1, T2 = sp.symbols('Mg Mf h f a b T1 T2', positive=True)
M2 = Mg**2 + Mf**2
u = (Mg**2*h + Mf**2*f)/M2; v = h - f
assert sp.simplify(M2*u**2 + Mg**2*Mf**2/M2*v**2 - Mg**2*h**2 - Mf**2*f**2) == 0
cu, cv = T1 + T2, (Mf**2*T1 - Mg**2*T2)/M2
assert sp.simplify(cu*u + cv*v - h*T1 - f*T2) == 0
def V(c1, c2, y):     # y = exp(-m r); static exchange in units of the massless one
    u1, u2 = 1, 1
    v1 = {1: Mf**2/M2, 2: -Mg**2/M2}
    return u1*u2/M2 + sp.Rational(4, 3)*y*v1[c1]*v1[c2]/(Mg**2*Mf**2/M2)
y = sp.symbols('y')
third4 = sp.Rational(4, 3)
assert sp.simplify(V(1, 1, y) - (1 + third4*Mf**2/Mg**2*y)/M2) == 0
assert sp.simplify(V(1, 2, y) - (1 - third4*y)/M2) == 0
assert sp.simplify(V(1, 1, y) - V(1, 2, y)) != 0
assert sp.simplify((V(1, 1, y) - V(1, 2, y)).subs(y, 0)) == 0

# Scalar with species couplings; one-form coupling
G, M, aX, aY, aS, r = sp.symbols('G M aX aY aS r', positive=True)
acc = lambda aa: G*M*(1 + aa*aS)/r**2
eta_ = sp.simplify(2*(acc(aX) - acc(aY))/(acc(aX) + acc(aY)))
assert sp.simplify(eta_ - 2*aS*(aX - aY)/(2 + aS*(aX + aY))) == 0
assert eta_.subs(aX, aY) == 0 and eta_.subs({aX: 2, aY: 1, aS: 1}) != 0
print('F03 ok')
