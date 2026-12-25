"""R392. Test-body identities and the four-dimensional fixed vacuum counterexample."""
from sympy import Matrix, Rational, diag, diff, eye, exp, simplify, sqrt, symbols, zeros

k, x, b = symbols("k x b", real=True)
omega, mass, ds = symbols("omega mass ds", positive=True)
assert mass/omega * (omega*ds) == mass*ds
g = diag(-1, 1, 1, 1)
u = Matrix([1, b, 0, 0]) / sqrt(1-b**2)
P = g + u*u.T
assert simplify(P*g*u) == zeros(4, 1)
scale_gradient = Matrix(symbols("s0:4"))
mass_gradient = Matrix(symbols("m0:4"))
connection_change = 2*u*u.dot(scale_gradient) + g*scale_gradient
new_acceleration = (connection_change - u*u.dot(scale_gradient) - P*mass_gradient)/omega**2
assert simplify(new_acceleration + P*(mass_gradient-scale_gradient)/omega**2) == zeros(4, 1)
assert P.subs(b, 0) * Matrix([k, 0, 0, 0]) == zeros(4, 1)
assert P.subs(b, 0) * Matrix([0, k, 0, 0]) == Matrix([0, k, 0, 0])
assert P.subs(b, 0).col_join(P.subs(b, 1/sqrt(2))).rank() == 4

ratio = (1+exp(k*x))/(1+2*exp(k*x))
assert simplify((-diff(ratio, x)/ratio).subs(x, 0) - k/6) == 0
assert simplify((mass/omega)/(2*mass/omega)) == Rational(1, 2)

# d ln Omega=(k,0,0,0) is constant. Both derivatives of the connection vanish.
grad = Matrix([k, 0, 0, 0])
raised = g*grad
identity = eye(4)


def connection(a, i, j):
    return identity[a, i]*grad[j] + identity[a, j]*grad[i] - g[i, j]*raised[a]


def ricci(i, j):
    return sum(connection(a, a, d)*connection(d, i, j) -
               connection(a, j, d)*connection(d, i, a)
               for a in range(4) for d in range(4))


tensor = Matrix(4, 4, ricci)
assert tensor == diag(0, 2*k**2, 2*k**2, 2*k**2)
einstein = tensor - g*(g*tensor).trace()/2
assert einstein[0, 0] == 3*k**2
print("PASS R392 mass action, projected force, two velocities, composition and vacuum obstruction")
