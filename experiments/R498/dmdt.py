"""Effect of the dm_e/dt term of the entropy equation: the same finite-shift cases with and without it."""
import json
from pool import run, ROOT
Q={"q187":1.87,"q205":2.05,"q249":2.49}
jobs={}
for c,C,d in (("c0",0.92,.01),("c0",1.16,.01),("c27",0.68,.01),("c0",0.46,.005)):
    for K,q in ((-1.39,"q187"),(0.6,"q187"),(1.0,"q187"),(1.0,"q205"),(4.6,"q205")):
        for f in (0,1):
            j=dict(mew=1,meb=1,gf=1,qslope=Q[q],rates="nacre",nuc="K",KD=K,dv=d,ratio=ROOT+"/ratio_%s_%s.json"%(c,C),nodes=ROOT+"/nodes/%s.npz"%q)
            if c=="c27": j["cgrav"]=2/7
            if f: j["dmdt"]=1
            jobs["%s_%s_%s_%s_%d"%(c,C,K,q,f)]=j
r=run(jobs,"dmdt")
for k in jobs:
    if k.endswith("_1"):
        a,b=r[k[:-1]+"0"],r[k]
        print(k[:-2],"Yp %.5f -> %.5f (%+.5f)  DH %.3f -> %.3f (%+.3f)"%(a["Yp"],b["Yp"],b["Yp"]-a["Yp"],a["DH"],b["DH"],b["DH"]-a["DH"]))
