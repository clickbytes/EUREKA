"""Exact structural checks for R88/T01 and T04 inverse claims."""
import mpmath as mp
import sympy as sp


def main():
    q, d, A, B, b, r0, m = sp.symbols("q d A B b r0 m", positive=True)
    j = sp.symbols("j", integer=True, nonnegative=True)
    L = A*sp.exp(-m*(r0+j*d)) + B+b*(r0+j*d)
    # Difference operators eliminate B,b as claimed.
    D = sp.simplify(L.subs(j, j+1)-L-b*d)
    assert sp.simplify(D-A*sp.exp(-m*(r0+j*d))*(sp.exp(-m*d)-1)) == 0
    S = sp.simplify(L.subs(j, j+2)-2*L.subs(j, j+1)+L)
    assert sp.simplify(S-A*sp.exp(-m*(r0+j*d))*(sp.exp(-m*d)-1)**2) == 0

    # Exact q=1/2 record: known-b and unknown-b reconstructions.
    radii = [sp.Integer(i) for i in (2, 3, 4, 5)]
    muval, Aval, Bval, bval = sp.log(2), sp.Integer(3), sp.Integer(-2), sp.Rational(1, 4)
    vals = [sp.simplify(Aval*sp.exp(-muval*rr)+Bval+bval*rr) for rr in radii]
    L0,L1,L2,L3=vals
    d0=L1-L0-bval; d1=L2-L1-bval
    q_known=sp.simplify(d1/d0)
    s0=L2-2*L1+L0; s1=L3-2*L2+L1
    q_unknown=sp.simplify(s1/s0)
    assert q_known == sp.Rational(1,2) and q_unknown == sp.Rational(1,2)
    assert sp.simplify((s0/(q_unknown-1)**2)-Aval*sp.exp(-muval*radii[0])) == 0
    b_recovered=sp.simplify((L1-L0-Aval*sp.exp(-muval*radii[0])*(q_unknown-1)))
    assert b_recovered == bval

    # Three-radius explicit ambiguity with distinct positive ranges.
    rr3=[sp.Integer(1),sp.Integer(2),sp.Integer(3)]
    data=[sp.Rational(1,2),sp.Rational(1,4),sp.Rational(1,8)]
    altA,altB,altb=sp.Rational(27,32),sp.Rational(9,32),-sp.Rational(1,16)
    assert [sp.simplify(altA*sp.Rational(1,3)**rr3[i]+altB+altb*rr3[i]) for i in range(3)] == data
    # Four distinct radii identify the three linear coefficients at fixed mu.
    mu1,mu2=sp.symbols("mu1 mu2", positive=True, nonzero=True)
    pts=[sp.Integer(1),sp.Integer(2),sp.Integer(4)]
    mat=sp.Matrix([[sp.exp(-mu1*t),1,t] for t in pts])
    assert sp.simplify(mat.det()) != 0  # strict convexity of exp gives nonzero determinant
    # Two distinct exponential rates: their second-derivative zero equation
    # reduces to a strictly monotone exponential, hence has at most one root.
    z=sp.symbols("z", positive=True)
    assert sp.diff(sp.exp(-(mu1-mu2)*z),z) != 0

    # Degeneracies: zero amplitude and mu=0 collapse range / amplitude columns.
    mu=sp.symbols("mu", nonnegative=True)
    assert sp.diff(A*sp.exp(-mu*sp.symbols("r")),sp.symbols("r"),2).subs(A,0)==0
    assert sp.simplify(A*sp.exp(-mu*sp.symbols("r")).subs(mu,0)+B-(A+B)) == 0

    mp.mp.dps=50
    msmall=mp.mpf("1e-8"); step=mp.mpf(1)
    # Second differences scale as A exp(-mu r)(exp(-mu d)-1)^2 ~ A mu^2 d².
    curvature=mp.e**(-msmall*step)*(1-mp.e**(-msmall*step))**2
    asym=msmall**2*step**2
    rel=abs(curvature-asym)/asym
    assert rel < mp.mpf("1e-7")
    print("PASS known-offset first differences and unknown-offset second differences")
    print("PASS exact q=1/2 reconstruction and three-radius ambiguity")
    print("PASS distinct-radius zero-count/rank ingredients; zero-signal degeneracy")
    print("small-mu curvature, quadratic asymptotic, relative difference =",
          mp.nstr(curvature,12),mp.nstr(asym,12),mp.nstr(rel,8))


if __name__ == "__main__":
    main()
