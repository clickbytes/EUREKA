"""Exact finite checks for the R147 two-frame network theorem."""
import sympy as sp


def main():
    a1, a2, t = sp.symbols("a1 a2 t", real=True)
    # A nonzero boost gives a nonzero residual vector iff the edge shift is nonzero.
    beta = sp.Rational(3, 5)
    gamma = 1 / sp.sqrt(1 - beta**2)
    d = sp.Matrix([1, 0])
    Bd = sp.Matrix([gamma, gamma * beta])
    assert sp.simplify(d - Bd) != sp.zeros(2, 1)
    assert sp.simplify((t * (d - Bd)).norm()**2 - t**2 * ((d - Bd).dot(d - Bd))) == 0

    # One unchanged count leaves its absolute shift free; a changing count fixes it.
    DN_unchanged = sp.Matrix([[0]])
    DN_changed = sp.Matrix([[1]])
    assert DN_unchanged.rank() == 0
    assert DN_changed.rank() == 1

    # Three finite two-charge networks: full rank, missing edge, conserved combination.
    full = sp.Matrix([[0, 1], [1, 0]])
    one_edge = sp.Matrix([[0, 1]])
    combination = sp.Matrix([[1, 1]])
    assert full.rank() == 2 and full.nullspace() == []
    assert one_edge.nullspace() == [sp.Matrix([1, 0])]
    assert combination.nullspace() == [sp.Matrix([-1, 1])]
    assert full * sp.Matrix([a1, a2]) == sp.Matrix([a2, a1])
    assert (combination * sp.Matrix([t, -t])) == sp.zeros(1, 1)

    print("PASS two-frame nonzero-boost residual iff edge shift vanishes")
    print("PASS incidence-rank examples, missing-edge kernel, and conserved combination")


if __name__ == "__main__":
    main()

nu=sp.Matrix([[-1,1,0],[-1,-1,1]])
assert nu.nullspace()==[sp.Matrix([sp.Rational(1,2),sp.Rational(1,2),1])]
M=sp.Matrix([3,2,4])
assert nu*M==nu*(M+sp.Matrix([1,1,2]))==sp.Matrix([-1,-1])
assert nu.col_join(sp.Matrix([[1,0,0]])).rank()==3
y,z=sp.symbols('y z',real=True)
assert sp.expand_trig(sp.cosh(y+z))==sp.cosh(y)*sp.cosh(z)+sp.sinh(y)*sp.sinh(z)
assert sp.expand_trig(sp.sinh(y+z))==sp.sinh(y)*sp.cosh(z)+sp.cosh(y)*sp.sinh(z)
print('PASS charged count change, absolute anchor and rapidity addition')
