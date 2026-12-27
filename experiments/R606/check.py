"""Fixed-aperture decision inequalities and acquisition costs."""
from fractions import Fraction as Q
import sympy as sp

a,b,z=sp.symbols('a b z', positive=True)
p=z*(1-z)
T=a+b*p
s=1-2*z
F=z*z*(1-1/T)
w=z*s*b/T
second=sp.diff(F.diff(z)/s,z)/s
assert sp.cancel(second*T*s**3/2 - (T-1+2*s*w-s*w*w))==0
labels=[Q(i,183600+i) for i in [98,100,102]]
p1,p2,p3=[q*(1-q) for q in labels]
f1,f2,f3=[q*q for q in labels]
H,J=p2-p1,p3-p2
D=H+J
for gap in [Q('.1'), Q('.01'), Q(0)]:
    lo,hi=2-gap,2+gap
    mid=hi-2*gap*H/D
    a1,a2,a3=[f*(1-1/t) for f,t in zip([f1,f2,f3],[hi,mid,lo])]
    div=((a3-a2)/J-(a2-a1)/H)/D
    W=labels[-1]*(1-2*labels[-1])*2*gap/(lo*D)
    assert (div<0)==(gap==Q('.1'))
    print("D6-01 allowed half-spread, W, second divided difference",float(gap),float(W),float(div))
    if gap==Q('.01'):
        E,A,C=Q('1e-11'),Q('1e-10'),Q('1e-5')
        cost=(lo-1-2*W-W**2)*H*J/hi
        V=(f3-f1)*(1-1/hi)+f1*(hi-lo)/lo**2
        remainder=2*f2*C/lo**2+2*A/D*(V+f2*(hi-lo)/lo**2)
        assert 2*A<min(H,J)
        maxE=(cost-remainder)/2
        print("P188 held floor, transfer, design half-width, strict E threshold",
              float(cost),float(remainder),float(E),float(maxE))
assert labels[-1]*(1-2*labels[-1])*10/Q('1.9')<Q('.003')
beta=Q(1,2*137**2)
rival=Q('1.99')
low=Q('1.9')
middle=rival+(low-rival)*H/D
def curvature(triple):
    first,center,end=[f*(1-1/u) for f,u in zip([f1,f2,f3],triple)]
    return ((end-center)/J-(center-first)/H)/D


assert curvature([rival,middle,low])<0<curvature([rival]*3)
print("D6-01 negative branch entirely below 2",float(middle),float(curvature([rival,middle,low])))
m,M=Q('1.99'),Q('2.01')
w=H/D
lam=w-2*A/D
u3=m
u1=min(M,max(m,(M-lam*m-2*C)/(1-lam)))
u2=min(M,(1-lam)*u1+lam*m+2*C)
assert max(labels[0]/labels[1],labels[1]/labels[2]) < m/M
assert (f3-f1)*(1-1/m)>f2*(M-m)/m**2
def fall(q):
    return 1-1/q


defect=(1-lam)*f1*fall(u1)+lam*f3*fall(u3)-f2*fall(u2)
assert (1-lam)*(p1+A)+lam*(p3+A)==p2-A
assert abs((1-lam)*u1+lam*u3-u2)<=2*C
assert 0 < E < maxE < defect/2
print("P188 held independent ratio corner",float(u1),float(u2),float(u3),float(defect/2))
x0=Q(1,1836)
for width in [Q('.02'),Q('1.72e-21')]:
    hh=x0*width
    contract=beta*hh**2/(2*(1+x0)*((1+x0)**2-hh**2))
    print("D5-01 midpoint aperture and gap half width at T=2 per H sum",float(width),float(contract/2))
v,t,ell=sp.symbols('v t ell', positive=True)
assert sp.simplify(sp.integrate(-v*ell*sp.sin(2*sp.pi*t),(t,0,1)))==0
print("D2-02 one exact dark endpoint")
xx= x0
delta=Q(1,50)
def base(t):
    return t/(1+t)**2
sl=base(xx)
derivative=sl*(1+xx)**3/(1-xx)
for pivot in (xx*(1-delta),xx*(1+delta)):
    amplitude=1/(1-(pivot-xx)/derivative)
    gain=amplitude*sl/base(pivot)
    assert Q('.999')<gain<Q('1.001')
    assert amplitude*pivot == derivative*(amplitude-1)+xx*amplitude
    print("D5-03 endpoint alias multiplicative electronic gain",float(gain))

def stable_support(m,M):
    """Same held optical widths, a two-sided chemistry aperture below two."""
    size=labels[-1]*(1-2*labels[-1])*(M-m)/(m*D)
    floor=(m-1-2*size-size**2)*H*J/M
    span=(f3-f1)*(1-1/m)-f2*(M-m)/m**2
    assert span>0 and max(labels[0]/labels[1],labels[1]/labels[2])<m/M
    penalty=2*f2*C/m**2+2*A/D*((f3-f1)*(1-1/M)+(f1+f2)*(M-m)/m**2)
    last=m
    first=min(M,max(m,(M-lam*last-2*C)/(1-lam)))
    mid=min(M,(1-lam)*first+lam*last+2*C)
    contact=((1-lam)*f1*fall(first)+lam*f3*fall(last)-f2*fall(mid))/2
    assert 0<first<2 and 0<last<2 and 0<mid<2
    assert 0 < E < (floor-penalty)/2 < contact
    print("P188 post-review below-two aperture floor and exact box price",float((floor-penalty)/2),float(contact))


stable_support(Q('1.975'),Q('1.995'))
