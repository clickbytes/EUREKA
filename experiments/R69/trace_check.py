"""Independent finite weighted controls for the R69 STO trace identities."""
import mpmath as mp

mp.mp.dps=50

def control(r, u, weights, c=1.0):
    r=[[mp.mpf(str(x)) for x in row] for row in r]
    u=[[mp.mpf(str(x)) for x in row] for row in u]
    weights=[mp.mpf(str(x)) for x in weights]
    c=mp.mpf(str(c))
    n=len(r)
    assert n==len(u)==len(weights) and abs(sum(weights)-1)<mp.mpf('1e-45')
    avg=lambda vals: sum(a*x for a,x in zip(weights,vals))
    X=[avg([x[j] for x in r]) for j in range(len(r[0]))]
    V=[avg([x[j] for x in u]) for j in range(len(u[0]))]
    rr=[[x[j]-X[j] for j in range(len(X))] for x in r]
    R2=avg([sum(y*y for y in x) for x in rr])
    assert R2>0
    R=mp.sqrt(R2)
    q=[[u[i][j]-V[j] for j in range(len(V))] for i in range(n)]
    Rdot=avg([sum(rr[i][j]*q[i][j] for j in range(len(V))) for i in range(n)])/R
    V2=sum(x*x for x in V)
    lhs=c*c-V2-Rdot*Rdot
    deficit=avg([c*c-sum(x*x for x in ui) for ui in u])
    residual=avg([sum((q[i][j]-(Rdot/R)*rr[i][j])**2 for j in range(len(V))) for i in range(n)])
    return lhs,deficit,residual,Rdot,R

def main():
    # Homologous two-stream null flux: equality and Rdot=c, V=0.
    x=control([[-1.0],[1.0]],[[-1.0],[1.0]],[.5,.5])
    tol=mp.mpf('1e-45')
    assert abs(x[0])<tol and abs(x[1])<tol and abs(x[2])<tol
    assert abs(x[3]-1)<tol
    # Massive/causal unequal stream: positive local flux deficit; identity holds.
    y=control([[-1.0],[1.0]],[[.6],[-.2]],[.5,.5])
    assert abs(y[0]-y[1]-y[2])<tol and y[0]>0
    # Non-unit radius catches the geometric projection coefficient's units.
    y2=control([[-2.0],[2.0]],[[-.4],[.4]],[.5,.5])
    assert abs(y2[0]-y2[1]-y2[2])<tol and abs(y2[3]-mp.mpf('.4'))<tol and abs(y2[4]-2)<tol
    # Anisotropic four-point field gives a nonzero geometric residual.
    z=control([[-1,0],[1,0],[0,-1],[0,1]],[[.5,0],[.5,0],[0,.1],[0,.1]],[.25]*4)
    assert abs(z[0]-z[1]-z[2])<tol and z[2]>0
    # Contradiction control: dR/dt is not centroid clock rate (V=0 here).
    counter=control([[-1.0],[1.0]],[[-.4],[.4]],[.5,.5])
    centroid_clock=mp.sqrt(1-mp.mpf(0))
    assert abs(counter[3]-centroid_clock)>.5
    print('PASS exact slack identity: homologous null streams')
    print('PASS exact slack identity: timelike unequal streams')
    print('PASS nonzero spread-residual case')
    print('PASS dR/dt != centroid clock rate counterexample')
    for label,row in [('null',x),('unequal',y),('four-point',z)]:
        print(label+': lhs, deficit, residual, Rdot, R =',*(mp.nstr(v,18) for v in row))
    print('clock counterexample: V, dRdt, dtaudt =',0,mp.nstr(counter[3],18),mp.nstr(centroid_clock,18))

if __name__=='__main__': main()
