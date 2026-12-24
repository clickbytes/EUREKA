"""R249 F02 exact checks: commensurability, interaction rank, embedding."""
import sympy as sp

s2 = sp.sqrt(2)
assert s2.is_rational is False
# Commensurate charges: a common period of all phases exists.
q = [sp.Rational(2, 3), sp.Rational(-1, 3), -1]
q0 = sp.Rational(1, 3)
assert all(sp.exp(2 * sp.pi * sp.I * qa / q0) == 1 for qa in q)
# Charges 1 and sqrt2: theta = 2 pi n returns field 1; field 2 would need n*sqrt2 integer.
assert all((n * s2).is_integer is False for n in range(1, 40))

# Rank route: a vertex phi1^2 phi2* fixes q2 = 2 q1.
assert sp.Matrix([[2, -1]]).nullspace() == [sp.Matrix([sp.Rational(1, 2), 1])]
# Negative control: no vertex, two free charges.
assert len(sp.zeros(1, 2).nullspace()) == 2
# Standard Model Yukawas, one generation: order (q,u,d,l,e,h) of left-handed fields.
Y = sp.Matrix([[1, 1, 0, 0, 0, 1], [1, 0, 1, 0, 0, -1], [0, 0, 0, 1, 1, -1]])
ker = Y.nullspace()
assert len(ker) == 3 and all(v_i.is_rational for v in ker for v_i in v)
hyper = sp.Matrix([sp.Rational(1, 6), -sp.Rational(2, 3), sp.Rational(1, 3), -sp.Rational(1, 2), 1,
                   sp.Rational(1, 2)])
baryon = sp.Matrix([1, -1, -1, 0, 0, 0])
lepton = sp.Matrix([0, 0, 0, 1, -1, 0])
for v in (hyper, baryon, lepton):
    assert Y * v == sp.zeros(3, 1)
assert sp.Matrix.hstack(hyper, baryon, lepton).rank() == 3

# Embedding: a traceless irrational generator exists in su(3) ...
T = sp.diag(1, s2, -1 - s2)
assert T.trace() == 0 and (T[1, 1] / T[0, 0]).is_rational is False
# ... and the adjoint vacuum diag(1,2,-3) is stabilised by the whole diagonal torus (two U(1)s).
V = sp.diag(1, 2, -3)
assert T * V - V * T == sp.zeros(3)
assert sp.Matrix.hstack(sp.Matrix([1, -1, 0]), sp.Matrix([0, 1, -1])).rank() == 2
# Vacuum diag(1,1,-2) plus a triplet (1,0,0) leaves only diag(0,1,-1): integer ratios.
cons = sp.Matrix([[1, 0, 0], [1, 1, 1]])     # Q (1,0,0)^T = 0 on diagonal Q, traceless
assert cons.nullspace() == [sp.Matrix([0, -1, 1])]
print("F02 ok")
