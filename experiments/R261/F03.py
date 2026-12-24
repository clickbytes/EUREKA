"""R261 F03: countermodels and the polynomial step."""
from sympy import (symbols, Matrix, Poly, gcd, resultant, diff, sqrt, eye, diag,
                   BlockMatrix, zeros, I, Rational)

E, q, w, k, m = symbols('E q w k m')
a, mu, M1, M2 = 1, 1, 4, 9
P = ((E-a)**2-q-M1)*(E**2-q-M2)-mu**2
assert Matrix([[M1-a*a, mu], [mu, M2]]).is_positive_definite
P0 = P.subs(q, 0)
assert Poly(gcd(P0, P0.subs(E, -E)), E).degree() == 0      # no shared rest energy
assert Poly(P, E).all_coeffs()[1] == -2*a
assert Poly(P0, E).count_roots(0, None) == 2 and Poly(P0, E).count_roots(None, 0) == 2
# inertial slopes w = dE/dq = -P_q/P_E
R = resultant(P0, (w*diff(P, E)+diff(P, q)).subs(q, 0), E)
assert Poly(R, w).degree() == 4
assert Poly(gcd(R, R.subs(w, -w)), w).degree() == 0     # no shared inertial mass
# negative control: a = 0 gives a symmetric spectrum
Q = (E**2-q-M1)*(E**2-q-M2)-mu**2
assert Q.subs(E, -E).expand() == Q.expand()
assert Poly(gcd(Q.subs(q, 0), Q.subs({q: 0, E: -E})), E).degree() == 4
# no shift H -> H - cQ makes the two rest-energy sets equal
c = symbols('c')
S = Poly(P0.subs(E, E+c).expand(), E)
assert S.coeff_monomial(E**3).subs(c, Rational(1, 2)) == 0 and S.coeff_monomial(E**3).diff(c) != 0
assert S.coeff_monomial(E).subs(c, Rational(1, 2)) == 5
# spin 0 without BND: weights 1+1 against 2 (two states against one)
assert Matrix([[1, 1]])*Matrix([1, 1]) == Matrix([[sqrt(2)**2]])
# polarizations of the two particle states are independent: (mu, -((E-a)^2-M1))
e1, e2 = symbols('e1 e2')
det = Matrix([[mu, mu], [-((e1-a)**2-M1), -((e2-a)**2-M1)]]).det()
assert det.factor() != 0 and det.subs(e1, e2).expand() == 0
# b term for one Dirac field: same set of masses, CPT pairs differ by 2b
b, mm = symbols('b m', positive=True)
sz = diag(1, -1)
beta = diag(1, 1, -1, -1)
Sig = diag(1, -1, 1, -1)
H = mm*beta+b*Sig
up_particle, down_particle = H[0, 0], H[1, 1]
# antiparticle of spin s: minus the negative-energy level with Sigma = -s
up_anti, down_anti = -H[3, 3], -H[2, 2]
assert (up_particle, down_particle) == (mm+b, mm-b)
assert (up_anti, down_anti) == (mm+b, mm-b)
assert up_particle-down_anti == 2*b
# polynomial step: alpha - omega*beta = 0 has only the zero polynomial solution
cs = symbols('c0:6')
alpha = cs[0]+cs[1]*k+cs[2]*k**2
bet = cs[3]+cs[4]*k+cs[5]*k**2
from sympy import solve
eqs = Poly((alpha**2-(k**2+4)*bet**2).expand(), k).coeffs()
sols = solve(eqs, cs, dict=True)
assert sols
for s in sols:
    assert all(s.get(c, c) == 0 for c in cs)
# negative control: at m = 0 (omega = k) the same equations have nonzero solutions
eqs0 = Poly((alpha**2-k**2*bet**2).expand(), k).coeffs()
assert any(any(s.get(x, x) != 0 for x in cs) for s in solve(eqs0, cs, dict=True))
print('PASS R261 F03')
