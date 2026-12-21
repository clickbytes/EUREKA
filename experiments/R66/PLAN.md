# R66 · Five-branch research plan

Proposed 2026-12-21. Baseline 6272712ba954c89f4e0382c1f8d0868c37df7fd3.
The next research turn will freeze the test-specific protocols before execution.
The candidate relations below are development hypotheses. Their proofs and
tests remain pending. R65 remains reserved for independent evaluation.

## Dependency graph

```mermaid
flowchart TD
    A["P001/F02 · relativistic dispersion"] --> T1["T01 · proper acceleration transformation"]
    B["P017/F01 · proper-time integral"] --> T1
    C["P017/F05 · constrained ramp"] --> T2["T02 · reachable distance"]
    T1 --> T2
    T2 --> T3["T03 · maximum proper time"]
    D["P017/F02 · sharp mean bounds"] --> T3
    T2 --> T4["T04 · minimum proper time"]
    E["P017/F04 · occupation measure"] --> T4
    T3 --> T4
    F["P018/F04 · peak pressure from mean"] --> T5["T05 · gradient-constrained pressure"]
    G["P016/F01 · reconstruction criterion"] --> T5
    T2 --> T5
```

The T02-to-T05 edge denotes reuse of the Lipschitz envelope method.
It is an analogy to be tested, with separate physical premises.
All other edges are candidate mathematical dependencies. T01–T05 are
local target IDs under R66 until the final paper registry assigns equation IDs.

## Five starting points

| Target | Inputs | Candidate relation | Completion condition |
|---|---|---|---|
| R66/T01 | P001/F02, P017/F01 | w = gamma v, dw/dt = alpha for signed proper acceleration | Derive using one-dimensional four-velocity and independently via rapidity. |
| R66/T02 | P017/F05, T01 | w(t) <= min(alpha_max t, alpha_max(T-t), w_cap); D_max = integral v(w_envelope) dt | Prove reachability and compute the sharp distance limit. |
| R66/T03 | P017/F02, T01–02 | Candidate maximizer w(t) = min(w_star, w_envelope(t)), with D fixed | Prove or refute optimality, identify equality and solve for w_star. |
| R66/T04 | P017/F04–05, T01–03 | inf tau = inf integral dt / sqrt(1+w²/c²) over feasible profiles | Derive an attainable minimum or a rigorous interval and explicit obstruction. Test a single clipped pulse against split pulses and rests. |
| R66/T05 | P016/F01, P018/F04, envelope method from T02 | F/b >= integral from 0 to L of max(0, P_peak - G x) dx | Establish whether a gradient bound on pressure gives a sharp peak bound and derive its inverse. |

## Physical premises and budget

T01–T04 use forward rectilinear motion in flat spacetime, an ideal clock,
laboratory time T>0, endpoint speeds zero and a positive finite proper
acceleration cap alpha_max in m/s². Require absolute continuity of w
and the cap almost everywhere. A fixed subluminal speed cap V may be
imposed, with w_cap = V/sqrt(1-V²/c²). Use w_cap = infinity for the
uncapped arm. Displacement equals path length in this domain. D in
metres must be feasible. T01 uses signed alpha = c d(rapidity)/d(tau).
T05 uses a stationary rectangular plate of length L>0 and width b>0,
nonnegative pressure uniform across width, a known total compressive
force F>=0, and a Lipschitz pressure bound G>=0 in Pa/m along length.
Allow free pressures at both ends. Include G=0 as a separate case.

Use one analytic derivation and one independent control per target.
Positive controls include rest, full acceleration envelope, uniform
pressure and the low-speed limit. Negative controls include infeasible
distance, a speed cap beyond c, zero width, and pressure concentrated
on a patch without a gradient cap. Numerical controls use normalized
units c=T=1 for motion, followed by SI dimensional checks. Use 50-digit
reference quadrature, a refinement series, exact symbolic residuals
where possible and absolute tolerance 1e-8 for normalized integrals.
Numerical sampling cannot establish global optimality.
Stop each branch at a proof, valid counterexample or precise unresolved
obstruction. Record failed routes and amendments in the run log.

## Source and context intake

- SEED 04680c8c23ed664c83dd51f4ec4219f6e90e0322, dispersion and premise controls.
- SEED-G 82e26171e497316cfe1476108a5b18db5456cf46, typed dependency relations.
- SPECIAL-THEORY-OF-OBJECTIVITY 27f8d868ed16cc121bd908dd641cb5859611d6a4, energy and frame context.
- time-matters 4ba43553c20a2d39442dbd0c2bd95a4c49a85fd1, clock coupling and calibration.
- MATTER bd4b4f2ed3e8a3b8c352ec05f1108e9a30c46323 and SIRA c3aba9c3d5674c2bb3574b4199a6ba1ce8501b3f, context and inverse-problem methods.

Read the specific relevant source passages during execution and record
them in the run log. Prior-work search targets include relativistic
proper acceleration, fixed-endpoint optimal control, rearrangements,
and inequalities for Lipschitz functions with fixed integral.
Source hypotheses retain their original status.

## Deliverables

Freeze the detailed plan in Git before testing. Record all five target
outcomes, provenance, independent checks and unresolved assumptions.
Publish supported relations and explicit obstructions in P017 and P018
revisions, or a separately numbered manuscript if warranted. Update the
atlas, findings, source log, equation sheets, PDF, verification and
handoff. Select five next targets from the resulting graph.

## Freeze and coordination · 2026-12-21

This amendment freezes T01–T05 as specified above before execution.
The coordination window is 09:36–10:36 UTC. Three Luna high agents
will independently derive T01–T03, T04, and T05 in separate files.
The coordinator reviews their proofs, runs controls, integrates
publication artifacts and dynamically freezes the next five targets.
All work is local. No remote publication.
