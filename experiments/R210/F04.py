"""E-041. Exact band pair and smooth duality including endpoints."""
import sympy as s
d = s.symbols('d',positive=True)
t,x = s.symbols('t x',real=True)
Q = s.Rational
w = 2/(3-d**2)
P = [(-d/3,3*w/4),(d,w/4),(-1,(1-w)/2),(1,(1-w)/2)]
R = [(-v,p) for v,p in P]
def moment(atoms,k):
    return sum(p*v**k for v,p in atoms)
for atoms in (P,R):
    for k,target in enumerate((1,0,Q(1,3))):
        assert s.cancel(moment(atoms,k)-target) == 0
assert s.cancel(moment(P,3)-moment(R,3)-4*w*d**3/9) == 0
assert s.limit(w/2,d,0,dir='+') == Q(1,3)
signed = [(v,p) for v,p in P]+[(v,-p) for v,p in R]
assert s.cancel(sum(p for v,p in signed if s.sympify(v).is_positive)+w/2) == 0
assert s.cancel(sum(p*(v-t)**2 for v,p in signed)) == 0
# Cubic acceptance and a signed endpoint collision, d=1.
primitive = s.integrate((x-t)**2,(t,-1,x))-s.integrate((x-t)**2,(t,x,1))
assert s.expand(6*primitive/4-x**3-3*x) == 0
assert s.cancel(sum(p*primitive.subs(x,v)*6/4 for v,p in signed)-4*w*d**3/9) == 0
assert w.subs(d,1) == 1
# d=1/2, probe speeds strictly outside local hull. Distinct cubic data.
for probe in (-Q(3,4),Q(3,4)):
    assert sum(p.subs(d,Q(1,2))*(v0-probe)*abs(v0-probe)
               for v,p in signed for v0 in [s.sympify(v).subs(d,Q(1,2))]) == 0
assert (moment(P,3)-moment(R,3)).subs(d,Q(1,2)) > 0
# A=mu^3, midpoint t=0. The coefficient from 6/4 integrated over [-1,1] is 3.
assert s.integrate(6*s.S.One/4,(t,-1,1)) == 3
k0 = s.simplify(sum(p*v*abs(v) for v,p in signed))
assert s.cancel(k0-w*d**2/3) == 0
print("PASS F04 positive mixtures, matched moments, band jump, polynomial cancellation and cubic endpoint kernels")
