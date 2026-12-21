# R85 · Can a clock distinguish equal-energy states?

**Protocol prepared 2026-12-21 · execution pending · candidate paper P038.**
Coordinator owns integration. The baseline is EUREKA
`ab592546842e8b77a407c1612b2b73b24e99d92d`. Preserve the original five
questions from the outline at `d7b728a`. Record the commit introducing this
protocol in RUN-001.md before execution. No new outcome is claimed here.

## Why this follows R84

The [periodic witness](../R84/modes.md) has equal energy and momentum
$(100,0)$ and time-averaged integrated traces $-100$ and $-36$.
The 64% change in magnitude is a **field result**. A complete apparatus
can include wall stresses. A transition can sample a local field or
respond to another variable entirely. Determine where information survives
along the chain from field preparation to a measured frequency ratio.
A proof that the signal cancels or cannot be identified closes a target.

## Five starting points and decision gates

~~~mermaid
flowchart TD
  A["P037 F01/F02 · scalar and Einstein equations"] --> T1["T01 · invert curvature or classify singularity"]
  B["STO T2 + P036 F04 · improvement"] --> T2["T02 · verify covariant conservation"]
  C["P037 F04/F05 + P017 · hidden moments"] --> T3["T03 · bound trace from a spectral sensor"]
  D["STO E6/E6c + P022 · finite apparatus"] --> T4["T04 · include wall stress and endpoint flux"]
  E["Objectivity S2/S3 + D3-008 + P035 F05"] --> T5["T05 · recover a transition response"]
  T1 -->|local compatibility| G["Which source is admissible?"]
  T2 -->|conserved tensor| G
  G -.->|flat limit only| T4
  T3 -->|interior interval| T4
  T3 -->|resolved interior probe| T5
  T4 -->|whole system or finite window| T5
  T5 --> H{"Does the record distinguish the states?"}
  H -->|yes| I["Propose a held-out reversal test"]
  H -->|no| J["Exhibit equal readings and name a missing sensor"]
  H -->|model dependent| K["Compare two couplings on the same histories"]
~~~

Solid arrows specify inputs or comparisons. The dotted arrow requires
an explicit flat limit. T01 and T02 check consistency of the field model.
A local curvature identity alone supplies no transition law.

## Conventions and inputs

Four dimensions, signature $(-,+,+,+)$ and natural units $c=\hbar=1$.
Stress and potential have mass dimension four, integrated trace and energy
dimension one, curvature dimension two. Frequencies are cycles per second
when reported in SI. Log ratios, lapse, exponents and normalized trace
are dimensionless. Use one fixed rest frame for T03–T05. Declare the
averaging window and detector support. Write $\mathcal T=\int T^\mu{}_\mu d^3x$
and keep the opposite STO sign $L=-\mathcal T$ explicit.

Inputs are read-only at the following revisions. Git commits fix the
input trees. Record exact file hashes in the run log. No external data.

| Source | Pinned revision and formula |
|---|---|
| SPECIAL-THEORY-OF-OBJECTIVITY | `27f8d868ed16cc121bd908dd641cb5859611d6a4` · proofs/trace.py T2, proofs/correspondence.py E6/E6c, docs/moving-calorimeter.md, proofs/trace_coupling.py TC1–TC2 |
| objectivity | `fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d` · proofs/scale.py S2/S3 |
| time-matters | `4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1` · registry/d3.toml D3-008, conditional exponent model with a zero-difference baseline |
| EUREKA | [P016](../../papers/P016/registry.json), [P017](../../papers/P017/registry.json), [P022](../../papers/P022/registry.json), [P031](../../papers/P031/registry.json), [P035](../../papers/P035/registry.json), [P036](../../papers/P036/registry.json), [P037](../../papers/P037/registry.json) at the baseline above |

All prior examples, formulas below and agent-visible expectations are
development controls. Independent recomputation is possible. Blind
evaluation requires a later frozen data set.

## T01 · Does the trace determine curvature at the critical field?

Start from the classical action density
$R/(2\kappa)-(\nabla\phi)^2/2-V(\phi)-\xi R\phi^2/2$ with $\kappa>0$,
real smooth fields, differentiable potential, no other sources or
cosmological term. At fixed local $\phi,X=(\nabla\phi)^2,V,V'$:

