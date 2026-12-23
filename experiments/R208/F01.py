"""E-028. Exact signed range recovery and nuisance counterexamples."""
import sympy as s

q,h,r,mu = s.symbols('q h r mu', positive=True)
A,B,b,d,H,C = s.symbols('A B b d H C', real=True)
# C = A exp(-mu*r) is the exponential at the first radius.
L = [C*q**j+B+b*(r+j*h) for j in range(4)]
D = [t-u-b*h for t,u in zip(L[1:],L)]
S = [t-u for t,u in zip(D[1:],D)]
assert s.expand(D[0]-C*(q-1)) == s.expand(S[0]-C*(q-1)**2) == 0
assert s.cancel(D[1]/D[0]) == s.cancel(S[1]/S[0]) == q
assert all(s.expand(x.subs(q,1)) == s.expand(x.subs(C,0)) == 0 for x in D+S)
Cfit = S[0]/(q-1)**2
bfit = (L[1]-L[0]-Cfit*(q-1))/h
assert s.cancel(bfit) == b and s.cancel(L[0]-bfit*r-Cfit) == B
assert s.cancel((H*S[1])/(H*S[0])) == q
# Three radii. The old amplitude was shifted by one radius unit.
Q = s.Rational
def samples(a,ratio,offset,slope):
    return [a*ratio**i+offset+slope*i for i in (1,2,3,4)]

base = samples(1,Q(1,2),0,0)
old = samples(Q(9,32),Q(1,3),Q(9,32),-Q(1,16))
new = samples(Q(27,32),Q(1,3),Q(9,32),-Q(1,16))
assert old[0] == Q(5,16) != base[0]
assert new[:3] == base[:3] and new[3] != base[3]
assert s.Matrix([[Q(1,2)**i,Q(1,3)**i,1,i] for i in (1,2,4,7)]).det() != 0
# Independent box extrema of individual error contrasts.
eps = s.symbols('epsilon',positive=True)
errors = [eps*(r+j*h)*(-1)**j for j in range(4)]
assert s.expand(errors[0]-errors[1]-eps*(2*r+h)) == 0
assert s.expand(errors[0]-2*errors[1]+errors[2]-4*eps*(r+h)) == 0
assert s.expand(errors[1]-errors[2]+eps*(2*r+3*h)) == 0
assert s.expand(errors[1]-2*errors[2]+errors[3]+4*eps*(r+2*h)) == 0
for n in (1,2):
    signal = mu**2*s.exp(-mu*r)*(s.exp(-mu*h)-1)**n
    assert s.limit(signal/mu**(2+n),mu,0,dir='+') == (-h)**n
physical = (A*s.exp(-mu*r)+B)/r
z = r*(-H*physical.diff(r)+d)-physical-b
assert s.simplify(z-(H*mu*A*s.exp(-mu*r)+(H-1)*physical+d*r-b)) == 0
# Unknown relative gain and readout offset, no derivative offset.
u = s.symbols('u',positive=True)
a = 1/(q*(1-q*(1+u)))
residual = -a*q**2*(1+2*u)
offset = a*q**2*u
gain = 1/(a*q*(1+u-q*(1+2*u)))
for i,target in ((1,1),(2,0)):
    y = (a*q**i+residual)/i+offset
    J = gain*(a*q**i*(1+i*u)+residual)/i**2
    assert s.cancel(y) == s.cancel(J) == target
print('PASS F01 signed differences, shifted witness correction, errors, pressure suppression, gain ambiguity')
