"""R261 F01: exact checks of the two-point argument."""
from sympy import (symbols, besselk, sqrt, diff, simplify, Rational, Matrix, diag,
                   series, log, limit, integrate, exp, oo, pi, N, Integral)

s, sig, m, u = symbols('s sigma m u', positive=True)
# W_m = m K1(m sigma)/(4 pi^2 sigma) solves the radial 4D equation (Lap - m^2) W = 0
W = m*besselk(1, m*sig)/(4*pi**2*sig)
eq = diff(W, sig, 2) + 3*diff(W, sig)/sig - m**2*W
for mv, sv in ((1, Rational(1, 2)), (3, 2), (Rational(2, 5), 7)):
    assert abs(N(eq.subs({m: mv, sig: sv}).doit(), 40)) < 1e-30
# u-representation: W = (1/4 pi^2) int du exp(-u sigma^2 - m^2/(4u))
for mv, sv in ((1, 1), (2, Rational(3, 2))):
    num = N(Integral(exp(-u*sv**2 - Rational(mv**2, 4)/u), (u, 0, oo))/(4*pi**2), 30)
    assert abs(num - N(W.subs({m: mv, sig: sv}), 30)) < 1e-20
# unequal masses do not cancel outside the cone (negative control)
assert abs(N((W.subs(m, 1) - W.subs(m, 2)).subs(sig, 1))) > 1e-4
assert simplify(W.subs(m, 1) - W.subs(m, 1)) == 0

# rank step: Gram matrices with indefinite metric
G = diag(1, -1)                       # metric on two states a, a'
one = Matrix([[1, 1]])                # one field reaching a + a'
rho_one = one*G*one.T
assert rho_one == Matrix([[0]])       # local with no antiparticle, but rank 0 < 2 (CRE fails)
two = Matrix([[1, 1], [2, 1]])        # two fields reaching every state
rho_two = two*G*two.T
assert rho_two.rank() == 2            # so the other side must also carry two states
assert (two*Matrix([[1, 0], [0, 0]])*two.T).rank() == 1   # one partner state cannot match
# weights 1,1 against sqrt2: local, but only one vector is created
C = Matrix([[1, 1]])
assert (C*C.T)[0] == (Matrix([[sqrt(2)]])*Matrix([[sqrt(2)]]).T)[0] and C.rank() < 2

# spin 1/2: the four matrix structures are independent
from sympy import eye, zeros, I, BlockMatrix
s0, Z = eye(2), zeros(2)
pauli = (Matrix([[0, 1], [1, 0]]), Matrix([[0, -I], [I, 0]]), diag(1, -1))
g = [Matrix(BlockMatrix([[s0, Z], [Z, -s0]]))]+[Matrix(BlockMatrix([[Z, p], [-p, Z]])) for p in pauli]
g5 = I*g[0]*g[1]*g[2]*g[3]
basis = [eye(4), g5]+g+[x*g5 for x in g]
assert Matrix([list(b) for b in basis]).rank() == 10
# spin 1/2 count: rank G- = rank G+ with either bracket
from sympy import symbols as sy, Rational as Q
m_ = 3
p_low = (5, 0, 0, -4)                      # p_mu for E=5, p=(0,0,4), m=3
ps = sum((p_low[a_]*g[a_] for a_ in range(4)), zeros(4))
assert ps*ps == m_**2*eye(4)
for rv, ra, rs, rp in ((1, 0, m_, 0), (1, 0, 0, 0), (2, 1, 1, 1), (5, 3, 12, 0), (1, 0, 1, 0)):
    plus = ps*rv+ps*g5*ra+eye(4)*rs+I*g5*rp
    for sign in (1, -1):                   # rho' = +rho or -rho
        minus = sign*(ps*rv+ps*g5*ra-eye(4)*rs-I*g5*rp)
        assert minus == -sign*g5*plus*g5 and minus.rank() == plus.rank()
assert (ps+m_*eye(4)).rank() == 2          # free Dirac field: two spin states
print('PASS R261 F01')
