"""Exact identities and negative controls for the R514 two-channel note."""
import sympy as s

b1, b2, k1, k2 = s.symbols("b1 b2 k1 k2", real=True)
den = b1**2 + b2**2
q = s.Matrix([-b2, b1]) / s.sqrt(den)
b = s.Matrix([b1, b2])
k = s.Matrix([k1, k2])
assert s.simplify((q.T * b)[0]) == 0
assert s.simplify((q.T * k)[0] - (b1*k2-b2*k1)/s.sqrt(den)) == 0
assert s.simplify(s.sqrt(q[0]**2) + s.sqrt(q[1]**2) -
                  (s.Abs(b1)+s.Abs(b2))/s.sqrt(den)) == 0
assert s.simplify(s.Abs((q.T*k)[0]) /
                  (s.Abs(q[0])+s.Abs(q[1])) -
                  s.Abs(b1*k2-b2*k1)/(s.Abs(b1)+s.Abs(b2))) == 0

# The zero / parallel branches are exact nuisance absorption witnesses.
lam, signal = s.symbols("lam signal", real=True)
assert s.simplify(k.subs({k1: lam*b1, k2: lam*b2})*signal -
                  b*lam*signal) == s.zeros(2, 1)
assert s.simplify(s.eye(2) - b*b.T/den) * b == s.zeros(2, 1)
# In the parallel branch Pk=0; check it without relying on a symbolic quotient.
P = s.eye(2) - b*b.T/den
assert all(s.simplify(v.subs({k1: lam*b1, k2: lam*b2})) == 0
           for v in P*k)

# Three-reading harmonic curvature and its phase-zero witness.
T, w, psi, U = s.symbols("T w psi U", real=True)
times = (-T, s.Integer(0), T)
samples = [U*(1+s.cos(2*(psi/2+w*t)))/2 for t in times]
dd = s.trigsimp(samples[0] - 2*samples[1] + samples[2])
assert s.trigsimp(dd + 2*U*s.cos(psi)*s.sin(w*T)**2) == 0
assert s.trigsimp(dd.subs(psi, s.pi/2)) == 0
linear_witness = [s.trigsimp(v.subs(psi, s.pi/2)) for v in samples]
assert s.trigsimp(linear_witness[0] - 2*linear_witness[1] +
                  linear_witness[2]) == 0

# Small-baseline limits of the two frozen R513 threshold factors.
z = s.symbols("z", positive=True)
three = s.sin(z)**2 / 4
four = s.sin(z)**3 / 4
assert s.limit(three/z**2, z, 0, dir="+") == s.Rational(1,4)
assert s.limit(four/z**3, z, 0, dir="+") == s.Rational(1,4)

# Direction uncertainty: nominal perpendicular projection leaves B sin(alpha)d.
alpha, B, d = s.symbols("alpha B d", real=True)
v0 = s.Matrix([1, 0])
v = s.Matrix([s.cos(alpha), s.sin(alpha)])
q0 = s.Matrix([0, 1])
assert s.trigsimp((q0.T*(B*v*d))[0] - B*d*s.sin(alpha)) == 0
print("PASS L1-L5: projection, branches, harmonic witness, limits, direction bound")
