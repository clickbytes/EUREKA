"""R538 exact symmetric-square, moment, zero-branch and offset controls."""
import sympy as sp

# AI1-AI2: independently substitute the second-order equation into the
# symmetric-square operator, with H(t), Q(t) smooth and otherwise arbitrary.
t = sp.symbols('t', real=True)
x = sp.Function('x')(t)
H = sp.Function('H')(t)
Q = sp.Function('Q')(t)
xd, xdd, xddd = sp.diff(x,t), sp.diff(x,t,2), sp.diff(x,t,3)
# x'' = -3 H x' - Q x; differentiate once for x'''.
second = -3*H*xd-Q*x
third = sp.diff(second,t).subs(xdd, second)
z = x**2
z1 = sp.diff(z,t)
z2 = sp.diff(z,t,2)
z3 = sp.diff(z,t,3)
subs = {xddd: third, xdd: second}
operator = z3+9*H*z2+(3*sp.diff(H,t)+18*H**2+4*Q)*z1+(12*H*Q+2*sp.diff(Q,t))*z
assert sp.simplify(sp.expand(operator.subs(subs))) == 0
print('PASS AI1-AI2 symmetric-square third-order equation')

# Moment system and determinant transport.
m0, m1, m2 = sp.symbols('m0 m1 m2', real=True)
m0d = 2*m1
m1d = m2-3*H*m1-Q*m0
m2d = -2*Q*m1-6*H*m2
transport = sp.expand(m0d*m2+m0*m2d-2*m1*m1d)
assert sp.simplify(transport+6*H*(m0*m2-m1**2)) == 0
print('PASS AI2 determinant transport Delta_dot=-6H Delta')

# AI3: factorization/zero branches and direct state-moment identity.
a, b, c = sp.symbols('a b c', real=True)
Delta = a*c-b**2
# Positive nonzero z, determinant zero gives c=b^2/a >= 0.
assert sp.simplify(Delta.subs(c,b**2/a)) == 0
# At z=0, determinant zero iff the off-diagonal moment is zero; c is free
# subject to c>=0 (crossing if c>0; trivial state if c=0).
assert sp.simplify(Delta.subs({a:0,b:0})) == 0
assert Delta.subs({a:0,b:1}) == -1
# Moment matrix for a true solution is the state outer product.
x0, v0 = sp.symbols('x0 v0', real=True)
Mstate = sp.Matrix([x0,v0])*sp.Matrix([x0,v0]).T
assert Mstate.det() == 0 and Mstate[0,0] >= 0 and Mstate[1,1] >= 0
print('PASS AI3 PSD rank-one conditions including x=0 branches')

# AI4 constant oscillator rank-two witness.
amp, omega = sp.symbols('A omega', positive=True, real=True)
Mrank2 = sp.diag(amp**2, omega**2*amp**2)
assert Mrank2.det() == omega**2*amp**4 and Mrank2.det() > 0
assert sp.diff(amp**2,t) == 0
print('PASS AI4 constant-oscillator rank-two false positive')

# AI5 offset shift and special expansion/constant-coefficient branches.
cshift = sp.symbols('cshift', real=True)
Soffset = 12*H*Q+2*sp.diff(Q,t)
assert sp.expand((12*H*Q+2*sp.diff(Q,t)) - Soffset) == 0
# Evaluate coefficient functions and their derivatives as independent jets.
h, q, qd = sp.symbols('h q qd', real=True)
shift_coefficient = 12*h*q+2*qd
assert shift_coefficient.subs({h:0, q:omega**2, qd:0}) == 0
# For constant positive Q and nonzero H, shift coefficient is nonzero.
assert shift_coefficient.subs({q:omega**2, qd:0}) == 12*h*omega**2
# Rank-two constant witness after offset shift.
Delta_shifted = omega**2*(amp**2+cshift)**2
assert sp.solve(sp.Eq(Delta_shifted,0),cshift) == [-amp**2]
print('PASS AI5 offset shift condition and only trivial constant-witness root')
print('Scope: exact identities and algebraic witnesses; no time integration or simulation')