1. Treat $R$ and $\Box\phi$ as joint unknowns in the Einstein trace
   and scalar equation. Derive a two-by-two matrix and its determinant.
2. Independently substitute the on-shell P037/F01 trace into
   $-R=\kappa T$. Compare the scalar inversion denominator with
   $F=\kappa^{-1}-\xi\phi^2$ from P037/F02 **before division**.
3. Classify unique, incompatible and underdetermined local records.
   For a zero coefficient, test zero and nonzero right sides. Compare
   finite perturbations on both sides of any real singular surface.

Controls include $\phi=0$, $\xi=0,1/6,1/12,1/3$, quadratic and quartic
potentials and $F=0$ where reachable. Report the rank and residual of the
undivided equations. Local solvability leaves the full tensor equations,
stability and global existence open.

## T02 · Which improved stress tensor is conserved?

Vary the same action and take the divergence of the full Hilbert tensor.
Track the Ricci commutator on $\nabla_\nu\phi^2$ and the contracted Bianchi
identity. Factor the result against the scalar equation residual. Repeat
after moving $\xi\phi^2G_{\mu\nu}$ to the geometric side. Retain the
derivative of its coefficient. Test whether a truncated source can
legitimately enter a balance law.

Use one independent coordinate calculation in flat FLRW with
$a(t)=e^{Ht}$, homogeneous $\phi(t)$, constant $H$, and a potential
chosen to admit an explicit scalar solution. Check its scalar equation
first. Treat the metric as prescribed for this check. Compare $H=0$,
minimal coupling, conformal coupling, constant field, a deliberately
off-shell profile and omission of the curvature term. A zero gradient
can hide an off-shell residual. Deliver the divergence identity, sign
conventions and at least one failing truncated control.

## T03 · Which extra spectral measurement recovers the interior trace?

For independent or orthogonal free modes of common $m>0$ use
$w_j=E_j/E$, $x_j=|k_j|^2/m^2$ and $\sum w_j=1$. From P037 test

$$r=\overline{\mathcal T}/E=-\sum_j w_j/(1+x_j).$$

Compare records $(E,\mathbf P)$, those with an added energy-weighted
$\mu=\sum w_jx_j$, and those with a calibrated speed-squared moment.
Keep net momentum zero by balancing opposite momenta. Derive tight
bounds given $0\le x\le b$ and $\mu$. Compare a continuum of allowed
frequencies with a fixed periodic spectrum. For a discrete grid,
use the available adjacent modes and check all feasible two-point
mixtures. Identify attained extrema, limiting values and infeasible means.
Propagate $|\delta\mu|\le\epsilon$ by intersecting with the allowed range.

Use $m=3$, $|k|=0,3,4,6$ in a compatible periodic box and means at
endpoints, interior grid points and gaps. Include the R84 witness.
Compare with the time-weighted proper-time integral in P017. Keep the
weight definitions and nonlinear functions separate. A detector returning
the desired trace under another name cannot establish minimality.
Specify the allowed sensors and their calibration before any such claim.

## T04 · Does wall stress erase the contrast?

Begin with flat local momentum conservation for a fixed finite volume.
Derive the weighted surface traction, time endpoint and centroid terms
before taking any stationary limit. In the closed rest frame compare with
STO's $L=E-\dot G$, where $G=\int(\mathbf x-\mathbf X)\cdot\mathbf g\,d^3x$.
Check the minus sign by direct integration. Track interior energy,
support energy, field stress and wall stress once each.

Compare three arms. A periodic field is the open comparison record.
A spherical cavity of radius $a>0$ with uniform isotropic pressure $p$
and a thin supporting shell provides an independent force-balance
control. Derive the surface tension from a hemisphere cut and integrate
both tangential stresses. Finally compare a finite time window with
matched and mismatched endpoint $G$. Include $p=0$, radiation
$p=\epsilon/3$, an omitted wall and an externally supported subsystem.

Require equal **total** energy and momentum when comparing whole
apparatuses. If shell energy or geometry cannot be matched, give the
missing constitutive relation. A periodic wave pair has anisotropic
stress. Do not silently insert it into an isotropic cavity. Construct
an isotropic ensemble explicitly or keep the cavity as a separate
control. Report which contrast is observable inside, across the
boundary and in the closed total.

