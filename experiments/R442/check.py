"""R442: independent recomputation of the key numbers of R437 and the held page. Standard library only."""
import math
N=10; rho=2.1; rm=0.9
H0=70e3/3.0857e22*3.156e7
NS=1400; N0=math.log(1e-3)
tb=1.76e9*H0
def run(r,psi,L):
    A=r*rho/N; h=-N0/NS
    def f(n,th,v):
        H=math.sqrt(max((rm*math.exp(-3*n)+v*v/2+L+A*math.cos(N*th))/3,1e-3))
        return v/H, -3*v+N*A*math.sin(N*th)/H, 1/H
    th,v,t=psi/N,0.0,2/3*1e-3**1.5/math.sqrt(rm/3)
    out=[(N0,th,v,t)]
    n=N0
    for i in range(NS):
        a=f(n,th,v); b=f(n+h/2,th+h/2*a[0],v+h/2*a[1]); c=f(n+h/2,th+h/2*b[0],v+h/2*b[1]); d=f(n+h,th+h*c[0],v+h*c[1])
        th+=h*(a[0]+2*b[0]+2*c[0]+d[0])/6; v+=h*(a[1]+2*b[1]+2*c[1]+d[1])/6; t+=h*(a[2]+2*b[2]+2*c[2]+d[2])/6; n+=h
        out.append((n,th,v,t))
    return out
def solve(r,psi):
    L=rho-r*rho/N*math.cos(psi)
    for i in range(8):
        o=run(r,psi,L); n,th,v,t=o[-1]
        d=rho-(v*v/2+L+r*rho/N*math.cos(N*th)); L+=d
        if abs(d)<1e-7: break
    return o
def interp(o,key,val,col):
    for p,q in zip(o,o[1:]):
        if q[key]>=val:
            w=(val-p[key])/(q[key]-p[key]); return p[col]+w*(q[col]-p[col])
    return o[-1][col]
def info(r,psi):
    o=solve(r,psi); n,th,v,t=o[-1]
    th1=interp(o,3,t-tb,1)
    vs=[p[2] for p in o if p[3]>=t-tb]
    return th,v,th1,interp(o,0,-math.log(1.89),1),min(vs)<0<max(vs)

# clock limit (2 sigma) and Oklo per year
clock = (3.1 + 2*3.4)*1e-17/0.954
oklo = 4e-9/1.8e9
print("clock %.3e  oklo/yr %.3e  ratio %.1f" % (clock, oklo, clock/oklo))
assert abs(clock-1.04e-16) < 1e-18

# free-fall ceiling: |d| = sqrt2 M dln v/dphi = delta sin(theta)/sqrt2
d426 = 3.1e-6/math.sqrt(2)
ds = 3.5e-6*math.sqrt(2)
assert abs(d426-2.2e-6) < 2e-8 and abs(ds-4.93e-6) < 2e-8
coef = 7/9*ds/2*math.sqrt(2.1)*H0
print("delta sin ceiling %.3e  drift coefficient %.3e" % (ds, coef))
assert abs(coef-1.99e-16) < 2e-18
# 1+w0 needed for 1e-17: at the ceiling, and with the best allowed vacuum (about 0.6 of it)
print("1+w0 for 1e-17: %.4f ceiling, %.4f at 0.6 of ceiling" % ((1e-17/coef)**2, (1e-17/(0.6*coef))**2))

# MICROSCOPE Ti/Pt with Damour-Donoghue charges, independent of R348
def Q(A, Z):
    return (0.093-0.036/A**(1/3)-0.020*(A-2*Z)**2/A**2-1.4e-4*Z*(Z-1)/A**(4/3)
            + 0.0017*(A-2*Z)/A + 5.5e-4*Z/A)
dQ = Q(47.9, 22)-Q(195.1, 78)
for K in (0.26, 0.33):
    dmax = math.sqrt(7.0e-15/(K*7/9*abs(dQ)))
    print("K=%.2f  |d| < %.2e (2 sigma)  drift coefficient %.2e" % (K, dmax, coef*dmax/3.5e-6))
    assert 3.0e-6 < dmax < 3.6e-6
    print("      universal alpha^2 = %.1e (Cassini allows about 1e-5)" % (K*dmax)**2)

# gravity thresholds and epsilon
M, rho_eV, mH = 2.435e27, 2.8e-11, 125e9/math.sqrt(2)
eps = math.sqrt(8.9e-6)*mH
S1, SN = math.log(M*M/eps**2), math.log(M**4/rho_eV)
print("eps %.0f MeV  S1 %.1f  SN %.1f" % (eps/1e6, S1, SN))
assert abs(eps-264e6) < 2e6 and abs(S1-87) < 1 and abs(SN-277) < 1.5

# Oklo cap without a turn: x/|u(0.14)| times 4e-9 (delta drops out); vacuum k=2
caps = []
for r in (0.1, 0.3, 1, 3):
    for psi in (1e-3, 0.3, 1.0, 1.5):
        th, v, th1, th89, turn = info(r, psi)
        if not turn:
            o = 4*math.pi/N
            caps.append(abs(math.sin(th+o)*v)*H0*4e-9/abs(math.cos(th1+o)-math.cos(th+o)))
print("non-turning cap %.1e to %.1e per year; clock/cap %.0f at the largest" % (min(caps), max(caps), clock/max(caps)))
assert max(caps) < 4e-18
print("thorium: %.1e per year (K=1.19e4)" % (1.19e4*4e-18))

# r = 1 (N A = rho_DE, the page's own set-up): no turn before today
assert not any(info(1, p)[4] for p in (1e-3, 0.1, 0.5, 1, 2, 3))
print("r=1: no turn, so no route above the cap")

# tuned turns: window width in psi = N theta, best vacuum allowed by free fall
def turnpoint(r, lo, hi, k):
    o = 2*math.pi*k/N
    F = lambda i: math.cos(i[2]+o)-math.cos(i[0]+o)
    flo = F(info(r, lo))
    for _ in range(16):
        m = (lo+hi)/2
        if F(info(r, m))*flo > 0: lo = m
        else: hi = m
    i, j = info(r, lo), info(r, lo+1e-5)
    dlt = 8.8e-6*r**0.1
    s = abs(math.sin(i[0]+o))
    assert i[4] and dlt*s <= ds*1.001
    width = 8e-9/(7/9*dlt/2*abs(F(j)-F(i))/1e-5)
    x, w1 = 7/9*dlt/2*s*abs(i[1])*H0, i[1]**2/2.1
    print("r=%g psi_i=%.4f delta=%.2e  x=%.1e  1+w0=%.2f  width in N theta %.4f (theta %.5f)" % (r, lo, dlt, x, w1, width, width/N))
    return x, width
x3, w3 = turnpoint(3, 0.22, 0.27, 0)
x10, w10 = turnpoint(10, 0.045, 0.06, 4)
assert 0.012 < w3 < 0.016 and 7e-17 < x10 < 9e-17 and w10 < 0.003
print("PASS R442")
