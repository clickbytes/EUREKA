"""R413: exact constant-coefficient controls. Units x⁰=ct and x in metres."""
from sympy import Function, Matrix, Rational as R, cos, diag, diff, simplify, sin, sqrt, symbols, zeros

A, C, rho, h, k, z = symbols("A C rho h k z", positive=True)
K, b, t, x, speed = symbols("K b t x speed", real=True)
G = 4*K-h
mu = 1-3*b
D = 4*K-3*h*b
assert simplify(D-G-h*mu) == 0
assert simplify(D-b*G-4*K+4*K*b+2*b*h) == 0

# Check partial derivatives directly before fixing z.
F = Function("F")
argument = rho/A**3
action = A**4*(C-F(argument))
for lhs, rhs in [
    (diff(action, A, 2), 3*A**2*(4*(C-F(argument)+argument*F(argument).diff(rho)*A**3)
                                -3*argument**2*F(argument).diff(rho, 2)*A**6)),
    (diff(action, rho, 2), -F(argument).diff(rho, 2)*A**4),
    (diff(action, A, rho), -A**3*F(argument).diff(rho)+3*argument*A**6*F(argument).diff(rho, 2)),
]:
    assert simplify(lhs-rhs) == 0

# Ordered longitudinal variables are p, q, v, r.
B = diag(3*D, 1, 1, 1)
M = Matrix([[0, G, -h*mu, 0],
            [1, 0, 0, 0],
            [-mu, 0, 0, -b],
            [0, 0, -1, 0]])
left = diag(1, G, h, h*b)
assert left*B == diag(3*D, G, h, h*b)
assert simplify(left*M-(left*M).T) == zeros(4)
assert simplify((speed*B-M).det()-(3*speed**2-1)*(D*speed**2-b*G)) == 0
P, Q, V, density = symbols("p q v r")
state = Matrix([P,Q,V,density])
assert simplify((state.T*left*M*state)[0]-2*(G*P*Q-h*(mu*P+b*density)*V)) == 0
for fourK, pressure, target in [
    (4, R(1, 2), R(3, 5)), (4, R(2, 3), 1), (4, 1, 3),
    (4, -1, -R(3, 7)), (-4, R(1, 2), R(5, 11)),
    (R(1, 2), -1, R(1, 7)), (0, R(1, 3), R(1, 3)), (0, R(1, 2), R(1, 3)),
]:
    values = {K: R(fourK, 4), b: pressure, h: 1}
    assert (b*G/D).subs(values) == target
    trial = 2-values[K]+z-1+pressure*(z-1)**2/2
    assert (1-trial+z*diff(trial,z)).subs(z,1) == values[K]
    assert diff(trial,z).subs(z,1) == 1
    assert diff(trial,z,2).subs(z,1) == pressure

assert D.subs({K:1, h:1, b:R(4,3)}) == 0
assert D.subs({K:R(1,4), h:1, b:R(1,3)}) == 0
assert G.subs({K:R(1,4), h:1}) == 0
assert (speed*B-M).subs({K:0, b:R(1,2), h:1, speed:1/sqrt(3)}).rank() == 3
assert (speed*B-M).subs({K:0, b:R(1,3), h:1, speed:1/sqrt(3)}).rank() == 2

def verify(matter, scalar, rate, gradient, velocity, contrast):
    data = Matrix([rate, gradient, velocity, contrast+3*rate])
    residual = (B*data.diff(t)-M*data.diff(x)).subs({h:1, K:scalar, b:matter})
    assert simplify(residual) == zeros(4,1)


stationary_R = cos(k*x)
verify(b, R(1,4), -b*stationary_R, -b*t*diff(stationary_R, x), 0, stationary_R)
theta = k*t/sqrt(3)
resonant_R = cos(k*x)*cos(theta)
w = sqrt(3)*b*sin(k*x)*sin(theta)
rate = -(3*b-1)*k*t*sin(theta)*cos(k*x)/(6*sqrt(3))
gradient = (3*b-1)*(sin(theta)-theta*cos(theta))*sin(k*x)/(2*sqrt(3))
verify(b, 0, rate, gradient, w-gradient, resonant_R)
assert simplify(diff(gradient, t)-diff(rate, x)) == 0

sigma = symbols("sigma", positive=True)
trial_b = 4*sigma**2/(3*(1+sigma**2))
assert simplify((b*G/D).subs({K:1,h:1,b:trial_b})-sigma**2) == 0
w_mode = cos(sigma*k*t)*sin(k*x)
R_mode = -R(3,4)*(1+sigma**2)*sin(sigma*k*t)*cos(k*x)/sigma
verify(trial_b, 1, -trial_b*R_mode/4, w_mode/4, 3*w_mode/4, R_mode)
assert simplify(R_mode.series(sigma,0,1).removeO()+R(3,4)*k*t*cos(k*x)) == 0
assert simplify(D.subs(b,0)-4*K) == 0
assert simplify(-G/(4*K)-(h/(4*K)-1)) == 0
print("PASS R413 F01-F05: Hessian, flux, principal pencil, cone, singular cases, resonance, dust")
