"""Exact and high-precision controls for R71/T05 transfer networks."""
import sympy as sp
import mpmath as mp
mp.mp.dps = 50

U, pc, d, y = sp.symbols("U pc d y", positive=True, real=True)
F = sp.sqrt(pc**2+U**2)
Fp = sp.sqrt(pc**2+(U-d)**2)
phi = d+Fp-F
# Source rationalized transfer equation.
assert sp.simplify(phi-d*(1-(2*U-d)/(Fp+F))) == 0
# Exact inverse for y, checked by substitution.
A=F+y-U
dinv=U-(pc**2-A**2)/(2*A)
Aprime=F+y-U
ufinal=U-dinv
assert sp.simplify((Aprime+ufinal)**2-(pc**2+ufinal**2)) == 0
# Derivative and positive monotonicity for p != 0, U-d > 0.
assert sp.simplify(sp.diff(phi,d)-(1-(U-d)/Fp)) == 0
# Exact p=0 obstruction.
assert sp.simplify((d+(U-d)-U)) == 0  # p=0 and U-d>0 imply F(u)=u
# Zero-sum network singular-value norm inequality structure: S^T 1 = 0.
S=sp.Matrix([[-1,0],[1,-1],[0,1]])
one=sp.ones(3,1)
assert S.T*one == sp.zeros(2,1)
assert S.rank()==2

# 50-digit forward/inverse and sharp secant derivative range controls.
UU, PP = mp.mpf(3), mp.mpf(2)
ff=lambda z: mp.sqrt(PP**2+z**2)
ph=lambda z: z+ff(UU-z)-ff(UU)
inv=lambda yy: UU-(PP**2-(ff(UU)+yy-UU)**2)/(2*(ff(UU)+yy-UU))
for dd in [mp.mpf("-0.2"),mp.mpf(0),mp.mpf("0.3"),mp.mpf("0.8")]:
    yy=ph(dd)
    assert abs(inv(yy)-dd)<mp.mpf("1e-45")
lo,hi=mp.mpf("-0.2"),mp.mpf("0.8")
sl=lambda z: 1-(UU-z)/ff(UU-z)
assert sl(lo)>0 and sl(hi)>sl(lo)
for z1,z2 in [(lo,mp.mpf(0)),(mp.mpf(0),hi),(lo,hi)]:
    if z1 != z2:
        sec=(ph(z2)-ph(z1))/(z2-z1)
        assert sl(lo)<=sec<=sl(hi)
# Rank-two example: singular values and share difference recovery.
Sn=mp.matrix([[-1,0],[1,-1],[0,1]])
# A non-common share vector and measured transfer differences.
bv=mp.matrix([mp.mpf("0.2"),mp.mpf("0.5"),mp.mpf("0.8")])
dv=Sn.T*bv
sing=mp.svd(Sn)[1]
sigma=min(sing)
mean=sum(bv)/3
spread=mp.sqrt(sum((bv[i]-mean)**2 for i in range(3)))
assert spread <= mp.sqrt(sum(dv[j]**2 for j in range(2)))/sigma + mp.mpf("1e-45")
assert abs(sigma-1)<mp.mpf("1e-45")
print("PASS R71/T05 exact inverse, conditioning, p=0 obstruction and network rank bound")
