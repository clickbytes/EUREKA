"""R291 independent review checks. Exact only. Imports no author code and reads no register."""
from sympy import (Matrix, I, sqrt, Rational as Q, symbols, eye, zeros, cos, sin, pi,
                   simplify, expand, radsimp)
from sympy import kronecker_product as T


def col(*x):
    return Matrix(x)


def zero(M):
    return all(simplify(expand(x)) == 0 for x in M)


def P(s):
    return s * s.H


e0, e1 = col(1, 0), col(0, 1)
pl, mi = col(1, 1) / sqrt(2), col(1, -1) / sqrt(2)

# 1. Route 1a with device states: the (e0, e1) component kills the third copy.
x = symbols('x0:4')          # mu_a, mu_b in a two-state device
y = symbols('y0:2')          # mu for a+b
lhs = T(e0, e0, col(x[0], x[1])) + T(e1, e1, col(x[2], x[3]))
rhs = T(e0 + e1, e0 + e1, col(*y))
assert lhs[2:4, :] == zeros(2, 1) and rhs[2:4, :] == col(*y)

# 2. Nonlinear two-state flow, rebuilt from the text.
a0 = T(e0, e0)
v = T(pl, e0)
w = (T(e0, e1) + T(e1, e1)) / sqrt(2)
K = (I * (w * v.H - v * w.H)).applyfunc(simplify)
Pr = (K * K).applyfunc(simplify)
assert K.H == K and zero(Pr * Pr - Pr) and zero(K * Pr - K)
s = symbols('s', real=True)
U = eye(4) + (cos(s) - 1) * Pr - I * sin(s) * K
assert zero(U.diff(s) + I * K * U)          # solves the linear ODE with K
assert zero(U.H * U - eye(4))               # keeps every norm
assert zero(U.H * Pr * U - Pr)              # <K^2> conserved: nonlinear flow is a group
for start, goal, g in ((a0, a0, Q(1, 2)), (v, T(pl, pl), 1)):
    assert simplify((start.H * Pr * start)[0]) == g
    assert zero(U.subs(s, (2 * g - 1) * pi / 4) * start - goal)

# 3. Route 2, also for a copier that succeeds with input-dependent chance p.
p0, p1, pp, pm = symbols('p0 p1 pp pm', nonnegative=True)
diff = p0 * P(T(e0, e0)) + p1 * P(T(e1, e1)) - pp * P(T(pl, pl)) - pm * P(T(mi, mi))
assert simplify(diff[0, 3] + (pp + pm) / 4) == 0     # zero only if pp = pm = 0

# 4. NOS + CDV with a CLASSICAL register, device reading the reduced state.
#    "Register not read" gives F(rho_B) = rho_B x rho_B, "register read" gives the
#    average of F over members. They differ, so NOS fails without entanglement.
F = lambda r: T(r, r)
for pair in ((e0, e1), (pl, mi)):
    read = (F(P(pair[0])) + F(P(pair[1]))) / 2
    assert not zero(read - F(eye(2) / 2))

# 5. rho -> rho x rho with an explicit joint rule (product of the two marginals).
phi = (T(e0, e0) + T(e1, e1)) / sqrt(2)
joint = []
for basis in ((e0, e1), (pl, mi)):
    tot_bob, tot_alice = zeros(4), []
    rhoB = zeros(2)
    for a in basis:
        cond = T(a.H, eye(2)) * phi
        rhoB += cond * cond.H
    for a in basis:
        q = simplify((( T(a.H, eye(2)) * phi).H * (T(a.H, eye(2)) * phi))[0])
        tot_alice.append(q)
        tot_bob += q * F(rhoB)
    joint.append((tot_alice, tot_bob))
assert joint[0][0] == joint[1][0] == [Q(1, 2), Q(1, 2)]
assert zero(joint[0][1] - joint[1][1])

# 6. Route 1a alone (no NRM) does NOT imply DST: a linear copier of |0>, |+>
#    lowers the overlap of its successful outputs from 1/sqrt2 to 1/2.
inp = Matrix.hstack(T(e0, e0), T(pl, e0))
out = Matrix.hstack(T(e0, e0), T(pl, pl))
L = out * (inp.H * inp).inv() * inp.H
assert zero(L * inp - out)
assert simplify((inp[:, 0].H * inp[:, 1])[0]) == 1 / sqrt(2)
assert simplify((out[:, 0].H * out[:, 1])[0]) == Q(1, 2)

# 7. Universal qubit bound.
X = Matrix([[0, 1], [1, 0]])
Y = Matrix([[0, -I], [I, 0]])
Z = Matrix([[1, 0], [0, -1]])
# R = average over the six Pauli eigenstates (a 2-design) of tau^T x copy projector.
R = zeros(8)
for S in (X, Y, Z):
    for sg in (1, -1):
        t = (eye(2) + sg * S) / 2
        R += T(t.T, (T(t, eye(2)) + T(eye(2), t)) / 2)
