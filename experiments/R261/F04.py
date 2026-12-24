"""R261 F04: rates, resolvent identity, uniform field."""
from sympy import Matrix, Rational, I, eye, symbols, simplify

T = Matrix([[3, 4*I], [4*I, 3]])/5
assert T.H*T == eye(2) and T.T == T
def rates(r):
    A, Ab = T*r, T*r.conjugate()
    return [simplify(abs(x)**2) for x in A], [simplify(abs(x)**2) for x in Ab]
a, ab = rates(Matrix([1, I]))
assert a == [Rational(1, 25), Rational(49, 25)] and ab == [Rational(49, 25), Rational(1, 25)]
assert sum(a) == sum(ab) == 2
a, ab = rates(Matrix([1, 2]))          # negative control: real couplings
assert a == ab

# resolvent: U K commutes with H Hermitian (K = complex conjugation, U swaps pairs)
U = Matrix([[0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0], [0, 1, 0, 0]])
h = Matrix([[1, 2+I], [2-I, 3]])       # block for X
c = Matrix([[1, I], [I, 2]])           # coupling to the conjugate block, symmetric
H = Matrix.vstack(Matrix.hstack(h, c), Matrix.hstack(c.H, h.conjugate()))
assert H.H == H and U*H.conjugate()*U.H == H
z = Rational(7, 3)+2*I
G = (z*eye(4)-H).inv()
assert simplify(G[0, 0]-G[2, 2]) == 0 and simplify(G[1, 1]-G[3, 3]) == 0
assert simplify(G[0, 2]-G[2, 0]) != 0 or simplify(G[0, 1]-G[2, 3]) != 0   # not everything is equal
H2 = H + Matrix.diag(1, 0, 0, 0)       # negative control: symmetry broken
G2 = (z*eye(4)-H2).inv()
assert simplify(G2[0, 0]-G2[2, 2]) != 0

# uniform field: A = B x r / 2 is odd, so -A(-x) = A(x)
x, y, zz, B = symbols('x y z B')
A = Matrix([-B*y/2, B*x/2, 0])
assert -A.subs({x: -x, y: -y, zz: -zz}, simultaneous=True) == A
A2 = Matrix([0, B*x**2, 0])            # negative control: non-uniform field
assert -A2.subs({x: -x}) != A2
print('PASS R261 F04')
