"""E-039 F01-F03. Exact reset, isolated axial and transfer controls."""
import sympy as s
U,e,L,B,h,c,E,H,l=s.symbols('U e L B h c E H l',positive=True)
K=lambda z: U+z-s.sqrt(U**2+2*U*z)
assert K(0)==0
assert s.simplify(s.diff(K(e),e,2)-U**2/(U**2+2*U*e)**s.Rational(3,2))==0
# Vertices for n=3, B=3, L=7. Last two sorted entries identify all maxima.
alloc=[(i,j,7-i-j) for i in range(4) for j in range(i,4) if j<=7-i-j<=3]
assert alloc==[(1,3,3),(2,2,3)]
assert s.simplify(2*K(3)+K(1)-sum(K(x) for x in alloc[0]))==0
u,t=s.symbols("u t",nonnegative=True)
mean=t*u+(1-t)*(-u)
assert s.expand(t*u**2+(1-t)*(-u)**2)==u**2
mass2=(U+L)**2-L**2*mean**2
assert s.expand(mass2.subs(t,1)-(U+L)**2+L**2*u**2)==0
assert mass2.subs(t,s.Rational(1,2))==(U+L)**2
assert mass2.subs({U:10,L:2,u:s.Rational(1,2),t:1})==143
assert mass2.subs({U:10,L:2,u:1,t:1})==140
half=s.Rational(1,2)
W=s.Matrix([[t,half-t],[half-t,t]])
a,b,d,f=s.symbols('a b d f')
absorbed=W.multiply_elementwise(s.Matrix([[a,b],[d,f]]))
one=s.ones(2,1)
A=(one.T*absorbed*one)[0]
G=(s.Matrix([[1,-1]])*absorbed*one)[0]
Q=(one.T*absorbed*s.Matrix([1/H,1/l]))[0]
for y,slope in [(A,a-b-d+f),(G,a-b+d-f),(Q,(a-d)/H-(b-f)/l)]:
    assert s.simplify(y.diff(t)-slope)==0
    assert s.expand(y-(1-2*t)*y.subs(t,0)-2*t*y.subs(t,half))==0
high={a:1,b:0,d:1,f:0}
pos={a:1,b:1,d:0,f:0}
assert tuple(s.simplify(y.subs(high)) for y in (A,G,Q))==(half,2*t-half,half/H)
assert A.subs(pos)==G.subs(pos)==half
assert s.simplify(Q.subs(pos)-t/H-(half-t)/l)==0
assert Q.subs(pos).subs(H,l).simplify()==half/l
print('PASS F02 convex recoil, capped allocation, axial range, unequal-energy photon conversion and selector slopes')
