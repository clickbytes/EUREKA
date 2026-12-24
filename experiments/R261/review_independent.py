"""Independent reviewer checks for R261 / FR40. Exact arithmetic only; no author code."""
from sympy import (I, Matrix, BlockMatrix, Poly, Rational, diag, expand, eye, gcd,
                   simplify, sqrt, symbols, zeros, Heaviside, resultant, diff, conjugate)

# 1. Hermitian local fields: a conserved charge without a charged local field.
# Basis (a, a-dagger) of one species of charge q. ad_Q is diagonal.
q = symbols('q', nonzero=True)
W = symbols('W', positive=True)            # Delta+ at spacelike separation, mass m
adQ = diag(-q, q)
comm = Matrix([[0, W], [-W, 0]])           # [e_i(x), e_j(y)] outside the cone
dag = Matrix([[0, 1], [1, 0]])


def bracket(u, v):
    return expand((u.T*comm*v)[0])


real = Matrix([1, 1])                      # a + a-dagger
ann = Matrix([1, 0])                       # a alone
assert bracket(real, dag*real) == 0        # local
assert Matrix.hstack(adQ*real, real).rank() == 2   # but carries no definite charge
assert Matrix.hstack(adQ*ann, ann).rank() == 1     # charged field ...
assert bracket(ann, dag*ann) == W != 0             # ... is not local

# 2. A Lorentz-invariant coupling g(x) that is not even under x -> -x.
ch, sh = Rational(5, 3), Rational(4, 3)    # boost, beta = 4/5
L = Matrix([[ch, sh], [sh, ch]])


def g(x):
    t, z = x
    return Heaviside(t)*Heaviside(t*t - z*z)


for x in (Matrix([2, 1]), Matrix([-2, 1]), Matrix([1, 2]), Matrix([3, -1])):
    assert g(L*x) == g(x)
assert g(Matrix([2, 1])) == 1 and g(Matrix([-2, -1])) == 0

# 3. Bilinears, redone in the Weyl basis.
s0, Z = eye(2), zeros(2)
pauli = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1))
g0 = Matrix(BlockMatrix([[Z, s0], [s0, Z]]))
gam = [g0] + [Matrix(BlockMatrix([[Z, p], [-p, Z]])) for p in pauli]
g5 = I*gam[0]*gam[1]*gam[2]*gam[3]
assert g5 == diag(-1, -1, 1, 1)
table = [(eye(4), 0), (I*g5, 0)] + [(x, 1) for x in gam] + [(x*g5, 1) for x in gam]
table += [(I/2*(gam[a]*gam[b]-gam[b]*gam[a]), 2) for a in range(4) for b in range(a+1, 4)]
# M = gamma5 is basis independent here because gamma5 is real in both bases
for G, n in table:
    H = g0*G
    assert -g5.T*H*g5.conjugate() == (-1)**n*H
# Commuting spinors: no linear M works, since M^T M* = (M^dagger M)^T is positive
m = Matrix(2, 2, symbols('m0:4'))
tr = expand((m.T*m.conjugate()).trace())
assert expand(tr - sum(v*conjugate(v) for v in m)) == 0   # a sum of squares, never -2

# 4. Preferred-frame two-field model.
E, k2, w = symbols('E k2 w')
P = expand(((E-1)**2-k2-4)*(E**2-k2-9)-1)
P0 = P.subs(k2, 0)
assert Poly(P0, E).count_roots(0, None) == 2 and Poly(P0, E).count_roots(None, 0) == 2
# H -> H - cQ could equate the two rest-energy sets only if P0 were even about c
c = symbols('c')
odd = Poly(expand(P0.subs(E, E+c)), E)
odd3, odd1 = odd.coeff_monomial(E**3), odd.coeff_monomial(E)
assert odd3.subs(c, Rational(1, 2)) == 0 and odd1.subs(c, Rational(1, 2)) == 5
# inertial slopes are unchanged by the shift and share no value up to sign
R = resultant(P0, (w*diff(P, E)+diff(P, k2)).subs(k2, 0), E)
assert Poly(gcd(R, R.subs(w, -w)), w).degree() == 0
# energy is positive
assert (diag(4, 9) + Matrix([[0, 1], [1, 0]]) - diag(1, 0)).is_positive_definite

# 5. Spin 0 without BND: existence of a partner survives, the count does not.
plus = Matrix([[1, 1]])                    # one field reaches two +q states (E>0, E<0)
minus = Matrix([[sqrt(2)]])                # one -q state
assert plus*plus.T == minus*minus.T and plus.shape[1] != minus.shape[1]

# 6. Unequal partial rates, another unitary symmetric T.
T = Matrix([[1, I], [I, 1]])/sqrt(2)
assert simplify(T.H*T - eye(2)) == zeros(2) and T.T == T
r = Matrix([2, I])
rate = lambda v: [simplify(expand(x*conjugate(x))) for x in v]
a, b = rate(T*r), rate(T*r.conjugate())
assert a != b and sum(a) == sum(b) == 5

# 7. Sign in the Cauchy-data formula: sign(E)*A(E) at E=-omega must be minus the
# antiparticle weight, so A(-omega) is plus that weight.
rp, rm, om, al, be = symbols('rp rm omega alpha beta')
sol = {al: (rp+rm)/2, be: (rp-rm)/(2*om)}
assert simplify((al+om*be).subs(sol) - rp) == 0
assert simplify((al-om*be).subs(sol) - rm) == 0

# Second round.
# 8. Spin 1/2 count: symbolic momentum and weights, Weyl basis.
p0, p1, p2, p3, rv, ra, rs, rp = symbols('p0 p1 p2 p3 rv ra rs rp')
slash = p0*gam[0] - p1*gam[1] - p2*gam[2] - p3*gam[3]
for s in (1, -1):                          # rho' = s rho
    plus = slash*(rv*eye(4) + g5*ra) + rs*eye(4) + I*g5*rp
    minus = s*(slash*(rv*eye(4) + g5*ra) - rs*eye(4) - I*g5*rp)
    assert (minus + s*g5*plus*g5).expand() == zeros(4)

# 9. Outside the cone Delta+(z) = Delta+(-z) = W: the bracket is W * sum(norm * sign),
# sign = +1 for an annihilator with e^{-ipx}, and for e^{ipx} again norm times +1.
def outside(terms):                        # (coefficient squared, commutator [o, o-dagger])
    return sum(w2*comm_ for w2, comm_ in terms)


# a, c (energy -E, negative norm): no charge -q state exists
assert outside([(1, 1), (1, -1)]) == 0
# a, c (positive norm), sqrt2 b-dagger ([b-dagger, b] = -1): two states against one
assert outside([(1, 1), (1, 1), (2, -1)]) == 0
# negative control: a, c with positive norm and nothing else is not local
assert outside([(1, 1), (1, 1)]) != 0

# 10. A Lorentz-invariant coupling to an external vector source V = (V0, 0).
# In the rest frame of the particle the split is 2 u.V = 2 gamma V0: it depends on velocity.
V0 = symbols('V0', nonzero=True)
split = [2*V0/sqrt(1 - b_**2) for b_ in (0, Rational(3, 5), Rational(4, 5))]
assert split == [2*V0, Rational(5, 2)*V0, Rational(10, 3)*V0]

print('PASS R261 review')
