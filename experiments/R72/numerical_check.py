"""Regular-center constant-w TOV integration and SIRA guard control (RK4)."""
import math

Z0 = -8.0
ZEND = 4.0
EC = 1.0


def integrate(w, h):
    n = math.ceil((ZEND-Z0)/h)
    dz = (ZEND-Z0)/n
    r0 = math.exp(Z0)
    pc = w*EC
    # Regular-center expansions through the leading nonconstant pressure term.
    a = 4*math.pi*(EC+pc)*(EC/3+pc)
    y = [4*math.pi*EC*r0**3/3, pc-a*r0**2/2, 0.0, 0.0]

    def rhs(z, state):
        r = math.exp(z)
        m, p, jn, je = state
        e = p/w
        denom = r-2*m
        if denom <= 0 or p <= 0:
            raise ArithmeticError("horizon or nonpositive pressure in integration prefix")
        dp = -(e+p)*(m+4*math.pi*r**3*p)/denom
        dm = 4*math.pi*r**3*e
        q = (e/(e+p))*(m/(m+4*math.pi*r**3*p))*(1-2*m/r)
        return [dm, dp, 8*math.pi*r**4*(-dp), 8*math.pi*r**4*(-dp)*q]

    z = Z0
    for _ in range(n):
        k1 = rhs(z,y)
        y2 = [y[i]+dz*k1[i]/2 for i in range(4)]
        k2 = rhs(z+dz/2,y2)
        y3 = [y[i]+dz*k2[i]/2 for i in range(4)]
        k3 = rhs(z+dz/2,y3)
        y4 = [y[i]+dz*k3[i] for i in range(4)]
        k4 = rhs(z+dz,y4)
        y = [y[i]+dz*(k1[i]+2*k2[i]+2*k3[i]+k4[i])/6 for i in range(4)]
        z += dz
    m,p,jn,je=y
    r=math.exp(ZEND)
    mn=math.sqrt(jn)
    ratio=mn/m
    guard=1+2.6*w
    residual=abs(je-m*m)/(m*m)
    return {"w":w,"h":dz,"r":r,"p":p,"m":m,"mn":mn,
            "ratio":ratio,"guard":guard,"chi":2*m/r,
            "resid":residual,"ratio_lower":ratio-guard}


def main():
    failures=[]
    for w in (0.01,0.05,0.10):
        coarse=integrate(w,2e-3)
        fine=integrate(w,1e-3)
        finer=integrate(w,5e-4)
        refine=abs(finer["ratio"]-fine["ratio"])
        assert fine["p"]>0 and fine["chi"]<1
        assert fine["resid"]<1e-8 and finer["resid"]<1e-8
        assert refine<1e-8
        passed=fine["ratio"]>fine["guard"]
        print("w={:.2f} P_R={:.12g} chi_R={:.12g} m={:.12g} mN={:.12g} mN/m={:.12g} guard={:.12g} excess={:.12g} residual={:.3g} refinement={:.3g} guard_fails={}".format(
            w,fine["p"],fine["chi"],fine["m"],fine["mn"],fine["ratio"],fine["guard"],fine["ratio_lower"],fine["resid"],refine,passed))
        if not passed: failures.append(w)
    if failures:
        raise AssertionError("SIRA 2.6 guard did not fail for all planned w: "+str(failures))
    print("PASS R72/T02 regular-center TOV, nonzero-pressure prefix, no horizon, Q accumulator and 2.6-guard counterexample")

if __name__ == "__main__":
    main()
