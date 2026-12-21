"""Finite energy transfers in the same inertial lab. Energy inputs in J."""
import sympy as sp

q, M, U, k = sp.symbols("q M U k", positive=True)
H = lambda rest, m, pc: rest-m+sp.sqrt(m*m+pc*pc)
assert sp.simplify(U*(1+(sp.sqrt(1+(k*q/U)**2)-1)/k)-H(U,U/k,q)) == 0
assert sp.diff(H(U,M,q), q, 2).subs(q, 0) == 1/M
print("PASS homogeneous identity and inertial curvature")

r = sp.Rational
slopes = (r(5, 4), r(1), r(4, 5))
for pc in (0, 3, 100):
    changes = []
    for lam in slopes:
        m1 = 10+4*lam
        delta = H(12,m1,pc)-H(8,10,pc)
        stable = 4*(1-lam)+4*lam*(m1+10)/(sp.sqrt(m1*m1+pc*pc)+sp.sqrt(100+pc*pc))
        assert sp.simplify(delta-stable) == 0
        changes.append(delta)
    if pc:
        assert changes[0] < changes[1] < changes[2]
    else:
        assert changes == [4, 4, 4]
    if pc == 100:
        assert changes[0] < 0 < changes[1]
    print("pc", pc, "fixed-p gaps J", *(float(x) for x in changes))

for beta in (r(3,5), r(99,100)):
    gamma = 1/sp.sqrt(1-beta**2)
    for lam in slopes:
        q0 = gamma*beta*10
        q1 = gamma*beta*(10+4*lam)
        gain = H(12,10+4*lam,q1)-H(8,10,q0)
        assert sp.simplify(gain-4*(1+(gamma-1)*lam)) == 0
        assert sp.simplify(gain-beta*(q1-q0)-4*(1+(1/gamma-1)*lam)) == 0
        possible = bool(gain >= q1-q0)
        assert possible == (beta == r(3,5) or lam <= 1)
        assert sp.simplify((q1-q0)/(gamma*beta)-4*lam) == 0
        print("beta", beta, "lambda", lam, "future-causal transfer", possible)

intervals = [(l*r(39,10)-r(1,10), l*r(41,10)+r(1,10)) for l in slopes]
assert all(intervals[i][0] > intervals[i+1][1] for i in range(2))
print("PASS separated X intervals in J", intervals)
