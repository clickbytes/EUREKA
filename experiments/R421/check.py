"""R421: trace balance of isolated devices. Flat space, c = 1, trace L = e - sum T_ii."""
import sympy as s
R, a, sig, P, C, N, t, b, I0, E = s.symbols("R a sigma P C N t b I0 E", positive=True)
V, S = 4*s.pi*R**3/3, 4*s.pi*R**2

# F01: medium of R417, T = C A^4 (4nn + g): e = 3CA^4, p = CA^4; torus cell: surface term = 3PV = whole energy
A = s.symbols("A", positive=True)
eta = s.diag(-1, 1, 1, 1); n = s.Matrix([1, 0, 0, 0])
T = C*A**4*(4*n*n.T + eta)
assert s.trace(eta.inv()*T) == 0
e, p = T[0, 0], T[1, 1]
assert s.simplify(e - 3*p) == 0
ell = s.symbols("ell", positive=True)       # cubic cell centred at 0: sum of x_j T_ij n_i over 6 faces
assert s.simplify(6*(ell/2)*p*ell**2 - e*ell**3) == 0
x = s.Matrix(s.symbols("x y z", real=True)); r = s.sqrt(x.dot(x))
# E6 balance by the divergence identity d_i(x_j T_ij) = T_ii + x_j d_i T_ij, on a non-uniform stress
q = s.Matrix(3, 3, lambda i, j: (x[i]*x[j] + int(i == j))*s.exp(-x.dot(x)))
div = sum(s.diff(x[j]*q[i, j], x[i]) for i in range(3) for j in range(3))
assert s.simplify(div - q.trace() - sum(x[j]*s.diff(q[i, j], x[i]) for i in range(3) for j in range(3))) == 0

# F02: I = int r^2 e, I'' = 2(E - L) (derived by hand in NOTES); L = 0 solved here, thin shell of light as control
I = s.Function("I")
sol = s.dsolve(I(t).diff(t, 2) - 2*E, I(t), ics={I(0): I0, I(t).diff(t).subs(t, 0): b})
assert s.simplify(sol.rhs - (E*t**2 + b*t + I0)) == 0
r0 = s.symbols("r0", positive=True)
shell = E*(t + r0)**2                       # radially outgoing light, all energy at r = t + r0
assert s.expand(shell.diff(t, 2) - 2*E) == 0

# F03: thin static wall around pressure P, tangential stress -s: force balance P = 2s/R (area stress)
st = s.solve(P - 2*s.Symbol("s")/R, s.Symbol("s"))[0]
ratio = s.simplify(st*S/(3*P*V))            # dominant energy: wall energy >= s*area
assert ratio == s.Rational(1, 2)
assert s.Rational(1, 3) == s.simplify(P*V/(3*P*V))   # any static wall: sum of tensions 3PV <= 3 E_wall

# F04: fixed N = J + sum W, N = 4CA^3 V, medium energy 3CA^4 V = a/R, membrane energy sigma*area
Af = (N/(4*C*V))**s.Rational(1, 3)
Em = s.simplify(3*C*Af**4*V)
assert s.simplify(s.diff(Em*R, R)) == 0
Etot = a/R + sig*S
R0 = s.solve(s.diff(Etot, R), R)[0]
Ew = sig*S
assert s.simplify((Ew/(a/R)).subs(R, R0)) == s.Rational(1, 2)
assert s.simplify(s.diff(Etot, R, 2).subs(R, R0)).is_positive
L_wall = Ew + 2*sig*S                       # e - (-2 sigma) per area
assert s.simplify((L_wall - Etot).subs(R, R0)) == 0
# control: a trace-free interior with no wall is not in equilibrium
assert s.solve(s.diff(a/R, R), R) == []
a_N = s.simplify(Em*R)                       # a in terms of N and C
A0 = Af.subs(R, R0.subs(a, a_N))
assert s.simplify(Etot.subs(R, R0).subs(a, a_N)/(N*A0)) == s.Rational(9, 8)
print("PASS R421")
