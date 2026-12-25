"""Exact detector rank, null directions, inverse and boundary controls."""
import sympy as sp

energy = sp.ones(1, 6)
flux = sp.kronecker_product(sp.eye(3), sp.Matrix([[1, -1]]))
normal = sp.kronecker_product(sp.eye(3), sp.Matrix([[1, 1]]))
record = energy.col_join(flux)
pairs = normal.T
kernel = pairs[:, :2] - pairs[:, 2]*sp.ones(1, 2)
assert record.rank() == 4 and kernel.rank() == 2
assert record*kernel == sp.zeros(4, 2)
assert record*pairs[:, 0] == record*pairs[:, 1]
limited = record.col_join(normal[:1, :])
assert limited.rank() == 5
assert limited*pairs[:, 1] == limited*pairs[:, 2]
full = record.col_join(normal[:2, :])
assert full.rank() == 6
beam = sp.Matrix([3, 1, 2, 2, 0, 1])
assert full*beam == sp.Matrix([9, 2, 0, -1, 4, 4])
e, j1, j2, j3, p1, p2 = sp.symbols("e j1 j2 j3 p1 p2")
target = sp.Matrix([e, j1, j2, j3, p1, p2])
sums = (p1, p2, e-p1-p2)
channels = sp.Matrix([(s + sign*j)/2 for s, j in zip(sums, (j1, j2, j3))
                      for sign in (1, -1)])
assert (full*channels - target).applyfunc(sp.expand) == sp.zeros(6, 1)
for case in (sp.zeros(6, 1), sp.eye(6)[:, 1], beam):
    value, *components = record*case
    remainder = value - sum(abs(i) for i in components)
    assert remainder == 2*sum(min(case[2*i], case[2*i+1]) for i in range(3))
print("R366 kernel, dropped pressure, positive witness, inverse and boundary PASS")
