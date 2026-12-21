# R81 · History-average closure, signs and system boundaries

Frozen 2026-12-21 from R80 mass histories and Objectivity O5.
Parent 422bccb4acefbf074e81780d7381fec0f0bc4acc.
Use the explicitly conditional closure O5, not a cosmological
prediction. Compare signs and integration domains in native source
conventions and standard GR.

~~~mermaid
flowchart TD
    A["objectivity T4/T5 and STO C1/C5/C6"] --> T1["T01 · finite record average"]
    A --> T2["T02 · comoving dust+Lambda history"]
    B["R80/T05 variable Hubble region"] --> T2
    A --> T3["T03 · closed dust control"]
    A --> T4["T04 · vacuum shift cancellation"]
    C["mass-confusion C-0010 reported sequestering"] --> T4
    A --> T5["T05 · sign condition for closure"]
    D["P025/F05 trace weighting"] --> T5
~~~

| Target | Direct transform | Completion |
|---|---|---|
| T01 | STO C6 four-volume average versus partition choices | Derive exact interval given cell traces and exact cell 4-volumes, refinement consistency, counterexample to equal weighting and if possible uniqueness under additive volume. |
| T02 | O5 finite history average in flat dust+positive Lambda FLRW with a comoving domain | Derive analytic finite-cutoff matter trace average and its expanding limit. Compare with changing Hubble-volume count R80 and explain boundary difference. |
| T03 | Closed dust GR cycloid a=A(1−cos eta), t=(A/c)(eta−sin eta) at Lambda=0 | Compute exact full-history trace average and implied closure Lambda; treat mismatch as a control, not a self-consistent sequestering solution. |
| T04 | STO trace-subtracted field equation T_mu_nu−g_mu_nu<T>/4 | Prove invariance under constant vacuum-energy shift, identify residual for nonconstant shift and restore Lambda units and signature. |
| T05 | Closure Lambda=κ<T>/4 in signature (-,+,+,+), T=−eps+3P | Derive sign and weighted positive-trace requirement for Lambda>0. Compare with original source C-0010 and static E10 context, state which assumptions would need to change. |

Use GR Einstein equation with κ=8pi G/c^4 in SI, Λ in m^-2,
T in Pa, four-volume positive measure. Time slicing FLRW cosmic proper
time. T02 comoving finite coordinate domain and flat dust+positive
Lambda solution with no radiation, a→0 cutoff integrability checked;
a(t) known analytic sinh^(2/3). This background is a consistency
control, not an O5 solution. T03 closed dust GR solution with
Lambda=0, finite 3-sphere/comoving cell. T04 trace-subtracted equation
conditional on finite/finitely regulated volume average, compare
constant versus field-dependent vacuum term and conservation.
T05 independently given nonnegative energy and pressure-ratio caps,
distinguish local stress-energy trace from actual clock observations.
Exact algebra and one independent numerical/closed-form integral
control each, normalized tolerance 1e-8. Include empty history,
partition changes, scale/sign units, limits and negative controls.
Three Luna high agents in separate files. No empirical model inference.
Source statuses, source query and passages recorded; no upstream edits.

Pinned objectivity fa10bc3c638e98bb2607ba72ccc7e8e1f99a477d
proofs/trace.py T4/T5; STO 27f8d868ed16cc121bd908dd641cb5859611d6a4
proofs/closure.py C1–C6 and proofs/correspondence.py E4;
mass-confusion 81f9c6d0a154d31adfbe349c9c9fe3fd56e9613f
claims/C-0010.md, C-0002.md; R80.
