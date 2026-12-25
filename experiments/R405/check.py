"""R405 exact local controls. Distribution identities are proved against tests in the note."""
from sympy import Matrix, Rational, cos, diag, diff, exp, simplify, sin, sqrt, symbols, zeros

omega, H, length = symbols("Omega H ds", positive=True)
assert H/omega*(omega*length) == H*length
metric = diag(-1, 1, 1, 1)
Xgrad = Matrix(symbols("p0:4"))
test = Matrix(symbols("d0:4"))
variation = symbols("epsilon", real=True)
gradient = Xgrad + variation*test
X = -gradient.dot(metric*gradient)
initial = X.subs(variation, 0)
assert simplify(diff(X**2, variation).subs(variation, 0) +
                4*initial*Xgrad.dot(metric*test)) == 0
assert simplify(diff(sqrt(X), variation).subs(variation, 0) +
                Xgrad.dot(metric*test)/sqrt(initial)) == 0
assert simplify(-Xgrad.dot(metric*Xgrad)/sqrt(initial) - sqrt(initial)) == 0

beta, t, x, alpha = symbols("beta t x alpha", real=True)
k, density, amplitude, weight = symbols("k rho amplitude f", positive=True)
gamma = 1/sqrt(1-beta**2)
u = gamma*Matrix([1, beta, 0, 0])
n = Matrix([1, 0, 0, 0])
w = n-gamma*u
assert simplify(w.dot(metric*u)) == 0
assert simplify(w.dot(metric*w) - (gamma**2-1)) == 0
rho = density*(1+amplitude*sin(k*(x-beta*t)))
assert simplify(gamma*(diff(rho, t)+beta*diff(rho, x))) == 0
source = weight*diff(rho, t)
assert simplify(source + weight*beta*k*density*amplitude*cos(k*(x-beta*t))) == 0
assert source.subs(beta, 0) == source.subs(amplitude, 0) == 0

# For phi=Ht, n=(1,0,0,0), a variable coefficient cancels its direct source.
factor = exp(alpha*H*t)
assert simplify(diff(factor*rho, t)-alpha*factor*H*rho-factor*diff(rho, t)) == 0
projected = (metric + u*u.T)*Matrix([H, 0, 0, 0])
assert projected.subs(beta, 0) == zeros(4, 1)
assert projected.subs(beta, Rational(3, 5))[1] == 15*H/16
print("PASS R405 functional derivatives, transverse term, stream current and composition")
