"""Exact held-variable and endpoint-phase controls for R164 arm 5."""
import sympy as s

b, r, beta, Q = s.symbols('b r beta Q', real=True)
Rloc = b+(1-b)*r-b*beta**2/2
compensated = s.simplify(Rloc.subs(beta**2, 1-r**2))
assert s.factor(compensated-(r+b*(1-r)**2/2)) == 0
Yfixedv = Q*compensated
assert s.simplify(Yfixedv.subs({b:s.Rational(1,2),r:s.Rational(4,5),Q:1})-
                  s.Rational(81,100)) == 0

# Explicit same-p endpoints, c=1, Q=1, b=1/2. Choose M1=81/70,J1=0,
# B1=0; endpoint speeds beta1=4/5,r1=3/5 and beta2=3/5,r2=4/5.
M1, J1, B1 = s.Rational(81,70), s.Rational(0), s.Rational(0)
M2, J2, B2 = M1+s.Rational(1,2), J1+s.Rational(1,2), B1+s.Rational(1,2)
beta1, r1 = s.Rational(4,5), s.Rational(3,5)
beta2, r2 = s.Rational(3,5), s.Rational(4,5)
p1 = beta1*(M1/r1+J1)
p2 = beta2*(M2/r2+J2)
assert p1 == p2 == s.Rational(54,35)
assert M1/r1**3+J1 > 0 and M2/r2**3+J2 > 0
H1 = B1+M1/r1+J1*beta1**2/2
H2 = B2+M2/r2+J2*beta2**2/2
phase_gap = s.simplify(H2-H1)
assert phase_gap == s.Rational(513,700)
assert phase_gap != s.Rational(81,100)

# Along the common fixed-p path, implicit beta_x follows by differentiating
# p=beta(M/r+J), with M'=1-b and J'=b.
M, J = s.symbols('M J', positive=True)
P = beta*(M/s.sqrt(1-beta**2)+J)
P_beta = s.simplify(s.diff(P,beta).subs(s.sqrt(1-beta**2),r).subs(beta**2,1-r**2))
P_x_at_fixed_beta = beta*((1-b)/r+b)
beta_x = -P_x_at_fixed_beta/(M/r**3+J)
assert s.simplify(P_beta-(M/r**3+J)) == 0
assert s.simplify((P_beta*beta_x+P_x_at_fixed_beta)) == 0

# A distinct plane-wave phase readout along x=vT returns T(H2-H1-v(p2-p1));
# for the equal-p witness this is T*phase_gap, while the fixed-v transfer is T*Y.
assert s.simplify(phase_gap-(H2-H1-beta1*(p2-p1))) == 0
print('PASS compensated local rate, fixed-v transfer, same-p endpoint phase, and distinct readings')
