"""R580. Exact tilt derivatives and finite signed gain envelopes."""
from fractions import Fraction as Q
import sympy as sp

x, r = sp.symbols("x r", real=True, nonzero=True)
p = sp.symbols("p", positive=True)
f = [sp.Function(u)(x) for u in ("f", "g")]
weights = [sp.exp(r*f[0]), p*sp.exp(r*f[1])]
Z = sum(weights)
def mean(values):
    return sum(w*v for w,v in zip(weights,values))/Z

h = sp.log(Z/(1+p))/r
first, second, third = [[v.diff(x,i) for v in f] for i in range(1,4)]
D = mean(first)
assert sp.cancel(h.diff(x)-D) == 0
assert sp.cancel(h.diff(x,2)-mean(second)-r*mean([(v-D)**2 for v in first])) == 0
cov = mean([a*b for a,b in zip(first,second)])-D*mean(second)
skew = mean([(v-D)**3 for v in first])
assert sp.cancel(h.diff(x,3)-mean(third)-3*r*cov-r**2*skew) == 0
print("PASS BY1–BY2 full tilt derivatives for two positive atoms at signed r")
eps = Q(1,1000)
delta = Q(1,10000)
cost = Q(2,50)+Q(15,2)*eps+eps**2+delta+Q(3,2)*delta*(2+eps)+4*delta**2
assert cost < Q(1,20)
assert Q(21,20) < Q(47,50)*Q(9,8)
assert Q(1,10)>cost
print("PASS BY3–BY4 signed jet envelope, face signs and reserve", cost)
for gain,target in [(-1,Q(8,5)),(1,Q(5,2))]:
    assert ((1+Q(4)**gain)/2)**gain == target
assert Q(8,5)<2<Q(5,2)
assert sp.limit(sp.log((1+sp.exp(r*x))/2)/r,r,0)==x/2
print("PASS BY5 arithmetic counterexample and continuous calibrated limit")
