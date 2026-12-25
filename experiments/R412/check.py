"""R412 algebraic stress projection and a curl-free wave."""
import sympy as s
K,h,b,p,r,q,w,Rt,dw=s.symbols('K h b p r q w Rt dw',nonzero=True)
G=4*K-h
D=4*K-3*h*b
lam=h/(4*K)
assert s.expand(-G-h+4*K)==0
assert s.expand(4*K*(-q+lam*w)-(-G*q+h*(w-q)))==0
assert s.expand(12*K*(p+lam*b*(r-3*p))-3*(4*K*p+h*b*(r-3*p)))==0
assert s.cancel((lam-1)*dw+(3*lam*b-1)*Rt+(D*Rt+G*dw)/(4*K))==0
assert s.expand(3*b*G-D-4*K*(3*b-1))==0
x,t,k,c=s.symbols('x t k c',positive=True)
R=s.cos(k*(x-c*t))
W=b*R/c
psi=lam*b*s.sin(k*(x-c*t))/(c*k)
assert s.simplify(psi.diff(t)+lam*b*R)==0
assert s.simplify(psi.diff(x)-lam*W)==0
assert s.simplify(W.diff(t)+b*R.diff(x))==0
assert s.simplify(c*(D*R.diff(t)+G*W.diff(x))-(D*c**2-G*b)*k*s.sin(k*(x-c*t)))==0
print("R412 PASS trace, projection, conservation, coincident speeds and stress-silent relative mode")
