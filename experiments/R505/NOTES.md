# R505: hostile review of R503 (arXiv:2402.08626, reverse rate of n + p -> d + gamma)

2026-12-26. Reviewer: an agent (Sonnet 5.6) that wrote none of R503, arguing the authors' side. Not blind: R503's claim was read first. `python3 experiments/R505/check.py` ends `PASS R505`.

## Verdict

The claim survives for v2, with three corrections needed in R503. It is an inference from printed curves; the authors' code was not seen.

## Own work

- Both arXiv sources (v1, v2) read; curves re-read from the vector figures. The v2 points agree with R503's.
- Own driver (below): constants set in `PRyM_init` before `PRyM_main` is imported; every detailed-balance constant `gamma_*` with a deuteron shifted by its own Q value (n+p, d+p, d+d twice, t+d, He3+d). PRyMordial head 725d8a8 and the 2023-08-03 commit bf24c3d.

Slopes at +-1 % (d ln / d ln v), Yp; D/H:

| Case | Yp | D/H |
|---|---|---|
| Paper v2 | -2.81 | -1.97 |
| Reverse rates unchanged (with or without B_D in the initial abundances) | -2.85 | -1.85 to -1.89 |
| All deuteron reverse rates follow B_D(v) | +1.55 | -25.3 |
| Only n + p follows | +1.55 | -25.3 |
| Only the other deuteron rates follow | -2.85 | -1.89 |
| B_D response rescaled by v^-0.25 | +1.37 | -24.3 |
| B_D response sign reversed | -7.3 | +21.5 |
| 12-reaction network, changed | +1.55 | -25.4 |
| 2023 PRyMordial, changed | +1.55 | -25.3 |
| Forward n + p also as B_D^2.5, reverse unchanged | -2.78 | -5.25 |

The D/H slope allows an effective d ln B_D / d ln v of about 0.03 (below 0.1) in the reverse exponent. Their Fig. 2 gives 6.4. With the unchanged reverse rate all six v2 points at 1, 2 and 10 % agree within 0.0022 (Yp) and 0.01 (D/H x 1e5).

## Strongest innocent explanation

PRyMordial hard-codes `gamma_npdg = -25.815` (the same since its first commit). Changing the deuteron mass excess `NuclExcessMass["d"]`, the obvious place to put B_D(v), changes the initial abundances only and leaves every rate as it was; run here, the result is the same to 0.05 in the D/H slope. A user could believe B_D(v) was in while it had no effect.

It survives as an account of how this could happen. It does not rescue the curves as a calculation of the stated physics: detailed balance requires exp(-B_D(v)/T) in the reverse rate, and the text says the changed binding was put into the inputs.

Others tried and not surviving: code version; 12 versus 63 reactions; NACRE II; reading of B_D units; sign. A second modification that cancels a D/H slope of -23 at all shifts was not found, but cannot be excluded without the code.

## Errors found in R503

1. **v1 digitisation is wrong.** The v1 helium axis runs from 0.18 to 0.30, not 0.32. The v1 standard value is 0.2468, not 0.2635. Correct v1 slopes are +2.30 (Yp) and +1.06 (D/H).
2. **v1 is therefore explained.** Lifetime held at 878.4 s with unchanged reverse rates gives +2.31; +1.08, and all six v1 points agree within 0.0002 (Yp) and 0.01 (D/H x 1e5). This is one of R503's own rows. Its "Not explained" item is false.
3. **`R503/data.json`: `paper_v1` is identical to `paper_v2`.** It holds no v1 data.

The v1 result supports the v2 reading: the same unchanged reverse rate reproduces both versions, and the difference between them is matched by the neutron lifetime treatment (held in v1, recomputed in v2). That this was the "coding error" the v2 acknowledgment mentions is an inference.

## Fair wording