R /= 6
assert max(R.eigenvals()) == Q(5, 12)        # 2 * lambda_max = 5/6
# general d: ||Phi01 + Phi02|| = d + 1 follows from the Gram matrix of the 2d vectors.
for d in (2, 3, 4):
    I_ = eye(d)
    vs = [sum((T(I_[:, i], I_[:, i], I_[:, k]) for i in range(d)), zeros(d**3, 1)) for k in range(d)]
    ws = [sum((T(I_[:, i], I_[:, k], I_[:, i]) for i in range(d)), zeros(d**3, 1)) for k in range(d)]
    B = Matrix.hstack(*vs, *ws)
    G = B.T * B
    assert G == Matrix.vstack(Matrix.hstack(d * I_, I_), Matrix.hstack(I_, d * I_))
    assert max(G.eigenvals()) == d + 1


# 8. The three measured inputs (Bloch z, x, y) do not test the 5/6 bound.
def fidelities(V, state):
    out = V * state
    rho = out * out.H
    r1 = Matrix(2, 2, lambda i, j: rho[2*i, 2*j] + rho[2*i+1, 2*j+1])
    r2 = Matrix(2, 2, lambda i, j: rho[i, j] + rho[2+i, 2+j])
    return [radsimp(expand((state.H * r * state)[0])) for r in (r1, r2)]


# (a) one input: the basis copier is a linear isometry with fidelity 1 on vertical.
C = Matrix.hstack(T(e0, e0), T(e1, e1))
assert fidelities(C, e0) == [1, 1]
# (b) all three: latitude copier about the axis n = (1,1,1)/sqrt3, written in the
#     basis u0 (along n), u1 (against n). F does not depend on the azimuth.
axis = col(1, 1, 1) / sqrt(3)
for m in (col(0, 0, 1), col(1, 0, 0), col(0, 1, 0)):   # vertical, 45 degrees, circular
    assert m.dot(axis) == 1 / sqrt(3)
V = Matrix.hstack(T(e0, e0), (T(e0, e1) + T(e1, e0)) / sqrt(2))
assert zero(V.H * V - eye(2))
cc, ss, f = symbols('c s f', positive=True)
ph = cos(f) + I * sin(f)
state = col(sqrt(cc), sqrt(ss) * ph)
out = V * state
bra = col(sqrt(cc), sqrt(ss) * (cos(f) - I * sin(f))).T      # state dagger
rho = out * col(*[o.subs(I, -I) for o in out]).T
r1 = Matrix(2, 2, lambda i, j: rho[2*i, 2*j] + rho[2*i+1, 2*j+1])
r2 = Matrix(2, 2, lambda i, j: rho[i, j] + rho[2+i, 2+j])
c_n, s_n = (1 + 1 / sqrt(3)) / 2, (1 - 1 / sqrt(3)) / 2
target = Q(7, 12) + sqrt(3) / 12 + sqrt(2) / 6
for r in (r1, r2):
    F_lat = simplify(expand((bra * r * state)[0]))
    assert simplify(F_lat - (cc**2 + cc*ss/2 + ss**2/2 + sqrt(2)*cc*ss)) == 0
    assert radsimp(expand(F_lat.subs({cc: c_n, ss: s_n}) - target)) == 0
assert (target - Q(5, 6)).evalf() > 0
# negative control: not universal; the input opposite to n gets only 1/2.
assert simplify(r1.subs({cc: 0, ss: 1})[1, 1]) == Q(1, 2)

# Second round.
# 9. The 5/6 bound is a statement about the COMPLEX qubit. A real isometry copies
#    every real qubit state with fidelity 1/2 + sqrt2/4 > 5/6.
hi, lo, md = Q(1, 2) + sqrt(2) / 4, Q(1, 2) - sqrt(2) / 4, sqrt(2) / 4
sym = T(e0, e1) + T(e1, e0)
V0 = hi * T(T(e0, e0), e0) + md * T(sym, e1) + lo * T(T(e1, e1), e0)
V1 = hi * T(T(e1, e1), e1) + md * T(sym, e0) + lo * T(T(e0, e0), e1)
W = Matrix.hstack(V0, V1)
assert zero(W.H * W - eye(2))
th = symbols('theta', real=True)
real_state = col(cos(th), sin(th))
big = W * real_state
rho = big * big.T
two = Matrix(4, 4, lambda i, j: rho[2*i, 2*j] + rho[2*i+1, 2*j+1])
for r in (Matrix(2, 2, lambda i, j: two[2*i, 2*j] + two[2*i+1, 2*j+1]),
          Matrix(2, 2, lambda i, j: two[i, j] + two[2+i, 2+j])):
    diff_f = expand((real_state.T * r * real_state)[0] - hi)
    assert simplify(diff_f.subs(sin(th), sqrt(1 - cos(th)**2))) == 0
assert (hi - Q(5, 6)).evalf() > 0

# 10. Operations that never touch Alice (on B,R) or never touch Bob (swap R and A)
#     turn a product state of A,B,R into an entangled state of A and B.
H1 = Matrix([[1, 1], [1, -1]]) / sqrt(2)
cnot = Matrix([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
on_BR = T(eye(2), cnot * T(H1, eye(2)))                  # order A, B, R
swap_AR = zeros(8)
for a in range(2):
    for b in range(2):
        for r_ in range(2):
            swap_AR[4*r_ + 2*b + a, 4*a + 2*b + r_] = 1
out = swap_AR * on_BR * T(e0, e0, e0)
assert zero(out - (T(e0, e0, e0) + T(e1, e1, e0)) / sqrt(2))

print("R291 review PASS")
