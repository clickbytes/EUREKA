"""Exact and high precision checks for R97/T01–T02."""
from fractions import Fraction as Q
import mpmath as mp
import sympy as sp


def main():
    mu,beta,gamma,e=sp.symbols("mu beta gamma e", real=True, positive=True)
    # Full 0-z stress block and Lorentz boost T' = Lambda T Lambda^T.
    T=e*sp.Matrix([[1,mu],[mu,mu**2]])
    Lam=gamma*sp.Matrix([[1,-beta],[-beta,1]])
    Tp=sp.simplify(Lam*T*Lam.T)
    assert sp.simplify(Tp[0,0]-gamma**2*(1-beta*mu)**2*e)==0
    assert sp.simplify(Tp[1,1]-gamma**2*(mu-beta)**2*e)==0
    assert sp.simplify(Tp[0,1]-gamma**2*(1-beta*mu)*(mu-beta)*e)==0
    # The absorber pressure is signed T'zz according to the incoming side.
    # Multiplication by sign(mu-beta) is equivalent to (mu-beta)|mu-beta|.
    assert sp.simplify((mu-beta)**2*sp.sign(mu-beta)
                       -(mu-beta)*sp.Abs(mu-beta))==0
    # beta=0 recovers the N13 target; beams at ±1.
    assert sp.simplify(((mu-beta)*sp.Abs(mu-beta)).subs(beta,0)-mu*sp.Abs(mu))==0
    assert sp.simplify(((mu-beta)*sp.Abs(mu-beta)).subs({mu:1,beta:sp.Rational(1,2)})-sp.Rational(1,4))==0
    assert sp.simplify(((mu-beta)*sp.Abs(mu-beta)).subs({mu:-1,beta:sp.Rational(1,2)})+sp.Rational(9,4))==0

    # Exact rational atomic witness and scan derivative jumps.
    atoms=[(Q(1),Q(1,3)),(Q(-1,2),Q(2,3))]
    def K_rat(bv): return sum((w*(x-bv)*abs(x-bv) for x,w in atoms),Q(0))
    def K2_left(bv): return 2*sum(w*(1 if x>=bv else -1) for x,w in atoms)
    def K2_right(bv): return 2*sum(w*(1 if x>bv else -1) for x,w in atoms)
    assert K_rat(Q(0))==Q(1,6)
    for x,w in atoms:
        assert K2_right(x)-K2_left(x)==-4*w
    assert K2_right(Q(-1))-K2_left(Q(-1))==-4*Q(0)  # no endpoint atom at -1 in this witness
    assert K2_right(Q(1))-K2_left(Q(1))==-4*Q(1,3)
    # Uniform measure formula and exact CDF curvature.
    b=sp.symbols("b", real=True)
    ku=-b-b**3/3
    assert sp.diff(ku,b)==-(1+b**2)
    assert sp.diff(ku,b,2)==-2*b

    # Independent 50-digit integration of the uniform angular measure.
    mp.mp.dps=50
    bv=mp.mpf("0.37")
    enum=mp.quad(lambda x:(x-bv)*abs(x-bv)/2,[-1,bv,1])
    eclosed=-bv-bv**3/3
    residual=abs(enum-eclosed)
    assert residual<mp.mpf("1e-48")
    # Boundary limits for mono-beams and uniform scan at beta near ±1.
    for bval in (mp.mpf("0"),mp.mpf("0.999999"),mp.mpf("-0.999999")):
        kpos=(1-bval)**2; kneg=-(1+bval)**2
        assert kpos>=0 and kneg<=0
    print("PASS Lorentz stress transform, aberration energy, and signed absorber kernel")
    print("PASS atomic K'' jumps recover weights; K(0)=1/6 for R96 witness")
    print("PASS uniform exact K/K'/K'' and beam endpoint controls")
    print("50-digit uniform angular integral residual =",mp.nstr(residual,8),
          "K(.37)=",mp.nstr(enum,20))


if __name__ == "__main__":
    main()
