"""R232/F05 exact checks: event balances, boosts, separation witness, doubled system."""
import sympy as sp

t = sp.symbols('t')
m1, m2, m3, kap, K, A, B, gam, al, be = sp.symbols(
    'm1 m2 m3 kappa K A B gamma alpha beta', positive=True)

# End-point variation of a free relativistic term: dS = p dX - E dT.
v = sp.symbols('v')
L = -A*sp.sqrt(1 - K*v**2) + B
p = sp.diff(L, v)
E = p*v - L
g = 1/sp.sqrt(1 - K*v**2)
assert sp.simplify(p - A*K*g*v) == 0 and sp.simplify(E - (A*g - B)) == 0
T, X, x0 = sp.symbols('T X x0')
S = T*L.subs(v, (X - x0)/T)
ev = {v: (X - x0)/T}
assert sp.simplify(sp.diff(S, X) - p.subs(ev)) == 0
assert sp.simplify(sp.diff(S, T) + E.subs(ev)) == 0

# Boost condition T dPhi/dX + K X (dPhi/dT - dB) = c on a general cubic event term.
dB, c = sp.symbols('dB c')
mons = [T**i*X**j for i in range(4) for j in range(4 - i)]
cs = sp.symbols(f'f0:{len(mons)}')
Phi = sum(a*mn for a, mn in zip(cs, mons))
boost = T*Phi.diff(X) + K*X*(Phi.diff(T) - dB) - c
base = sp.Poly(boost, T, X).coeffs()

def solve(extra, unknowns):
    eqs = base + sp.Poly(extra, T, X).coeffs()
    return sp.solve(eqs, unknowns, dict=True)[0]

one = solve(Phi.diff(T), cs[1:] + (dB, c))          # time invariance
assert one[dB] == 0 and Phi.subs(one).diff(X) == 0
two = solve(Phi.diff(X), cs[1:] + (c,))             # space invariance
assert sp.expand(Phi.subs(two) - cs[0] - dB*T) == 0
# No translation: a function of the interval is boost invariant and breaks balance.
f = (K*X**2 - T**2)
assert sp.expand(T*f.diff(X) + K*X*f.diff(T)) == 0 and f.diff(X) != 0 and f.diff(T) != 0
# The earlier event terms break boosts (negative control), except -hT at K=0.
h = sp.symbols('h', nonzero=True)
assert sp.expand(T*(h*X).diff(X) + K*X*(h*X).diff(T)) != 0
assert sp.expand(K*X*(-h*T).diff(T)) != 0 and sp.expand(T*(-h*T).diff(X)) == 0

# Separation witness: W^{-1}(1,0,-1) and W^{-1}(0,1,-1) both move all of bodies 1 and 2.
W = sp.Matrix([[m1, kap, 0], [kap, m2, 0], [0, 0, m3]])
d31 = W.inv()*sp.Matrix([1, 0, -1])
d32 = W.inv()*sp.Matrix([0, 1, -1])
assert sp.simplify(d31[1]) != 0 and sp.simplify(d32[0]) != 0
# Quadratic additive functions conserved in both collisions: none has a quadratic part.
a = sp.symbols('a1:4')
b = sp.symbols('b1:4')
V = sp.Matrix(sp.symbols('v1:4'))
num = {m1: 2, m2: 3, m3: 5, kap: 1}
Wn = W.subs(num)
def defect(e):
    d = Wn.inv()*e
    J = -2*(e.T*V)[0]/(e.T*d)[0]
    w = V + J*d
    assert sp.expand((w.T*Wn*w)[0] - (V.T*Wn*V)[0]) == 0
    assert sp.expand(sum(Wn*w) - sum(Wn*V)) == 0
    return sum(a[i]*(w[i]**2 - V[i]**2) + b[i]*(w[i] - V[i]) for i in range(3))
eqs = []
for e in (sp.Matrix([1, 0, -1]), sp.Matrix([0, 1, -1])):
    eqs += sp.Poly(sp.expand(defect(e)), *V).coeffs()
sol = sp.solve(eqs, a + b, dict=True)[0]
assert all(sol.get(x) == 0 for x in a)
# Negative control: with two bodies and mixing, an additive energy survives.
v1, v2 = sp.symbols('v1 v2')
M1, M2 = m1 + kap, m2 + kap
kin = m1*v1**2/2 + m2*v2**2/2 + kap*v1*v2
assert sp.expand(kin - M1*v1**2/2 - M2*v2**2/2 + kap*(v1 - v2)**2/2) == 0

# Constant non-reciprocity is variational with other masses.
G = sp.symbols('G')
a1, a2 = al*G/m1, -be*G/m2
assert sp.simplify(m1/al*a1 + m2/be*a2) == 0
assert sp.simplify((m1*a1 + m2*a2).subs({al: 2, be: 1})) != 0

# Doubled damped system.
x, y = sp.Function('x')(t), sp.Function('y')(t)
Ld = x.diff(t)*y.diff(t) + gam*(x*y.diff(t) - x.diff(t)*y)/2
def el(Lag, q):
    return sp.expand((sp.diff(Lag, q.diff(t)).diff(t) - sp.diff(Lag, q)).doit())
assert sp.expand(el(Ld, y) - (x.diff(t, 2) + gam*x.diff(t))) == 0
assert sp.expand(el(Ld, x) - (y.diff(t, 2) - gam*y.diff(t))) == 0
on = {x.diff(t, 2): -gam*x.diff(t), y.diff(t, 2): gam*y.diff(t)}
assert sp.expand((x.diff(t)*y.diff(t)).diff(t).subs(on)) == 0
print('PASS R232 F05')