## T05 · What could two clock species actually identify?

Use time-matters D3-008 as a baseline for local frequency ratios.
Compare two preparations A and B at calibrated lapse $N>0$. Let
$y=\Delta_{BA}\ln(\nu_i/\nu_j)$, $u=\Delta_{BA}\ln N$,
and $z$ a declared dimensionless source contrast. Compare three
candidate records for $z$ from T03–T04, namely normalized interior
trace, normalized complete-system trace and an independently defined
spatially weighted probe. Use a common fixed reference energy and
dimensionless detector weight for the last case.

Test the **proposed linear response**, whose additional coupling is a
new assumption for this protocol,

$$y=\Delta\beta\,u+\lambda z+b.$$

Here $b$ is a differential gain offset held fixed across a declared
block. Compare the D3-008 common-exponent baseline, a calibrated
transition response and unknown gain or sensitivity. Build the design
matrix with columns $(u,z,1)$. Determine the smallest subset of the
allowed settings that isolates $\lambda$ and separately the subset
that identifies all unknowns. Obtain a null direction or explicit
equal-reading pair for every rank loss.

Use independent lapse-only and preparation-only changes, a no-change
control, a reversed preparation, $z=0$, $z\propto u$, and a gain that
drifts across settings. State what reversal holds fixed. Bound noise
amplification for $|\delta y|\le10^{-8}$ as the contrasts approach
collinearity. Compare the resulting response with P031/F05 and
P035/F05 under the same field and velocity convention. Distinguish
a measured transition coefficient from body mass sensitivity.
A spatial integral alone supplies no local coupling. Do not infer
a frequency shift from the 64% trace contrast without a response law.

## Coordination and acceptance

| Owner | First pass | Independent challenge |
|---|---|---|
| Luna High A | T01–T02, curvature and conservation | Check the tensor and surface signs in T04 |
| Luna High B | T03, convex bounds and discrete mixtures | Try to reproduce the T05 signal with a nuisance parameter |
| Luna High C | T04, walls and finite time | Audit T03 mode realizability and boundary assumptions |
| Coordinator | T05, response model and rank | Recompute determinant, spectral extrema, shell balance and rank from separate expressions |

Use disjoint evidence files. Begin T01–T04 in parallel. Freeze the
definitions of the admissible source contrasts after T03–T04 review.
Run T05 under each admissible definition and retain failed branches.
Any new coupling or changed domain requires a dated amendment committed
before the added test. Keep earlier results visible.

Budget one hour of coordinated execution with three Luna High agents.
Allocate 25 minutes for derivations, 15 for independent challenges,
10 for synthesis and 10 for publication checks. At the budget limit
mark unfinished targets OPEN. Use deterministic exact arithmetic for
ranks, signs and equality. For numerical checks use 50 digits and
normalized residual at most $10^{-8}$ after nondimensionalization,
$|a-b|/\max(1,|a|,|b|)$. Also log absolute error and relative error
where defined. Evaluate each listed control, report failures and avoid
passing singular points through floating-point rank thresholds.

Each target ends with a derivation, counterexample or explicit
obstruction. Record the frozen SHA, versions, commands, hashes, full
output and corrections in experiments/R85/RUN-001.md. Planned commands
from the repository root after implementation are
`.venv/bin/python experiments/R85/check.py`,
`.venv/bin/python tools/check.py --write`,
`.venv/bin/python tools/check.py --pins` and
`.venv/bin/python experiments/R64/check.py`.
Publish P038 only after checking the registry, graphs, equations,
references, page renders and independent controls. Update FINDINGS.md,
findigs.md, the atlas and HANDOFF.md with the actual decisions.

## How the following graph will be chosen

- If wall stresses cancel the global contrast, follow the spatial probe
  branch and derive which detector weights retain spatial information.
- If a finite interval retains endpoint dependence, compare reversal
  and duration scans against the same calibrated gain model.
- If a calibrated effect is identifiable, freeze an independent set of
  preparations with a sign reversal and a null control before evaluation.
- If the observable remains ambiguous, prioritize the cheapest independent
  measurement that removes a demonstrated null direction.

The next graph will select five transformations using these outcomes.
Each edge must name its source equation, assumptions and a control that
could expose a failed transformation.
