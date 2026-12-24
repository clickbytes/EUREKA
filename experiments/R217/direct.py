import sympy as s
x,y=s.symbols('x y',real=True)
# At origin z=1, use three physical rows with distinct fractions.
z=s.exp(2*x-y+x*x+3*x*y+2*y*y)
lam=s.exp(x*x+y)
rows=[(3,1),(1,1),(1,3)]
ms=[lam*(a+b*z) for a,b in rows]
origin={x:0,y:0}
vec=s.Matrix([2,-1]); H=s.Matrix([[2,3],[3,4]]); Q=vec*vec.T
f=[s.Rational(b,a+b) for a,b in rows]
K=[]; G=[]
for m in ms:
 K.append(s.hessian(s.log(m),(x,y)).subs(origin).applyfunc(s.simplify))
 G.append(s.Matrix([s.diff(s.log(m),u) for u in (x,y)]).subs(origin))
U=(K[0]-K[1])/(f[0]-f[1]); V=(K[0]-K[2])/(f[0]-f[2]);
Qhat=(U-V)/(f[2]-f[1]); Hhat=U-(1-f[0]-f[1])*Qhat
assert Qhat==Q and Hhat==H
assert (G[0]-G[1])/(f[0]-f[1])==vec
print('PASS independent direct 2D mass derivatives',U,V,Qhat,Hhat)
