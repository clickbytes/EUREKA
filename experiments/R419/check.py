"""R419. Dimensionless line variables with independently bounded phase readout."""
from sympy import Matrix, Rational as R, cos, diag, diff, pi, simplify, sin, sqrt, symbols, zeros

omega, gain, action, sigma, weight, f, C, A, number = symbols(
    "omega g I sigma W f C A rho", positive=True
)
theta, P, Q, momentum, dotQ = symbols("theta P Q Pi Qdot", real=True)
rate = symbols("rate", positive=True)
quadrature = sqrt(2*action/omega)*sin(theta)
conjugate = sqrt(2*action*omega)*cos(theta)
boundary = action*sin(theta)*cos(theta)
assert simplify(conjugate*diff(quadrature, theta) - action - diff(boundary, theta)) == 0
assert simplify(conjugate*diff(quadrature, action) - diff(boundary, action)) == 0
assert simplify((conjugate**2+omega**2*quadrature**2)/2 - omega*action) == 0
initial = -f*rate + dotQ**2/(2*rate)-rate*omega**2*Q**2/2
assert simplify(diff(initial, rate) + f + (dotQ**2/rate**2+omega**2*Q**2)/2) == 0
multiplier = 1+gain*P+(gain*P)**2/2
energy = omega*action*multiplier+P**2/2
assert simplify(multiplier-(1+(1+gain*P)**2)/2) == 0
drift = diff(energy, action)
write_rate = diff(energy, P)
assert drift.subs(P,0) == omega
assert write_rate.subs(P,0) == omega*gain*action
assert write_rate.subs(gain,0) == P
assert simplify(write_rate.subs(P,-omega*gain*action/(1+omega*gain**2*action))) == 0
assert simplify(write_rate/(gain*action)-drift - P/(gain*action)+omega*gain**2*P**2/2) == 0
assert simplify(energy.subs(P,-gain*omega*action) -
                (omega*action-(gain*omega*action)**2/2+(gain**2*omega*action)**2*omega*action/2)) == 0

state = {gain:1, omega:1, action:R(1,10)}
assert write_rate.subs(state).subs(P,-R(1,200)) == R(189,2000)
assert write_rate.subs(state).subs(P,R(1,200)) == R(211,2000)
allowance = 5*(R(1,20)+R(1,80000))+R(1,10)
assert allowance == R(5601,16000) and allowance < R(1,2)
assert simplify(9*pi*write_rate.subs(state).subs(P,0)) == 9*pi/10
assert 20*pi*write_rate.subs(state).subs(P,0) == 2*pi
assert 20*pi*drift.subs(state).subs(P,0) == 10*2*pi
for p, i, cycles in [(0, 1, 1), (sqrt(3)-1, 2/sqrt(3)-1, 2)]:
    preparation = {P:p, action:i, gain:1, omega:1}
    assert i > 0
    assert simplify(write_rate.subs(preparation)-1) == 0
    assert simplify(drift.subs(preparation)-cycles) == 0
    assert quadrature.subs(theta, cycles*pi) == 0

J = Matrix([[0,1],[-1,0]])
reversal = diag(-1,1)
assert reversal.T*J*reversal == -J
assert (f+energy).subs({action:0,P:0}) == f
scalar_charge = 4*C*A**3-number*(f+energy)
assert simplify(12*C*A**3 * number/(12*C*A**2) - number*A) == 0
assert diff(scalar_charge,P) == -number*write_rate
assert diff(scalar_charge,action) == -number*drift
metric = diag(-1,1)
n = Matrix([1,0])
u = Matrix([R(5,4),R(3,4)])
stress = metric*(u*u.T-n*n.T)*metric
assert (metric*stress).trace() == 0
assert stress[0,0] == R(9,16)
assert metric*(n*n.T-n*n.T)*metric == zeros(2)
print("PASS R419 F01-F05: positive coupling, source weights, finite gate, branch ambiguity, reversibility")