"The curves of arXiv:2402.08626v2 (Figs. 3 and 4) are reproduced to within reading and version differences when the deuteron reverse rates keep the standard binding energy, and are not reproduced when those rates follow the paper's own B_D(v) (the D/H slope is then about thirteen times larger and the helium slope has the other sign). This is inferred from the figures; we have not seen the code."

## Must not be claimed

- That the authors' code does this, or that it was deliberate or careless.
- That their forward rates or initial abundances ignore B_D in every way. The test fixes the reverse exponent; a forward B_D^2.5 does not fit either.
- Corrected bounds in their name, or that the changed-rate numbers are the true effect of v: B_D(v) with slope 6.4 is their model and was not checked here.
- Anything about the journal text (not opened here) or the absence of an erratum beyond what R503 searched. Novelty was not checked here.

## Limits

Constant shifts only. Fig. 1 (weak rates) was not re-read. Neutrino collision terms were not rescaled. Downloads and scratch copies were deleted; `check.py` stores the numbers it uses.

## Driver

Run in a copy of PRyMordial: `python -B own.py '{"d":0.01,"rev":"all","mass":1}'`. `curves.json` held B_D from Fig. 2: 2.22501 (standard), 2.36701 / 2.08202 (+-1 %), 2.51001 / 1.94002 (+-2 %), 3.65401 / 0.80102 (+-10 %).

```python
"""own PRyMordial driver: everything set through PRyM_init attributes before PRyM_main is imported.
usage: python -B own.py '<json job>'   (cwd = a PRyMordial copy)"""
import sys,os,json,numpy as np
j=json.loads(sys.argv[1]); sys.path.insert(0,os.getcwd())
import PRyM.PRyM_init as ini
if j.get("nacre"): ini.nacreii_flag=True; ini.ReloadKeyRates()
if j.get("small"): ini.smallnet_flag=True
d=j["d"]
C=json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"curves.json")))["v2_ChangeInDBinding"]
if d: 
    c=C["pos" if d>0 else "neg"]; B=min(c,key=lambda p:abs(p[0]-abs(d)))[1]
else: B=C["std"]
ratio=B/C["std"]; B0=2.22457
dB=B0*(ratio-1)
import PRyM.PRyM_eval_nTOp as ev
me0,mn0=ini.me,ini.mn
Fn0=ev.ComputeFn()
ini.me=me0*(1+d); ini.mn=mn0+2.493*d
Fn=ev.ComputeFn()
tau0=878.4
ini.tau_n = tau0 if j.get("held") else tau0*Fn0/Fn/(1+d)   # (1+d)^4 from G_F, (1+d)^-5 from m_e^5
for n in dir(ini):                                   # Lambda_QCD ~ v^0.25 on every tabulated thermonuclear rate
    if n.endswith("_median"): setattr(ini,n,getattr(ini,n)*(1+d)**0.25)
if j.get("fwd"): ini.npdg_median=ini.npdg_median*ratio**j["fwd"]      # forward n+p also following B_D
# reverse rates: exp(gamma/T9), gamma = -Q/k
rev=j.get("rev","none")          # none | np | all
K=j.get("K")                     # override: d ln B / d ln v used in the reverse rates only
dBr = dB if K is None else B0*K*d
kk=0.08617333
if rev in("np","all"): ini.gamma_npdg-=dBr/kk
if rev in("all","others"):
    for n,m in (("dpHe3g",-1),("ddHe3n",-2),("ddtp",-2),("tdan",-1),("He3dap",-1)):
        setattr(ini,"gamma_"+n,getattr(ini,"gamma_"+n)-m*dBr/kk)
if j.get("mass"): ini.NuclExcessMass["d"]-=1000*dB   # B_D in equilibrium initial conditions / mass
import PRyM.PRyM_main as main
r=main.PRyMclass()
print("RES",json.dumps(dict(job=j,Yp=float(r.YPBBN()),DH=float(r.DoH()*1e5),tau=float(ini.tau_n),B=B)))
```
