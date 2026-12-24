import sympy as sp
x=sp.symbols('x',real=True); s,u=sp.symbols('s u',positive=True)
def I(f): return sp.simplify(sp.integrate(sp.expand(f),(x,-sp.oo,sp.oo)))
def spreads(psi):  # real psi, zero means
    n=I(psi**2); return I(x**2*psi**2)/n, I(sp.diff(psi,x)**2)/n
g=sp.exp(-x**2/(4*s**2))
vx,vk=spreads(g); assert sp.simplify(vx*vk-sp.Rational(1,4))==0 and sp.simplify(vx-s**2)==0
# negative control: the first Hermite state does not saturate
vx1,vk1=spreads(x*g); assert sp.simplify(vx1*vk1-sp.Rational(9,4))==0 and vx1*vk1!=sp.Rational(1,4)
# integration identity 1 = -2 int x psi psi'
n=I(g**2); assert sp.simplify(-2*I(x*g*sp.diff(g,x))/n-1)==0
# SHW countermodel
vk_u=spreads(sp.exp(-x**2/(4*u**2)))[1]
assert sp.simplify(vx*vk_u-s**2/(4*u**2))==0
assert (s**2/(4*u**2)).subs({s:1,u:10})<sp.Rational(1,4)
# BOR countermodel: position density |psi|^4
r=g**4; vx4=I(x**2*r)/I(r)
assert sp.simplify(vx4-s**2/2)==0 and sp.simplify(vx4*vk-sp.Rational(1,8))==0
# WAV countermodel: |p|<=kappa*lambda, sigma<1/(2 kappa)
kappa=1; sigma=sp.Rational(1,10); assert sigma*kappa<sp.Rational(1,2)
# LNE countermodel: circle eigenstate
t=sp.symbols('t')
vt=sp.integrate(t**2,(t,-sp.pi,sp.pi))/(2*sp.pi); assert sp.simplify(vt-sp.pi**2/3)==0
m=3; psi=sp.exp(sp.I*m*t)/sp.sqrt(2*sp.pi)
assert sp.simplify(-sp.I*sp.diff(psi,t)-m*psi)==0
# floor: lambda anywhere in [1,2] keeps the product >= 1/2; lambda->0 removes the bound
assert all(sp.Rational(n,10)/2>=sp.Rational(1,2) for n in range(10,21))
assert sp.limit(1/(2*u),u,sp.oo)==0
print('PASS F01')
