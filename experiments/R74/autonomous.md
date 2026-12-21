# R74/T01 · Autonomous regular-center TOV control

Frozen plan `experiments/R74/PLAN.md` at `a26c012ab4b0eff14bb9ec6b376956957f869081`; execution checkout matches. Pinned context: STO `27f8d868ed16cc121bd908dd641cb5859611d6a4` (TOV identities E9/E10); SIRA `c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f` (pressure/density inverse context). This independent solver does not import or call R72 numerical code. Files changed here: `autonomous.md` and `autonomous_check.py`; no commit.

## Autonomous log-radius equations

Use geometrized `G=c=1`, linear EOS `P=wε`, `w>0`, regular center `ε(0)=ε_c>0`, `m(0)=0`. The static spherical TOV system is

`dm/dr=4πr²ε`,
`dP/dr=−(ε+P)(m+4πr³P)/[r(r−2m)]`.

Set `t=ln r`, `y=2m/r` (local compactness), and `q=4πr²ε`. Then

`dy/dt=2q−y`,
`dq/dt=q[2−((1+w)/w)(y/2+wq)/(1−y)]`.

This is autonomous in `(y,q)`; the explicit center singularity is removed. Derivation: `dy/dt=2dm/dr−2m/r=2q−y`. Also `dlnε/dlnr=dlnP/dlnr=−((1+w)/w)(y/2+wq)/(1−y)`, so `dq/dt=q(2+dlnε/dlnr)` gives the second equation. A regular untrapped profile has `q>0`, `0≤y<1`.

Near the center, expand TOV to lowest nontrivial order:
`ε(r)=ε_c−a_εr²+O(r⁴)`,
`a_ε=2π ε_c²(1+w)(1/3+w)/w`.
Consequently initialize at small positive `r0` using
`q0=4π ε_c r0²−4πa_εr0⁴`,
`y0=(8π/3)ε_c r0²−(8π/5)a_εr0⁴`.
These are regular-center expansions, not the singular self-similar solution. RK4 advances the autonomous state over `t∈[ln r0,ln R]`.

## Reusable sampler API

`regular_profile(w=.05, eps_c=1.0, R=exp(4), r0=1e-4, n_steps=65536, n_samples=129)` is defined in `autonomous_check.py`. It returns a list of dictionaries `{r,m,eps,P,chi}` in geometrized units `G=c=1`; the first entry is the exact center `(r,m,chi)=(0,0,0)`, followed by `n_samples−1` log-uniform radii from `r0` to `R`. `chi=2m/r`, `P=w eps`. Require `w>0`, `eps_c>0`, `R>r0>0`, and `n_steps` divisible by `n_samples−1`. For T02/T05 pressure readings, use `{row['r'],row['P']}`; the center reading has exact `r=0`, `P=w eps_c`. The function rejects invalid domain and incompatible sampling inputs. It does not impose a vacuum surface or claim a full stellar match.

## Independent refinement and comparison

For `w=.05`, `ε_c=1`, `R=e⁴`, the endpoint has positive pressure and `χ<1`, so this is a regular, untrapped finite prefix. The following independent start-radius and RK4 refinement controls compare normalized endpoint quantities to the smallest-step run:

```text
r0,n_steps,endpoint_chi,m,eps,P,rel_error_vs_ref
0.001,32768,0.156263221374185,4.2658414026251,2.05330504922052e-06,1.02665252461026e-07,1.198e-11
0.0001,32768,0.156263221371875,4.26584140256202,2.05330504914173e-06,1.02665252457086e-07,1.687e-15
1e-05,32768,0.156263221371875,4.26584140256202,2.05330504914171e-06,1.02665252457086e-07,1.687e-15
0.0001,65536,0.156263221371874,4.26584140256201,2.05330504914173e-06,1.02665252457086e-07,0.000e+00
```

The first-versus-reference normalized discrepancy is `1.198e−11`, below the required `1e−8`; reducing `r0` by 10 and doubling steps reaches about `1.7e−15`. The independent log-radius solver agrees with the R72 regular-center record (`m=4.26584140257`, `χ=.156263221372`, edge `P=1.02665252457e−7`) well within the R72 refinement tolerance. R72 is used only as a reported comparison, not as code or initial data.

Command: `.venv/bin/python experiments/R74/autonomous_check.py`

Complete output:

```text
PASS autonomous TOV and regular-center convergence
PASS exact EOS and center/mass controls
PASS invalid-domain controls
r0,n_steps,endpoint_chi,m,eps,P,rel_error_vs_ref
0.001,32768,0.156263221374185,4.2658414026251,2.05330504922052e-06,1.02665252461026e-07,1.198e-11
0.0001,32768,0.156263221371875,4.26584140256202,2.05330504914173e-06,1.02665252457086e-07,1.687e-15
1e-05,32768,0.156263221371875,4.26584140256202,2.05330504914171e-06,1.02665252457086e-07,1.687e-15
0.0001,65536,0.156263221371874,4.26584140256201,2.05330504914173e-06,1.02665252457086e-07,0.000e+00
```

Control checks include positive density and pressure, positive mass, compactness below one, the linear EOS, exact center mass, and invalid input rejection. SIRA's pressure-only inversion stays separate from this relativistic integration; no empirical guard claim is made by T01. Source status: STO's static TOV/E9/E10 formula family is conditional on the GR fluid premises; SIRA's pressure interval is a reconstruction route, not a TOV solution. No claim is made for observational stars.
